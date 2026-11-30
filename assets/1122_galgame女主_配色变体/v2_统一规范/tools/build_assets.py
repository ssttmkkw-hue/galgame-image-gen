"""Rebuild native and delivery face layers, previews, and pixel QA. No API calls."""
import argparse
import json
import shutil
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from face_layers import compose,open_rgba,polygon_mask
from prepare import scaled_config,prepare_assets
ROOT=Path(__file__).resolve().parents[1]
CHARACTERS=[("yukine","雪音"),("wakaba","若叶"),("shion","紫苑")]
OCCLUSIONS={
 ("yukine","P02_think"):[[[111,159],[135,150],[152,164],[144,184],[122,191]]],
 ("shion","P03_think"):[[[112,154],[138,144],[153,154],[145,182],[122,190]]]
}
LABELS=["自然闭口","轻声开口","自然说话","开心回应","犹豫停顿","害羞轻语","认真解释","生气","哭泣","惊讶","难过","担忧","困惑","得意","半闭眼","闭眼"]
SIZES=[("native_1024x1536",1.0),("delivery_1664x2496",1.625)]
def write_json(path,data):
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
 path.write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
def config_for(cid,pose,scale,index):
 cfg=json.loads((ROOT/"configs"/f"{cid}_native.json").read_text(encoding="utf-8"))
 cfg["occlusions"]=OCCLUSIONS.get((cid,pose),[])
 if index in (14,15):
  # Eyelid region only: AI changes to brows, cheeks and mouth are discarded.
  cfg["components"]["eyes"]=[
   [[66,68],[145,68],[151,85],[146,126],[116,134],[78,122],[66,107]],
   [[154,53],[230,49],[242,64],[235,100],[214,116],[179,111],[159,91]]
  ]
 if index==9:
  # Surprised brows extend upward; keep them inside a fixed forehead patch.
  cfg["components"]["eyes"]=[
   [[61,29],[99,12],[143,14],[150,80],[146,126],[116,134],[75,126],[61,107]],
   [[152,24],[190,4],[228,10],[242,60],[235,100],[214,116],[179,111],[155,91]]
  ]
 if scale!=1:
  cfg=scaled_config(cfg,scale)
 return cfg
def chosen(index):
 if index in (1,2): return ["mouth"]
 if index in (14,15): return ["eyes"]
 return ["eyes","mouth","cheeks"]
def apply_patch(body,patch,origin):
 base=np.array(body)
 result=base.copy()
 p=np.array(patch)
 x,y=origin
 h,w=p.shape[:2]
 alpha=p[:,:,3:4].astype(np.float32)/255
 result[y:y+h,x:x+w,:3]=np.rint(base[y:y+h,x:x+w,:3]*(1-alpha)+p[:,:,:3]*alpha).astype(np.uint8)
 return Image.fromarray(result)
def make_mix(body,config,eye_layer,mouth_layer,out):
 cfg=json.loads(Path(config).read_text(encoding="utf-8"))
 im=open_rgba(body)
 original=np.array(im)
 support_union=None
 for layer in [eye_layer,mouth_layer]:
  patch=open_rgba(layer)
  active=np.array(patch)[:,:,3]>0
  support_union=active if support_union is None else support_union|active
  im=apply_patch(im,patch,cfg["crop_box"][:2])
 arr=np.array(im)
 assert np.array_equal(original[:,:,3],arr[:,:,3])
 outside=np.ones(original.shape[:2],bool)
 x,y=cfg["crop_box"][:2]
 h,w=support_union.shape
 outside[y:y+h,x:x+w][support_union]=False
 assert np.array_equal(original[outside],arr[outside])
 Path(out).parent.mkdir(parents=True,exist_ok=True)
 im.save(out)
 return str(out)
def font(size):
 for p in [Path(r"C:\Windows\Fonts\msyh.ttc"),Path(r"C:\Windows\Fonts\simhei.ttf")]:
  if p.exists(): return ImageFont.truetype(str(p),size)
 return ImageFont.load_default()
def flatten(im,bg=(242,240,246,255)):
 return Image.alpha_composite(Image.new("RGBA",im.size,bg),im.convert("RGBA")).convert("RGB")
