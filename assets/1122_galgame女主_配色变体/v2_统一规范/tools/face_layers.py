"""Deterministic face-layer compositing. No network calls and no image generation.
The user requested local face replacement; the body and alpha remain fixed.
"""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

def open_rgba(path):
    return Image.open(path).convert("RGBA")

def polygon_mask(size, polygons, feather):
    mask = Image.new("L", size, 0)
    draw = ImageDraw.Draw(mask)
    for poly in polygons:
        draw.polygon([tuple(p) for p in poly], fill=255)
    # Feather inward only: alpha outside the approved polygons stays exactly zero.
    if feather:
        soft = mask.filter(ImageFilter.GaussianBlur(feather))
        a = np.minimum(np.asarray(mask), np.asarray(soft))
        mask = Image.fromarray(a.astype(np.uint8))
    return mask

def sha(array):
    return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()

def align_donor(reference, donor, edit_mask, override=None):
    """Align using invariant hair/clothes outside editable face areas."""
    donor = donor.resize(reference.size, Image.Resampling.LANCZOS)
    if override is not None:
        matrix=np.asarray(override,dtype=np.float32)
        assert matrix.shape==(2,3)
        warped=cv2.warpAffine(np.array(donor),matrix,reference.size,flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT_101)
        return Image.fromarray(warped),{"applied":True,"affine":matrix.tolist(),"method":"paired-resolution transform"}
    a = cv2.cvtColor(np.array(reference)[:,:,:3], cv2.COLOR_RGB2GRAY)
    b = cv2.cvtColor(np.array(donor)[:,:,:3], cv2.COLOR_RGB2GRAY)
    allowed = np.asarray(edit_mask)
    stable = ((allowed == 0) & (np.asarray(reference)[:,:,3] > 200)).astype(np.uint8)*255
    detector = cv2.SIFT_create(nfeatures=1800)
    ka, da = detector.detectAndCompute(a, stable)
    kb, db = detector.detectAndCompute(b, stable)
    matrix = np.eye(2,3,dtype=np.float32)
    used = False
    if da is not None and db is not None and len(da)>12 and len(db)>12:
        matches = cv2.BFMatcher().knnMatch(db, da, k=2)
        good = [m for pair in matches if len(pair)==2 for m,n in [pair] if m.distance<0.72*n.distance]
        if len(good)>=8:
            src=np.float32([kb[m.queryIdx].pt for m in good])
            dst=np.float32([ka[m.trainIdx].pt for m in good])
            candidate, inliers=cv2.estimateAffinePartial2D(src,dst,method=cv2.RANSAC,ransacReprojThreshold=2.5)
            if candidate is not None:
                scale=float(np.hypot(candidate[0,0],candidate[1,0]))
                angle=float(np.degrees(np.arctan2(candidate[1,0],candidate[0,0])))
                shift=float(np.linalg.norm(candidate[:,2]))
                if 0.9<scale<1.1 and abs(angle)<5 and shift<reference.width*0.12:
                    matrix=candidate.astype(np.float32)
                    used=True
    warped=cv2.warpAffine(np.array(donor),matrix,reference.size,flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT_101)
    return Image.fromarray(warped),{"applied":used,"affine":matrix.tolist()}

