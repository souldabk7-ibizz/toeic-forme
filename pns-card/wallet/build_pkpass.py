#!/usr/bin/env python3
"""Create a signed Apple Wallet .pkpass.
Needs (from your Apple Developer account -> Certificates -> Pass Type ID):
  --cert pass.pem  --key key.pem  --wwdr AppleWWDRCA.pem  [--key-pass secret]
and pass.json edited with your passTypeIdentifier / teamIdentifier."""
import argparse, hashlib, json, pathlib, subprocess, tempfile, zipfile
a = argparse.ArgumentParser()
a.add_argument("--cert", required=True); a.add_argument("--key", required=True)
a.add_argument("--wwdr", required=True); a.add_argument("--key-pass")
a.add_argument("--out", default="PNS-Sarunporn.pkpass")
o = a.parse_args()
here = pathlib.Path(__file__).parent
vcard = (here.parent / "card.vcf").read_text(encoding="utf-8")
files = {"pass.json": json.dumps(json.loads((here / "pass.json").read_text(encoding="utf-8")
         .replace("__VCARD__", json.dumps(vcard)[1:-1])), ensure_ascii=False).encode()}
for n in ("icon.png","icon@2x.png","icon@3x.png","logo.png","logo@2x.png","logo@3x.png"):
    files[n] = (here / n).read_bytes()
manifest = json.dumps({n: hashlib.sha1(b).hexdigest() for n, b in files.items()}).encode()
with tempfile.TemporaryDirectory() as t:
    m = pathlib.Path(t, "manifest.json"); m.write_bytes(manifest); s = pathlib.Path(t, "signature")
    cmd = ["openssl","smime","-binary","-sign","-certfile",o.wwdr,"-signer",o.cert,"-inkey",o.key,
           "-in",str(m),"-out",str(s),"-outform","DER"]
    if o.key_pass: cmd += ["-passin", "pass:" + o.key_pass]
    subprocess.run(cmd, check=True)
    with zipfile.ZipFile(o.out, "w", zipfile.ZIP_DEFLATED) as z:
        for n, b in files.items(): z.writestr(n, b)
        z.writestr("manifest.json", manifest); z.writestr("signature", s.read_bytes())
print("wrote", o.out)
