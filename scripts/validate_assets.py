#!/usr/bin/env python3
from __future__ import annotations
import hashlib,json,struct,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; MANIFEST_PATH=ROOT/"assets/manifests/campus-assets.json"; REQUIRED_PLAYER_CLIPS={"Idle","Walk","Run","TurnLeft","TurnRight","StairsUp","StairsDown","DoorInteract","ElevatorInteract"}; ERRORS=[]; WARNINGS=[]
def error(m):ERRORS.append(m)
def sha256(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
def parse_glb(p):
 raw=p.read_bytes();magic,version,length=struct.unpack_from("<4sII",raw,0)
 if magic!=b"glTF" or version!=2 or length!=len(raw):raise ValueError("invalid glTF 2.0 GLB header")
 chunk_len,chunk_type=struct.unpack_from("<II",raw,12)
 if chunk_type!=0x4E4F534A:raise ValueError("first chunk is not JSON")
 return json.loads(raw[20:20+chunk_len].decode().rstrip(" \t\r\n\x00"))
def assets(m):
 return [dict(a,manifestGroup=g) for g in ("realityBase","buildings","characters","props") for a in m.get(g,[])]
def main():
 m=json.loads(MANIFEST_PATH.read_text())
 if m.get("schemaVersion")!="2.0.0":error("manifest schemaVersion must be 2.0.0")
 if m.get("productionFallbackAllowed") is not False:error("productionFallbackAllowed must be false")
 origin=json.loads((ROOT/m["world"]["originFile"]).read_text())
 if m.get("status") in {"vertical-slice","production"} and (origin.get("status")!="approved" or not origin.get("epsg")):error("approved world origin required")
 declared=set();counts={"realityBase":0,"buildings":0,"characters":0};ids=set();aa=assets(m)
 for a in aa:
  aid=a.get("id");uri=a.get("uri")
  if not aid or aid in ids:error(f"missing/duplicate id: {aid}");continue
  ids.add(aid)
  if not uri:error(f"{aid}: missing uri");continue
  p=(ROOT/uri).resolve();declared.add(p)
  if not p.exists():error(f"{aid}: file not found: {uri}");continue
  if p.is_file() and a.get("sha256")!=sha256(p):error(f"{aid}: sha256 mismatch")
  if a.get("units")!="meters" or a.get("coordinateFrame")!="ENU_Y_UP_METERS":error(f"{aid}: units/frame contract violated")
  if not a.get("source") or not a.get("license") or not a.get("review"):error(f"{aid}: source/license/review required")
  if a.get("status")=="production":counts[a["manifestGroup"]]+=1
  if p.suffix.lower()==".glb":
   try:g=parse_glb(p)
   except Exception as exc:error(f"{aid}: invalid GLB: {exc}");continue
   if a.get("kind")=="character-glb":
    if not g.get("skins"):error(f"{aid}: no skin")
    clips={x.get("name") for x in g.get("animations",[])}
    if a.get("role")=="player" and REQUIRED_PLAYER_CLIPS-clips:error(f"{aid}: missing clips")
  if a.get("kind")=="streamed-sog" and not (p/"lod-meta.json" if p.is_dir() else p).exists():error(f"{aid}: missing lod-meta.json")
  if a.get("kind")=="3dtiles" and not (p/"tileset.json" if p.is_dir() else p).exists():error(f"{aid}: missing tileset.json")
 un=[str(p.relative_to(ROOT)) for p in ROOT.joinpath("assets").rglob("*.glb") if p.resolve() not in declared]
 if un:error("unmanifested GLB: "+", ".join(un))
 if m.get("status") in {"vertical-slice","production"}:
  for g in counts:
   if not counts[g]:error(f"{m['status']} requires production {g}")
 else:print("STATUS: data-blocked — no claim of a completed reality vertical slice is permitted.")
 for w in WARNINGS:print("WARNING:",w)
 if ERRORS:
  for x in ERRORS:print("ERROR:",x,file=sys.stderr)
  return 1
 print(f"Asset validation passed: {len(aa)} governed assets; {len(WARNINGS)} warnings.");return 0
if __name__=="__main__":raise SystemExit(main())