def compose(base_path, donor_path, config_path, out_dir, name, components=None, save_full=True):
    config=json.loads(Path(config_path).read_text(encoding="utf-8"))
    base=open_rgba(base_path)
    assert list(base.size)==config["canvas"], (base.size, config["canvas"])
    box=config["crop_box"]
    reference=base.crop(box)
    groups=config["components"]
    chosen=list(groups) if components is None else components
    polygons=[p for key in chosen for p in groups[key]]
    full_mask=polygon_mask(reference.size,polygons,config.get("feather",2))
    protection=polygon_mask(reference.size,config.get("occlusions",[]),0)
    if np.asarray(protection).any():
        full_mask=Image.fromarray(np.where(np.asarray(protection)>0,0,np.asarray(full_mask)).astype(np.uint8))
    donor,registration=align_donor(reference,open_rgba(donor_path),full_mask,config.get("alignment_override"))
    out_dir=Path(out_dir)
    out_dir.mkdir(parents=True,exist_ok=True)
    patch_dir=out_dir/"layers"/name
    patch_dir.mkdir(parents=True,exist_ok=True)
    base_a=np.array(base)
    crop_a=np.array(reference)
    donor_a=np.array(donor)
    result=base.copy()
    patch=np.array(reference)
    mask=np.array(full_mask,dtype=np.float32)/255.0
    # Composite RGB only; final alpha is always copied exactly from the master.
    patch[:,:,:3]=np.rint(crop_a[:,:,:3]*(1-mask[:,:,None])+donor_a[:,:,:3]*mask[:,:,None]).astype(np.uint8)
    result.paste(Image.fromarray(patch),(box[0],box[1]))
    result_a=np.array(result)
    result_a[:,:,3]=base_a[:,:,3]
    result=Image.fromarray(result_a)
    output=out_dir/(name+".png")
    if save_full:
        result.save(output)
    combined=donor.copy()
    combined.putalpha(full_mask)
    combined.save(patch_dir/"face.png")
    for key in chosen:
        component=polygon_mask(reference.size,groups[key],config.get("feather",2))
        if np.asarray(protection).any():
            component=Image.fromarray(np.where(np.asarray(protection)>0,0,np.asarray(component)).astype(np.uint8))
        layer=donor.copy()
        layer.putalpha(component)
        layer.save(patch_dir/(key+".png"))
    full_mask.save(patch_dir/"edit_mask.png")
    (patch_dir/"layer.json").write_text(json.dumps({"canvas":list(base.size),"origin":box[:2],"size":list(reference.size),"components":chosen,"alpha_policy":"Blend patch RGB with its mask; preserve the master body alpha exactly."},ensure_ascii=False,indent=2),encoding="utf-8")
    outside=np.ones(base_a.shape[:2],dtype=bool)
    local=np.asarray(full_mask)>0
    outside[box[1]:box[3],box[0]:box[2]][local]=False
    changed=np.any(base_a!=result_a,axis=2)
    outside_changed=int((changed & outside).sum())
    alpha_changed=int((base_a[:,:,3]!=result_a[:,:,3]).sum())
    assert outside_changed==0, outside_changed
    assert alpha_changed==0, alpha_changed
    # Full RGBA equality outside the declared support is the anti-jitter invariant.
    protected_changed=int((np.any(crop_a!=result_a[box[1]:box[3],box[0]:box[2]],axis=2)&(np.asarray(protection)>0)).sum())
    assert protected_changed==0
    report={"name":name,"base":str(base_path),"donor":str(donor_path),"output":str(output) if save_full else None,
            "canvas":list(base.size),"crop_box":box,"layer_origin":box[:2],"components":chosen,
            "registration":registration,"outside_mask_changed_pixels":outside_changed,
            "alpha_changed_pixels":alpha_changed,
            "protected_occlusion_changed_pixels":protected_changed,
            "outside_reference_sha256":sha(base_a[outside]),
            "outside_output_sha256":sha(result_a[outside]),
            "editable_pixels":int(local.sum()),"changed_pixels":int(changed.sum())}
    (out_dir/(name+".qa.json")).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    return report

def main():
    p=argparse.ArgumentParser()
    sub=p.add_subparsers(dest="command",required=True)
    crop=sub.add_parser("crop")
    crop.add_argument("--base",required=True)
    crop.add_argument("--config",required=True)
    crop.add_argument("--out",required=True)
    make=sub.add_parser("compose")
    for flag in ("base","donor","config","out","name"):
        make.add_argument("--"+flag,required=True)
    make.add_argument("--components",nargs="*")
    make.add_argument("--layers-only",action="store_true")
    args=p.parse_args()
    if args.command=="crop":
        cfg=json.loads(Path(args.config).read_text(encoding="utf-8"))
        Path(args.out).parent.mkdir(parents=True,exist_ok=True)
        open_rgba(args.base).crop(cfg["crop_box"]).save(args.out)
    else:
        report=compose(args.base,args.donor,args.config,args.out,args.name,args.components,not args.layers_only)
        print(json.dumps(report,ensure_ascii=True))
if __name__=="__main__":
    main()