def previews():
 preview=ROOT/"previews";preview.mkdir(exist_ok=True)
 for cid,name in CHARACTERS:
  folder=ROOT/"delivery_1664x2496"/name/"P01_daily"
  renders=[folder/"00_neutral_自然闭口.png"]+sorted(p for p in folder.glob("*.png") if p.name!="00_neutral_自然闭口.png")
  assert len(renders)==16,(cid,len(renders))
  grid=Image.new("RGB",(960,1088),"#f2f0f6")
  draw=ImageDraw.Draw(grid)
  for i,p in enumerate(renders):
   head=flatten(open_rgba(p).crop((585,195,1105,715))).resize((240,240),Image.Resampling.LANCZOS)
   x=(i%4)*240;y=(i//4)*272
   grid.paste(head,(x,y))
   draw.text((x+8,y+244),f"{i:02d} {LABELS[i]}",font=font(18),fill="#383140")
  grid.save(preview/f"{name}_16表情总览.jpg",quality=94)
  files={int(p.name[:2]):p for p in renders}
  sequence=[0,1,2,1,0,1,2,1,0,14,15,14,0]
  durations=[550,100,130,90,180,100,120,90,250,65,95,65,850]
  frames=[flatten(open_rgba(files[n]).crop((585,195,1105,715))).resize((420,420),Image.Resampling.LANCZOS) for n in sequence]
  frames[0].save(preview/f"{name}_说话眨眼.webp",save_all=True,append_images=frames[1:],duration=durations,loop=0,lossless=True,method=4)
 # 3 poses per heroine, same row. This is a pose overview, not a physical-height chart.
 grid=Image.new("RGB",(1080,1716),"#f2f0f6")
 draw=ImageDraw.Draw(grid)
 for row,(cid,name) in enumerate(CHARACTERS):
  bodies=sorted((ROOT/"delivery_1664x2496"/name/"bodies").glob("*.png"))
  assert len(bodies)==3
  for col,p in enumerate(bodies):
   im=flatten(open_rgba(p)).resize((360,540),Image.Resampling.LANCZOS)
   x=col*360;y=row*572
   grid.paste(im,(x,y))
   draw.text((x+12,y+544),f"{name} · {p.stem[:3]}",font=font(19),fill="#383140")
 grid.save(preview/"三人九姿势总览.jpg",quality=94)
 # Same-school comparison with Mio; all pictures use equal canvas size, not claimed physical height.
 mio_ref=ROOT/"refs"/"mio_00_base.png"
 if not mio_ref.is_file():
  return
 group=Image.new("RGB",(1280,520),"#f2f0f6")
 paths=[mio_ref]+[ROOT/"delivery_1664x2496"/name/"bodies"/"P01_daily.png" for _,name in CHARACTERS]
 draw=ImageDraw.Draw(group)
 for i,(path,label) in enumerate(zip(paths,["澪","雪音","若叶","紫苑"])):
  im=flatten(open_rgba(path)).resize((320,480),Image.Resampling.LANCZOS)
  group.paste(im,(i*320,0));draw.text((i*320+143,486),label,font=font(21),fill="#383140")
 group.save(preview/"四人校服与画风对照.jpg",quality=94)
def repair_registration(records):
 lookup={(r["character"],r["pose"],r["expression_index"],r["resolution_set"]):r for r in records}
 repaired=[]
 for r in records:
  if not r["registration"]["applied"]:
   other="native_1024x1536" if r["resolution_set"]=="delivery_1664x2496" else "delivery_1664x2496"
   pair=lookup[(r["character"],r["pose"],r["expression_index"],other)]
   assert pair["registration"]["applied"],("No reliable registration in either resolution",r["character"],r["pose"],r["name"])
   ratio=r["canvas"][0]/pair["canvas"][0]
   matrix=np.array(pair["registration"]["affine"],dtype=np.float32)
   matrix[:,2]*=ratio
   cfg=json.loads((ROOT/r["config"]).read_text(encoding="utf-8"))
   cfg["alignment_override"]=matrix.tolist()
   cfgpath=ROOT/"configs"/"runtime"/r["resolution_set"]/(r["character"]+"_"+r["pose"]+"_paired_"+str(r["expression_index"])+".json")
   write_json(cfgpath,cfg)
   out=ROOT/r["resolution_set"]/r["character_name"]/r["pose"]
   new=compose(r["base"],r["donor"],cfgpath,out,r["name"],r["components"],save_full=(r["pose"]=="P01_daily"))
   new.update({k:r[k] for k in ["character","character_name","pose","resolution_set","expression_index","expression_label"]})
   new["config"]=str(cfgpath.relative_to(ROOT))
   new["registration"]["paired_from"]=other
   repaired.append(new)
  else:
   repaired.append(r)
 return repaired
def repair_existing():
 path=ROOT/"QA_report.json"
 qa=json.loads(path.read_text(encoding="utf-8"))
 before=sum(not r["registration"]["applied"] for r in qa["records"])
 qa["records"]=repair_registration(qa["records"])
 qa["registration_applied"]=sum(r["registration"]["applied"] for r in qa["records"])
 qa["paired_registration_repairs"]=before
 write_json(path,qa)
 previews()
 print(json.dumps({"repaired":before,"registered":qa["registration_applied"]}),flush=True)
def build(resume=False):
 prepare_assets()
 records=[]
 body_count=0
 for cid,name in CHARACTERS:
  donors=sorted((ROOT/"sources"/"face_candidates"/cid).glob("*.png"))
  assert len(donors)==15,(cid,len(donors))
  assert {int(p.name[:2]) for p in donors}==set(range(1,16))
  for label,scale in SIZES:
   for source in sorted((ROOT/"poses"/name).glob("*_builtin.png")):
    pose=source.stem.replace("_builtin","")
    if scale==1:
     base=ROOT/label/name/"bodies"/(pose+".png")
     base.parent.mkdir(parents=True,exist_ok=True)
     shutil.copy2(source,base)
    else:
     base=ROOT/label/name/"bodies"/(pose+".png")
    body_count+=1
    out=ROOT/label/name/pose
    out.mkdir(parents=True,exist_ok=True)
    if pose=="P01_daily":
     shutil.copy2(base,out/"00_neutral_自然闭口.png")
    for donor in donors:
     index=int(donor.name[:2])
     cfg=config_for(cid,pose,scale,index)
     cfgpath=ROOT/"configs"/"runtime"/label/(cid+"_"+pose+("_blink" if index in (14,15) else "_surprise" if index==9 else "")+".json")
     write_json(cfgpath,cfg)
     qa=out/(donor.stem+".qa.json")
     maskfile=out/"layers"/donor.stem/"edit_mask.png"
     cached=False
     if resume and qa.exists() and maskfile.exists():
      polys=[p for key in chosen(index) for p in cfg["components"][key]]
      expected=polygon_mask((cfg["crop_box"][2]-cfg["crop_box"][0],cfg["crop_box"][3]-cfg["crop_box"][1]),polys,cfg.get("feather",2))
      protected=polygon_mask(expected.size,cfg.get("occlusions",[]),0)
      expected=Image.fromarray(np.where(np.array(protected)>0,0,np.array(expected)).astype(np.uint8))
      cached=np.array_equal(np.array(expected),np.array(Image.open(maskfile)))
     if cached:
      result=json.loads(qa.read_text(encoding="utf-8"))
     else:
      result=compose(base,donor,cfgpath,out,donor.stem,chosen(index),save_full=(pose=="P01_daily"))
     # Verify the stored combined patch reconstructs the saved final RGB exactly.
     if pose=="P01_daily":
      patch=open_rgba(out/"layers"/donor.stem/"face.png")
      reconstructed=np.array(apply_patch(open_rgba(base),patch,cfg["crop_box"][:2]))
      rendered=np.array(open_rgba(result["output"]))
      assert np.array_equal(reconstructed,rendered),(cid,index,"patch reconstruction")
     result.update({"character":cid,"character_name":name,"pose":pose,"resolution_set":label,"expression_index":index,"expression_label":LABELS[index],"config":str(cfgpath.relative_to(ROOT))})
     records.append(result)
    print(json.dumps({"character":cid,"set":label,"pose":pose,"expressions":16,"outside_changed_max":0}),flush=True)
  # Produce one independent blink+talk combination to validate mixing separate donors.
  folder=ROOT/"delivery_1664x2496"/name/"P01_daily"
  layer_root=folder/"layers"
  blink=next(layer_root.glob("14_*/eyes.png"))
  mouth=next(layer_root.glob("02_*/mouth.png"))
  body=ROOT/"delivery_1664x2496"/name/"bodies"/"P01_daily.png"
  config=ROOT/"configs"/"runtime"/"delivery_1664x2496"/(cid+"_P01_daily.json")
  make_mix(body,config,blink,mouth,folder/"mix"/"blink_half_talk.png")
 records=repair_registration(records)
 assert len(records)==270,len(records)
 assert all(r["outside_mask_changed_pixels"]==0 and r["alpha_changed_pixels"]==0 and r["protected_occlusion_changed_pixels"]==0 for r in records)
 write_json(ROOT/"QA_report.json",{
  "characters":3,"poses_per_character":3,"expressions_per_pose_including_neutral":16,
  "resolution_sets":["1024x1536 native body","1664x2496 upscaled body + local face patches"],
  "body_files":body_count,"expression_compositing_checks":len(records),
  "outside_mask_changed_pixels_max":max(r["outside_mask_changed_pixels"] for r in records),
  "alpha_changed_pixels_max":max(r["alpha_changed_pixels"] for r in records),
  "protected_occlusion_changed_pixels_max":max(r["protected_occlusion_changed_pixels"] for r in records),
  "registration_applied":sum(r["registration"]["applied"] for r in records),
  "records":records})
 previews()
 print("BUILD COMPLETE",flush=True)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--previews-only",action="store_true")
 p.add_argument("--resume",action="store_true",help="Reuse existing, matching masks after an interrupted build; do not use after editing source artwork.")
 p.add_argument("--repair-existing",action="store_true")
 args=p.parse_args()
 if args.repair_existing: repair_existing()
 elif args.previews_only: previews()
 else: build(args.resume)
