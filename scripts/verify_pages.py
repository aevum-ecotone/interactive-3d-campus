#!/usr/bin/env python3
from __future__ import annotations
import argparse,json,time,urllib.parse,urllib.request
EXPECTED={".glb":{"model/gltf-binary","application/octet-stream"},".ktx2":{"image/ktx2","application/octet-stream"},".wasm":{"application/wasm"}}
def fetch(url,attempts=12):
 last=None
 for attempt in range(attempts):
  try:
   req=urllib.request.Request(url,headers={"User-Agent":"interactive-3d-campus-pages-verifier/2.0"})
   with urllib.request.urlopen(req,timeout=20) as r:return r.read(),r.headers.get_content_type(),r.status
  except Exception as exc:
   last=exc
   if attempt+1<attempts:time.sleep(min(20,2+attempt*2))
 raise RuntimeError(f"GET failed after {attempts} attempts: {url}: {last}")
def main():
 ap=argparse.ArgumentParser();ap.add_argument("url");ap.add_argument("--report",default="pages-verification.json");args=ap.parse_args();base=args.url if args.url.endswith("/") else args.url+"/";report={"baseUrl":base,"checks":[],"success":False};failure=None
 try:
  html,mime,status=fetch(base);assert status==200 and mime=="text/html";assert "DATA-BLOCKED" in html.decode();report["checks"].append({"path":"","status":status,"mime":mime})
  payload,mime,status=fetch(urllib.parse.urljoin(base,"deployment.json"));d=json.loads(payload);assert d["status"]=="data-blocked";assert d["basePath"]==urllib.parse.urlparse(base).path;assert d["productionAssetsPublished"] is False and d["legacyPrototypePublished"] is False;report["deployment"]=d;report["checks"].append({"path":"deployment.json","status":status,"mime":mime})
  payload,mime,status=fetch(urllib.parse.urljoin(base,"assets/manifests/campus-assets.json"));assert json.loads(payload)["status"]=="data-blocked";report["checks"].append({"path":"assets/manifests/campus-assets.json","status":status,"mime":mime})
  for kind,rel in d["mimeProbes"].items():
   data,mime,status=fetch(urllib.parse.urljoin(base,rel));assert status==200 and data;assert mime in EXPECTED["."+kind],f"{rel}: {mime}";report["checks"].append({"path":rel,"status":status,"mime":mime,"bytes":len(data)})
  report["success"]=True
 except Exception as exc:report["error"]=str(exc);failure=exc
 finally:
  open(args.report,"w").write(json.dumps(report,ensure_ascii=False,indent=2)+"\n");print(json.dumps(report,ensure_ascii=False,indent=2))
 if failure:raise SystemExit(1)
if __name__=="__main__":main()
