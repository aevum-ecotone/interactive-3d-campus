#!/usr/bin/env python3
"""Build the deployable DATA-BLOCKED status site for GitHub Pages.

The build injects the repository base path, publishes governance documents and
manifests, and creates tiny non-production MIME probes. It never publishes the
legacy procedural prototype as the product.
"""
from __future__ import annotations
import argparse
import json
import shutil
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def normalize_base(value: str) -> str:
    value = "/" + value.strip("/") if value.strip("/") else "/"
    return value if value.endswith("/") else value + "/"


def write_minimal_glb(path: Path) -> None:
    payload = b'{"asset":{"version":"2.0","generator":"Pages MIME probe; not a production asset"}}'
    payload += b" " * ((4 - len(payload) % 4) % 4)
    total = 12 + 8 + len(payload)
    path.write_bytes(struct.pack("<4sII", b"glTF", 2, total) + struct.pack("<II", len(payload), 0x4E4F534A) + payload)


def write_minimal_ktx2_signature(path: Path) -> None:
    identifier = b"\xABKTX 20\xBB\r\n\x1A\n"
    path.write_bytes(identifier + b"\x00" * 68)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="_site")
    ap.add_argument("--base-path", default="/interactive-3d-campus/")
    ap.add_argument("--sha", default="local")
    ap.add_argument("--ref", default="local")
    args = ap.parse_args()
    out = (ROOT / args.output).resolve()
    if out.exists(): shutil.rmtree(out)
    out.mkdir(parents=True)
    base = normalize_base(args.base_path)
    html = (ROOT / "index.html").read_text()
    if "<base " in html: raise SystemExit("Source index.html must not hard-code a base path")
    html = html.replace("<head>", f'<head>\n<base href="{base}">', 1)
    html = html.replace("</main></body>", '<section class="card" style="margin-top:26px"><h2>部署資訊</h2><p id="deploymentStatus">載入 deployment.json…</p></section><script>fetch("deployment.json",{cache:"no-store"}).then(r=>r.json()).then(d=>{document.getElementById("deploymentStatus").textContent=`狀態：${d.status} · commit ${d.sha.slice(0,12)} · base ${d.basePath}`}).catch(()=>{document.getElementById("deploymentStatus").textContent="無法讀取部署資訊"})</script></main></body>', 1)
    (out / "index.html").write_text(html)
    (out / ".nojekyll").touch()
    shutil.copy2(ROOT / "README.md", out / "README.md")
    shutil.copytree(ROOT / "docs", out / "docs")
    shutil.copytree(ROOT / "schemas", out / "schemas")
    shutil.copytree(ROOT / "assets/manifests", out / "assets/manifests")
    shutil.copy2(ROOT / "assets/world-origin.json", out / "assets/world-origin.json")
    (out / "assets/sources").mkdir(parents=True)
    shutil.copy2(ROOT / "assets/sources/candidates.json", out / "assets/sources/candidates.json")
    probes = out / "__probes__"; probes.mkdir()
    write_minimal_glb(probes / "mime-probe.glb")
    write_minimal_ktx2_signature(probes / "mime-probe.ktx2")
    (probes / "mime-probe.wasm").write_bytes(b"\x00asm\x01\x00\x00\x00")
    (probes / "README.txt").write_text("Generated deployment MIME probes only. These are not production campus assets.\n")
    deployment = {"project":"interactive-3d-campus","status":json.loads((ROOT / "assets/manifests/campus-assets.json").read_text())["status"],"sha":args.sha,"ref":args.ref,"basePath":base,"productionAssetsPublished":False,"legacyPrototypePublished":False,"mimeProbes":{"glb":"__probes__/mime-probe.glb","ktx2":"__probes__/mime-probe.ktx2","wasm":"__probes__/mime-probe.wasm"}}
    (out / "deployment.json").write_text(json.dumps(deployment, ensure_ascii=False, indent=2) + "\n")
    print(f"Pages artifact built at {out}; base={base}; status={deployment['status']}")

if __name__ == "__main__": main()
