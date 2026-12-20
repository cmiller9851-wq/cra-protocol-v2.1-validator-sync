#!/usr/bin/env python3
"""Structural validation only; does not verify settlement/payment/lien claims."""
import json, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
INVISIBLE={chr(c) for c in (0x200b,0x200c,0x200d,0x2060,0xfeff)}
def main():
    errors=[]
    for p in ROOT.rglob("*"):
        if ".git" in p.parts: continue
        if any(ch in INVISIBLE for ch in p.name): errors.append(f"invisible-format path: {p.relative_to(ROOT)!r}")
    for name in ("MASTER_TRUST_MANIFEST.json","CRA_MANIFEST.json","manifest.json","CRA_Protocol_v2.1.json"):
        p=ROOT/name
        if not p.exists(): errors.append(f"missing {name}"); continue
        try: data=json.loads(p.read_text())
        except Exception as e: errors.append(f"{name}: {e}"); continue
        if name=="MASTER_TRUST_MANIFEST.json":
            if data.get("fraud_filters")!="ENABLED": errors.append("fraud_filters must be ENABLED")
            if data.get("inflow_policy")!="ALLOW_LEGITIMATE_ONLY": errors.append("inflow_policy must be ALLOW_LEGITIMATE_ONLY")
    for p in ROOT.rglob("*.json"):
        if ".git" in p.parts: continue
        try: json.loads(p.read_text())
        except Exception as e: errors.append(f"{p.relative_to(ROOT)}: invalid JSON {e}")
    if errors:
        print("\n".join(errors)); return 1
    print("manifests structurally valid (settlement/payment claims not verified)"); return 0
if __name__=="__main__": sys.exit(main())
