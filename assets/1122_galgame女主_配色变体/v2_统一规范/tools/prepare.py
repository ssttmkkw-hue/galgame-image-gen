import json
from pathlib import Path
from PIL import Image
ROOT=Path(__file__).resolve().parents[1]
OLD=ROOT.parent/"说话微表情"
CHARACTERS=[
 ("yukine","雪音",(16,12)),
 ("wakaba","若叶",(2,5)),
 ("shion","紫苑",(3,5)),
]
def scaled_config(cfg,scale):
 cfg=json.loads(json.dumps(cfg))
 cfg["canvas"]=[1664,2496]
 cfg["crop_box"]=[round(x*scale) for x in cfg["crop_box"]]
 cfg["feather"]=max(1,round(cfg.get("feather",2)*scale))
 for key,polys in cfg["components"].items():
  cfg["components"][key]=[[[round(x*scale),round(y*scale)] for x,y in poly] for poly in polys]
 cfg["occlusions"]=[[[round(x*scale),round(y*scale)] for x,y in poly] for poly in cfg.get("occlusions",[])]
 return cfg
def prepare_assets():
 records=[]
 for cid,name,offset in CHARACTERS:
  cfg=json.loads((ROOT/"configs"/f"{cid}_native.json").read_text(encoding="utf-8"))
  (ROOT/"configs"/f"{cid}_delivery.json").write_text(json.dumps(scaled_config(cfg,1.625),ensure_ascii=False,indent=2),encoding="utf-8")
  ref_dir=ROOT/"sources"/"face_references"
  ref_dir.mkdir(parents=True,exist_ok=True)
  master=Image.open(ROOT/"sources"/f"{name}_uniform_builtin.png").convert("RGBA")
  master.crop(cfg["crop_box"]).save(ref_dir/f"{cid}.png")
  donor_dir=ROOT/"sources"/"face_candidates"/cid
  donor_dir.mkdir(parents=True,exist_ok=True)
  box=cfg["crop_box"]
  old_box=[box[0]+offset[0],box[1]+offset[1],box[2]+offset[0],box[3]+offset[1]]
  for old in sorted((OLD/name).glob("*.png")):
   if old.name.startswith("00_"): continue
   im=Image.open(old).convert("RGBA")
   target=donor_dir/old.name
   im.crop(old_box).save(target)
   records.append({"character":cid,"kind":"migrated_face_crop","source":str(old),"crop_box":old_box,"target":str(target)})
  for pose in sorted((ROOT/"poses"/name).glob("*_builtin.png")):
   im=Image.open(pose).convert("RGBA")
   delivery=ROOT/"delivery_1664x2496"/name/"bodies"/(pose.stem.replace("_builtin","")+".png")
   delivery.parent.mkdir(parents=True,exist_ok=True)
   im.resize((1664,2496),Image.Resampling.LANCZOS).save(delivery)
   records.append({"character":cid,"kind":"body","source":str(pose),"source_resolution":list(im.size),"target":str(delivery),"delivery_resolution":[1664,2496],"upscaled":True,"resize":"Lanczos"})
 (ROOT/"source_manifest.json").write_text(json.dumps({"mode":"built-in image_gen","resolution_choice":"user explicitly chose native preservation plus upscaled delivery","records":records},ensure_ascii=False,indent=2),encoding="utf-8")
 print(json.dumps({"body_count":sum(x["kind"]=="body" for x in records),"migrated_face_crops":sum(x["kind"]=="migrated_face_crop" for x in records)}))

if __name__=="__main__":
 prepare_assets()
