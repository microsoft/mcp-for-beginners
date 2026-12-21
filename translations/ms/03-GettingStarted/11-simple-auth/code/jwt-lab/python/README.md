# Pelajari tuntutan JWT bertandatangan

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tandatangani dan sahkan token pengajaran setempat tanpa memulakan pelayan MCP.

## Perkara yang akan anda pelajari

Kenal pasti tuntutan JWT lazim dan terangkan perkara yang disahkan oleh tandatangan.

## Prasyarat

Gunakan CPython **3.13.17** dan **PyJWT[crypto]==2.15.1**.
Sampel MCP di sekitarnya menggunakan **mcp==2.3.0**; makmal prasyarat ini tidak
menyediakan titik akhir MCP.

## Sediakan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Pada macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Program ini menjana kunci RSA sementara, menandatangani JWT RS256 lima minit,
dan mengesahkan tandatangan, penerbit, khalayak dan tempoh sah sebelum mencetak tuntutan.
Kunci dan token tidak ditulis ke cakera.

Output ialah kamus Python yang mengandungi `iss` (penerbit), `aud` (khalayak
sasaran), `sub` (subjek), `client_id`, `scope`, `iat` (masa dikeluarkan), dan
`exp` (tamat tempoh). Masa berubah pada setiap kali dijalankan.

## Perkara yang anda pelajari

Token Web JSON (JWT) membawa tuntutan: pernyataan seperti siapa yang mengeluarkan token dan
untuk siapa token itu dimaksudkan. RS256 ialah algoritma tandatangan yang menggunakan kunci persendirian
untuk menandatangani dan kunci awam untuk mengesahkan. JWKS ialah set kunci awam terbitan yang
boleh digunakan oleh pengesah untuk menyemak tandatangan.

Penandatanganan JWT menunjukkan integriti, bukan log masuk OAuth atau pelayan kebenaran
. Kunci yang dijana oleh sampel ini hanya untuk pembelajaran; jangan gunakan makmal ini
untuk menjana token bagi pelayan yang dilindungi.
Pelayan [MCP asas](../../basic/python/README.md) sebaliknya mempercayai
JWKS penerbit luaran dan memerlukan token akses yang terikat pada sumber.

Jalankan [ujian Python bersama](../../../../tests/python/README.md) dari
akar repositori untuk makmal dan kes kegagalan pengesah HTTP sebenar.
Log masuk interaktif dan PKCE tidak dilaksanakan dalam makmal ini.

Rujukan: [penggunaan PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Penyelesaian masalah

Jika Python tidak dapat mengimport `jwt` atau `cryptography`, aktifkan persekitaran maya
dan jalankan semula `python -m pip install -r requirements.txt` dari direktori ini.

## Uji pemahaman anda

Adakah menandatangani JWT melaksanakan log masuk OAuth? Tidak. Penandatanganan menunjukkan integriti;
log masuk dan kebenaran memerlukan mekanisme tambahan.

## Ringkasan

Tandatangan JWT melindungi tuntutan daripada pengubahsuaian yang tidak dikesan; ia tidak
melaksanakan log masuk.

## Langkah seterusnya

Teruskan dengan [pelayan MCP asas](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->