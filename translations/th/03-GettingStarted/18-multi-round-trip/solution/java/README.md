# ไคลเอ็นต์ elicitation โหมด URL ใน Java

> บทเรียนนี้มุ่งเป้าไปที่ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

นี่คือพอร์ต Java ของ `url_client.py`ซึ่งเป็นไคลเอ็นต์จากบทเรียน
[แล็บโหมด URL](../../README.md#run-the-url-mode-lab)โดยใช้เฉพาะ
API (`io.modelcontextprotocol.modern`) ของ
[MCP Java SDK 2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0)
อย่างเป็นทางการ และสื่อสารกับ `url_server.py`ไม่มีเซิร์ฟเวอร์ Java สำหรับแล็บนี้

ไคลเอ็นต์แสดงชื่อเซิร์ฟเวอร์ URL แบบเต็ม และโฮสต์ปลายทาง จากนั้น
จะขอความยินยอมก่อนเปิดสิ่งใดก็ตาม โดยจะไม่ส่งคำขอไปยัง URL เอง และ
จะทราบผลก็ต่อเมื่อลองเรียก `tools/call`.

## ข้อกำหนดเบื้องต้น

- Temurin JDK 25 (ตรวจสอบกับเวอร์ชัน 25.0.5.1+2 แล้ว) และ Maven 3.9.x
- สภาพแวดล้อม [ของโซลูชัน Python](../python/README.md) ซึ่งใช้รัน
  `url_server.py` และการตรวจสอบความเท่าเทียม

## สร้างและทดสอบ

ใน `solution/java`:

```powershell
mvn -B -ntp verify
```

Expect `Tests run: 4, Failures: 0, Errors: 0, Skipped: 0` และ
`BUILD SUCCESS`โดยการ build จะเขียนไฟล์ไว้ใน `target/url-client.jar`.

## เรียกใช้

เมื่อใช้ STDIO ไคลเอ็นต์จะเริ่มทำงาน `../python/url_server.py` ด้วย `python` จาก
ของคุณ `PATH`เปิดใช้งานสภาพแวดล้อม Python จากนั้นใน `solution/java`:

```powershell
java -jar target/url-client.jar
```

เพิ่ม `--python <path>` เพื่อใช้ตัวแปลภาษาอื่น `--no-browser` เพื่อพิมพ์
URL แทนการเปิดเบราว์เซอร์ หรือ `--city` เพื่อเปลี่ยนเมือง

พิมพ์ `open`เบราว์เซอร์เริ่มต้นของคุณจะเปิดหน้าเว็บ ลงชื่อเข้าใช้ในชื่อ `local-process`,
ป้อนคีย์สมมติ เช่น `demo-key-12345`แล้วเลือก **เชื่อมต่อ**. กลับไปที่
เทอร์มินัลแล้วกด Enter

สำหรับ HTTP ให้เริ่มเซิร์ฟเวอร์ใน `solution/python` โดยเปิดใช้งานสภาพแวดล้อมไว้:

```powershell
python -W error url_server.py --http
```

จากนั้น ในเทอร์มินัลอีกหน้าต่างหนึ่งใน `solution/java`:

```powershell
java -jar target/url-client.jar --url http://127.0.0.1:8118/mcp
```

ไคลเอ็นต์จะส่ง `Bearer local-alice`ดังนั้นให้ลงชื่อเข้าใช้หน้าเว็บในชื่อ `local-alice`.
การรันนี้ใช้ `--no-browser`และกด Enter หนึ่งครั้งก่อนที่ขั้นตอนในเบราว์เซอร์จะ
เสร็จสิ้น พอร์ตและลิงก์ ID จะแตกต่างกันในการรันแต่ละครั้ง:

<!-- markdownlint-disable MD013 -->
```text
input_required: original request has ended
Server "Demo forecast" (http://127.0.0.1:8118/mcp) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Copy the full URL above into your browser.
Finish in the browser, then press Enter to retry (or type cancel):
input_required: original request has ended
The server says the browser step isn't finished yet.
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```
<!-- markdownlint-enable MD013 -->

เริ่มเซิร์ฟเวอร์ใหม่ เรียกใช้ไคลเอ็นต์อีกครั้ง แล้วพิมพ์ `decline` เพื่อดู
ผลลัพธ์ที่ไม่สำเร็จอย่างชัดเจน:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

## ตรวจสอบความเท่าเทียมกับไคลเอ็นต์ Python

เมื่อเปิดใช้งานสภาพแวดล้อม Python แล้ว ให้ทำใน `solution/java`หลังจาก build เสร็จ:

```powershell
python -W error parity_check.py
```

Expect `Ran 6 tests` และ `OK`โดยแต่ละสถานการณ์จะเริ่ม `url_server.py`,
ใหม่ เพราะเซิร์ฟเวอร์จดจำคีย์ที่เชื่อมต่อไว้ สคริปต์จะพิมพ์
คำตอบของบุคคลนั้นและทำหน้าที่เป็นเบราว์เซอร์ โดยโหลดหน้าเว็บ จากนั้นส่งแบบฟอร์มด้วย
ของหน้าเว็บเอง `Origin`ไม่มีการเปิดเบราว์เซอร์จริง การทดสอบพิสูจน์ว่า:

- `test_http_open_connect_and_retry`: เมื่อตัดพอร์ตและลิงก์ ID ออกแล้ว
  บันทึกการทำงานของ Java และ Python จะเหมือนกัน ทั้งคู่แสดงการขอความยินยอม การลองซ้ำก่อนเวลา ขั้นตอนในเบราว์เซอร์ แล้วตามด้วย
  การลองซ้ำ `complete:`.
- `test_http_decline`: บันทึกการทำงานเหมือนกันและจบด้วย `error: decline:`.
- `test_http_unrecognized_answer_cancels`: บันทึกการทำงานเหมือนกัน โดย
  คำตอบที่ไม่รู้จักจะยกเลิกและไม่เปิดเบราว์เซอร์
- `test_stdio_open_connect_and_retry`: บันทึกการทำงานผ่าน STDIO เหมือนกัน โดยมี
  การ `local-process` ลงชื่อเข้าใช้
- `test_unknown_result_type_is_invalid_not_complete`: พร็อกซีเปลี่ยน
  ค่าท้ายสุด `resultType` เป็น `mystery`ทำให้ไคลเอ็นต์ Java ล้มเหลวแทนที่จะ
  พิมพ์ผลลัพธ์
- `test_known_gap_absent_result_type_is_accepted_as_complete`: พร็อกซีลบ
  ค่าท้ายสุด `resultType`ทำให้ไคลเอ็นต์ Java ยอมรับผลลัพธ์ว่าสมบูรณ์
  ดู [สิ่งที่ Java SDK ทำได้และทำไม่ได้ในกรณีนี้](#what-the-java-sdk-does-and-doesnt-do-here).

การทดสอบ JUnit ใน `UrlClientTest` ครอบคลุมการตรวจสอบ URL การ escape อักขระควบคุม
และอักขระที่ดูคล้ายกัน การขอความยินยอม และการไม่เปิดลิงก์ซ้ำ

## ขั้นตอนแบบฝึกหัดและหลักฐาน

นี่คือหกขั้นตอนของแบบฝึกหัดตรวจสอบความเท่าเทียมของ Java ในบทเรียน

1. **ประกาศ `elicitation.url` ในทุกคำขอ.** ไคลเอ็นต์ลงทะเบียนเฉพาะ
   ตัวจัดการ URL ด้วย `ToolSpec.urlElicitation`และ SDK จะสร้างความสามารถของไคลเอ็นต์สำหรับแต่ละ
   คำขอจากตัวจัดการที่ลงทะเบียนไว้ `url_server.py`
   ปฏิเสธคำขอที่ไม่มี `elicitation.url` ด้วย `-32021` ก่อนที่จะสร้าง
   ลิงก์ ดังนั้นการเรียกครั้งแรกและการลองซ้ำก่อนเวลาจึงพิสูจน์เรื่องนี้ได้ทั้งคู่
2. **แสดงเซิร์ฟเวอร์ URL แบบเต็ม และโฮสต์ จากนั้นขอความยินยอม.** ดู
   `UrlModeUser.consent`; บันทึกการทำงานตรงกับของไคลเอ็นต์ Python
3. **เปิดหลังจาก `open`.** มีเพียง `open` เท่านั้นที่เรียก `java.awt.Desktop.browse` (หรือ
   พิมพ์ URL พร้อม `--no-browser`)ไคลเอ็นต์ไม่มีเส้นทางโค้ดที่ส่ง
   คำขอไปยัง URL `onlyOpenStartsTheBrowser` ตรวจสอบกฎการขอความยินยอม
4. **ลองเรียกเดิมซ้ำ.** แต่ละ `callOnce()` ครั้งจะส่งคำขอ JSON-RPC ใหม่
   พร้อม ID ใหม่ การลองซ้ำใช้ arguments เดิม โดยคง `requestState`,
   และ `inputResponses.connect`ไว้ตามเดิม เซิร์ฟเวอร์ยอมรับสถานะที่ปิดผนึกไว้ ซึ่ง
   ผูกกับผู้เรียกและ arguments แล้วดำเนินการจนเสร็จ
5. **ปฏิเสธ `resultType`.** ที่ไม่รู้จัก โดย SDK ทำเช่นนี้ตามที่
   `test_unknown_result_type_is_invalid_not_complete` แสดง ส่วนกรณีที่ไม่มี
   `resultType` เป็นช่องว่างที่ทราบอยู่แล้ว ซึ่งจะอธิบายต่อไป
6. **พิมพ์บรรทัดเดียวกับไคลเอ็นต์ Python.** การทดสอบบันทึกการทำงานทั้งสี่รายการ
   เปรียบเทียบผลลัพธ์ทั้งหมด รวมถึงบรรทัด `complete:` และ `error: decline:` ด้วย

## สิ่งที่ Java SDK ทำได้และทำไม่ได้ในกรณีนี้

- **ทำได้:** `ToolSpec.callOnce()` ส่งคืนค่าเป็น `CallToolResult` หรือ
  `InputRequiredResult`ดังนั้นไคลเอ็นต์จึงจัดการรอบการทำงานเองและพิมพ์แต่ละ
  `input_required` บรรทัด เช่นเดียวกับไคลเอ็นต์ Python `call()` จะจัดการรอบการทำงาน
  ให้คุณผ่านตัวจัดการที่ลงทะเบียนไว้ ดูที่
  [การจัดการรอบการทำงานด้วยตนเอง](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/docs/client-modern.md#running-the-rounds-yourself).
- **ทำได้:** แต่ละคำขอจะระบุเฉพาะโหมด elicitation ที่มี
  ตัวจัดการ ไคลเอ็นต์นี้ระบุเฉพาะโหมด URL ส่วนไคลเอ็นต์ Python ระบุทั้งโหมดฟอร์ม
  และ URL เพราะ SDK ของไคลเอ็นต์นั้นประกาศทั้งสองโหมดสำหรับ callback เดียว
- **ทำไม่ได้:** การปฏิเสธกรณีที่ไม่มี `resultType`ตั้งแต่ 2026-07-28 เป็นต้นไป ผลลัพธ์
  จะมี `resultType`และไคลเอ็นต์จะถือว่าค่าที่ไม่มีเป็น `complete` เฉพาะ
  สำหรับเซิร์ฟเวอร์ที่ใช้ revision ก่อนหน้านั้น Java SDK 2.2.0 จะถอดรหัสค่าที่ไม่มีเป็น
  `complete` สำหรับเซิร์ฟเวอร์ทุกเวอร์ชัน และ record ที่ถอดรหัสแล้วไม่ได้ระบุว่าค่านั้น
  ไม่มีอยู่ตั้งแต่แรก ดังนั้นไคลเอ็นต์นี้จึงเพิ่มการตรวจสอบดังกล่าวไม่ได้ `url_client.py` ปฏิเสธค่านั้น
- **แตกต่างตามการออกแบบ:** การจบอินพุตในเทอร์มินัลถือเป็น `cancel`.
  ไคลเอ็นต์ Python จะหยุดด้วย `EOFError`.
- **แตกต่างตามการออกแบบ:** ไคลเอ็นต์แยกวิเคราะห์ URL ด้วย `java.net.URI`ซึ่ง
  เข้มงวดกว่าของ Python `urlsplit`ไคลเอ็นต์จะยกเลิก URL ที่ `URI` แยกวิเคราะห์ไม่ได้
  ไคลเอ็นต์อ่านโฮสต์จาก raw authority ดังนั้นโฮสต์ที่ไม่ใช่ ASCII ก็ยังแสดงคำเตือนเรื่อง
  Punycode
- **ยังไม่ได้ตรวจสอบ:** การเปิดเบราว์เซอร์จริงด้วย `Desktop.browse`การทดสอบอัตโนมัติ
  ใช้ `--no-browser`จึงไม่มีการเริ่มเบราว์เซอร์
- **ไม่ครอบคลุม:** เซิร์ฟเวอร์โหมด URL ของ Java โหมดฟอร์ม Tasks และ
  ส่วนขยายอื่น ๆ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ปฏิเสธความรับผิดชอบ**:
เอกสารนี้ได้รับการแปลโดยใช้บริการแปลภาษา AI [Co-op Translator](https://github.com/Azure/co-op-translator) ขณะที่เราพยายามให้ความถูกต้อง โปรดทราบว่าการแปลโดยอัตโนมัติอาจมีข้อผิดพลาดหรือความไม่ถูกต้อง เอกสารต้นฉบับในภาษาต้นทางควรถูกพิจารณาเป็นแหล่งข้อมูลที่เชื่อถือได้ สำหรับข้อมูลที่สำคัญ แนะนำให้ใช้การแปลโดยมนุษย์มืออาชีพ เราไม่รับผิดชอบต่อความเข้าใจผิดหรือการตีความที่ผิดพลาดที่เกิดขึ้นจากการใช้การแปลนี้
<!-- CO-OP TRANSLATOR DISCLAIMER END -->