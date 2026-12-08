#!/usr/bin/env python3
"""Build PNS digital business card: card.vcf, QR, index.html, wallet assets.
Usage: pip install segno pillow && python3 build.py"""
import io, pathlib, segno
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).parent
P = dict(
    first="สรัลพร", last="ดาทอง", first_en="Sarunporn", last_en="Dathong",
    org="Proactive Network & Service Co., Ltd.", title="Sales Executive",
    tel="085-664-2911", tel_intl="+66856642911", email="sarunporn.d@proact-ns.com",
    street="222/7 Eco Space, Bangna-Trad KM.10", city="Bangplee",
    region="Samutprakarn", zip="10540", country="Thailand",
)
BS = chr(92)  # backslash
esc = lambda s: s.replace(BS, BS * 2).replace(",", BS + ",").replace(";", BS + ";")

VCARD = "\r\n".join([
    "BEGIN:VCARD", "VERSION:3.0",
    f"N:{esc(P['last'])};{esc(P['first'])};;;",
    f"FN:{P['first']} {P['last']}",
    f"NICKNAME:{P['first_en']} {P['last_en']}",
    f"ORG:{esc(P['org'])}", f"TITLE:{P['title']}",
    f"TEL;TYPE=CELL,VOICE:{P['tel_intl']}",
    f"EMAIL;TYPE=WORK:{P['email']}",
    f"ADR;TYPE=WORK:;;{esc(P['street'])};{P['city']};{P['region']};{P['zip']};{P['country']}",
    "END:VCARD", ""])
(ROOT / "card.vcf").write_bytes(VCARD.encode("utf-8"))

# QR (SVG, navy on white, vCard payload so it works offline)
qr = segno.make(VCARD, error="l", encoding="utf-8", micro=False)
buf = io.BytesIO()
qr.save(buf, kind="svg", dark="#1f5278", light="#ffffff", border=0,
        scale=1, xmldecl=False, svgns=True, nl=False)
qr_svg = buf.getvalue().decode()
w = qr.symbol_size(border=0, scale=1)[0]
qr_svg = qr_svg.replace(' class="segno"', "").replace("<svg ", f'<svg class="qr" viewBox="0 0 {w} {w}" shape-rendering="crispEdges" ', 1)

html = (ROOT / "index.template.html").read_text(encoding="utf-8")
html = html.replace("{{QR_SVG}}", qr_svg)
(ROOT / "index.html").write_text(html, encoding="utf-8")

# Wallet images (logo on navy / icon)
def logo(size, bg=None, fg=True):
    s = 4; W = size * s
    im = Image.new("RGBA", (W, W), bg or (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = W * 0.8 / 140; ox = W * 0.1; oy = (W - 142 * k) / 2
    pt = lambda x, y: (ox + x * k, oy + y * k)
    A, L, R, C = (70, 0), (0, 142), (140, 142), (70, 92)
    a, b = (45, 51), (95, 51)
    d.polygon([pt(*A), pt(*b), pt(*C), pt(*a)], fill="#67bd93")
    d.polygon([pt(*a), pt(*L), pt(*C)], fill="#f3f6f8")
    d.polygon([pt(*b), pt(*R), pt(*C)], fill="#9fb2c2")
    d.polygon([pt(*L), pt(*R), pt(*C)], fill="#d2dce3")
    return im.resize((size, size), Image.LANCZOS)
wd = ROOT / "wallet"
for n, sz in (("icon.png", 29), ("icon@2x.png", 58), ("icon@3x.png", 87),
              ("logo.png", 50), ("logo@2x.png", 100), ("logo@3x.png", 150)):
    logo(sz, bg="#1f5278" if n.startswith("icon") else None).save(wd / n)
print("built:", [p.name for p in ROOT.iterdir()])
