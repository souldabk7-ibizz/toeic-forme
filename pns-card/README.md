# PNS Digital Business Card — สรัลพร ดาทอง

- `index.html` — หน้านามบัตร (พลิกหน้า-หลัง, บันทึกรายชื่อ, โทร/อีเมล/แผนที่, แชร์, QR เต็มจอ). ไฟล์เดียว เปิดบนมือถือได้ทันทีเมื่อโฮสต์
- `card.vcf` — ไฟล์ vCard (QR บนบัตรก็เข้ารหัสข้อมูลชุดเดียวกัน สแกนแล้วบันทึกได้แม้ออฟไลน์)
- `build.py` — แก้ข้อมูลใน `P = dict(...)` แล้วรัน `python3 build.py` เพื่อสร้าง vcf / QR / html / รูปสำหรับ Wallet ใหม่
- `wallet/` — ไฟล์สร้างบัตร Apple Wallet (.pkpass)

## ใช้งาน
1. โฮสต์โฟลเดอร์นี้ (GitHub Pages / Netlify / Cloudflare Pages / เซิร์ฟเวอร์บริษัท) — ต้องเป็น HTTPS
2. ทำ QR ของ URL นั้นไปวางบนสื่อ หรือส่งลิงก์ทาง LINE/อีเมล

## เพิ่มลง Wallet (ต้องมีบัญชีของคุณเอง)
**Apple Wallet** — ต้องมี Apple Developer ($99/ปี) → สร้าง Pass Type ID + certificate
1. แก้ `passTypeIdentifier` / `teamIdentifier` ใน `wallet/pass.json`
2. `python3 wallet/build_pkpass.py --cert pass.pem --key key.pem --wwdr AppleWWDRCA.pem --out wallet/PNS-Sarunporn.pkpass`
3. อัปโหลดไฟล์ไปกับหน้าเว็บ (เซิร์ฟเวอร์ส่ง `Content-Type: application/vnd.apple.pkpass`) — ปุ่ม Apple Wallet จะโผล่เองเมื่อพบไฟล์

**Google Wallet** — สมัคร Google Wallet API issuer (ฟรี) แล้วสร้าง Generic pass ด้วย service account → ได้ลิงก์ `https://pay.google.com/gp/v/save/<JWT>` ใส่ที่ `GOOGLE_WALLET_URL` ใน `index.html` ปุ่มจะโผล่เอง

> ไม่มีบัญชีก็ใช้งานได้: iPhone กด แชร์ → "เพิ่มไปยังหน้าจอโฮม" ให้เป็นไอคอนเปิดบัตรได้ทันที และ QR/ไฟล์ .vcf บันทึกลงรายชื่อได้เลย
