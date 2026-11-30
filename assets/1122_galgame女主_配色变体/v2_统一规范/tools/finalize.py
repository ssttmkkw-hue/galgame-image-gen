"""Validate the generated asset pack, add relocatable layer metadata, and test mixing."""
import hashlib
import json
from pathlib import Path
import numpy as np
from PIL import Image
from mix_layers import mix
ROOT=Path(__file__).resolve().parents[1]
def write(path,value):
 Path(path).write_text(json.dumps(value,ensure_ascii=False,indent=2),encoding="utf-8")
def digest_image(path):
 return hashlib.sha256(np.ascontiguousarray(np.array(Image.open(path).convert("RGBA"))).tobytes()).hexdigest()
def main():
 qa=json.loads((ROOT/"QA_report.json").read_text(encoding="utf-8"))
 assert qa["expression_compositing_checks"]==270
 cache={}
 catalog={}
 for r in qa["records"]:
  assert r["outside_mask_changed_pixels"]==r["alpha_changed_pixels"]==r["protected_occlusion_changed_pixels"]==0
  base=ROOT/r["base"]
  if str(base) not in cache: cache[str(base)]=digest_image(base)
  out=ROOT/r["resolution_set"]/r["character_name"]/r["pose"]
  layerdir=out/"layers"/r["name"]
  meta_path=layerdir/"layer.json"
  meta=json.loads(meta_path.read_text(encoding="utf-8"))
  meta.update({"base_rgba_sha256":cache[str(base)],"character":r["character"],"character_name":r["character_name"],"pose":r["pose"],"resolution_set":r["resolution_set"],"body_relative_path":str(base.relative_to(ROOT)),"body_upscaled":r["resolution_set"].startswith("delivery")})
  write(meta_path,meta)
  key=r["character"]+"/"+r["resolution_set"]+"/"+r["pose"]
  if key not in catalog:
   catalog[key]={"character_name":r["character_name"],"body":str(base.relative_to(ROOT)),"canvas":r["canvas"],"body_upscaled":meta["body_upscaled"],"origin":meta["origin"],"expressions":[]}
  catalog[key]["expressions"].append({"id":r["name"],"index":r["expression_index"],"label":r["expression_label"],"components":r["components"],"layers":str(layerdir.relative_to(ROOT)),"preview":str((ROOT/r["output"]).relative_to(ROOT)) if r["output"] else None,"config":r["config"]})
 # Test component mixing for all 3 characters in both native/delivery sets.
 mix_checks=[]
 for cid,name in [("yukine","雪音"),("wakaba","若叶"),("shion","紫苑")]:
  for res in ["native_1024x1536","delivery_1664x2496"]:
   top=ROOT/res/name
   layers=top/"P01_daily"/"layers"
   eye=next(layers.glob("14_*/eyes.png"))
   mouth=next(layers.glob("02_*/mouth.png"))
   report=mix(top/"bodies"/"P01_daily.png",[eye,mouth],top/"P01_daily"/"mix"/"blink_half_talk.png")
   mix_checks.append(report)
 # Wrong-character layers must be rejected, so a project cannot silently misapply them.
 foreign=next((ROOT/"delivery_1664x2496"/"若叶"/"P01_daily"/"layers").glob("02_*/mouth.png"))
 try:
  mix(ROOT/"delivery_1664x2496"/"雪音"/"bodies"/"P01_daily.png",[foreign],ROOT/"prototype"/"invalid_mix_should_not_exist.png")
  raise RuntimeError("Wrong-character layer was unexpectedly accepted")
 except AssertionError as e:
  assert "different character" in str(e)
 # Validate every delivered preview and pose image.
 for res,size in [("native_1024x1536",(1024,1536)),("delivery_1664x2496",(1664,2496))]:
  for name in ["雪音","若叶","紫苑"]:
   top=ROOT/res/name
   bodies=list((top/"bodies").glob("*.png"))
   renders=list((top/"P01_daily").glob("*.png"))
   assert len(bodies)==3 and len(renders)==16,(name,len(bodies),len(renders))
   for p in bodies+renders:
    with Image.open(p) as im:
     im.load()
     assert im.size==size and im.mode=="RGBA",(p,im.size,im.mode)
     assert im.getchannel("A").getextrema()[0]==0
 # Record actual native sizes for all generator inputs/outputs, without claiming enlargement is native.
 sources=[]
 for group in ["sources","poses","reference_sheets"]:
  for p in sorted((ROOT/group).rglob("*.png")):
   with Image.open(p) as im:
    sources.append({"file":str(p.relative_to(ROOT)),"resolution":list(im.size),"mode":im.mode})
 write(ROOT/"asset_catalog.json",{"generator":"built-in image_gen","user_resolution_choice":"preserve native images plus separately upscaled delivery","delivery_canvas":[1664,2496],"native_body_canvas":[1024,1536],"body_upscaled":True,"neutral_expression":"00 = use fixed body, no extra face layer","sets":catalog,"source_images":sources})
 summary={"characters":3,"poses_per_character":3,"expressions_per_pose_including_neutral":16,"resolution_sets":2,"checked_expression_composites":270,"combined_layer_checks":len(mix_checks),"wrong_character_mix_rejected":True,"outside_mask_changed_pixels_max":0,"alpha_changed_pixels_max":0,"protected_occlusion_changed_pixels_max":0,"native_body_canvas":[1024,1536],"delivery_canvas":[1664,2496],"delivery_body_upscaled":True,"registration_applied":qa["registration_applied"],"catalog":"asset_catalog.json","detailed_qa":"QA_report.json"}
 write(ROOT/"验收结果.json",summary)
 print(json.dumps(summary,ensure_ascii=True))
if __name__=="__main__": main()
