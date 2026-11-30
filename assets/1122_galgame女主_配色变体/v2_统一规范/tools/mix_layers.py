"""Combine generated local face components without moving or changing the master body."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from PIL import Image

def rgba(path):
 return Image.open(path).convert("RGBA")
def digest(array):
 return hashlib.sha256(np.ascontiguousarray(array).tobytes()).hexdigest()
def mix(base_path,layers,out):
 master=rgba(base_path);initial=np.array(master)
 master_sha=digest(initial)
 result=initial.copy()
 support=np.zeros(initial.shape[:2],bool)
 details=[]
 for path in layers:
  path=Path(path)
  meta=json.loads((path.parent/"layer.json").read_text(encoding="utf-8"))
  assert meta["canvas"]==list(master.size),"Layer resolution differs from body."
  if "base_rgba_sha256" in meta:
   assert meta["base_rgba_sha256"]==master_sha,"Layer belongs to a different character, pose, or body revision."
  patch=np.array(rgba(path))
  x,y=meta["origin"];h,w=patch.shape[:2]
  assert x>=0 and y>=0 and x+w<=master.width and y+h<=master.height
  a=patch[:,:,3:4].astype(np.float32)/255
  region=result[y:y+h,x:x+w,:3]
  result[y:y+h,x:x+w,:3]=np.rint(region*(1-a)+patch[:,:,:3]*a).astype(np.uint8)
  support[y:y+h,x:x+w]|=patch[:,:,3]>0
  details.append({"path":str(path),"origin":[x,y],"component":path.stem})
 changed=np.any(initial!=result,axis=2)
 outside=int((changed & ~support).sum())
 alpha=int((initial[:,:,3]!=result[:,:,3]).sum())
 assert outside==0 and alpha==0
 out=Path(out);out.parent.mkdir(parents=True,exist_ok=True)
 Image.fromarray(result).save(out)
 report={"base":str(base_path),"layers":details,"canvas":list(master.size),"output":str(out),
         "outside_mask_changed_pixels":outside,"alpha_changed_pixels":alpha,
         "base_rgba_sha256":master_sha}
 out.with_suffix(".qa.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
 return report
if __name__=="__main__":
 p=argparse.ArgumentParser()
 p.add_argument("--base",required=True)
 p.add_argument("--layers",nargs="+",required=True)
 p.add_argument("--out",required=True)
 a=p.parse_args()
 print(json.dumps(mix(a.base,a.layers,a.out),ensure_ascii=True))
