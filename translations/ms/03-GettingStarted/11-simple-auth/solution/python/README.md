# Sahkan token akses OAuth berskop

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan MCP setempat yang menerima token berskop daripada penerbit yang dipercayai.

## Perkara yang akan anda pelajari

Sahkan tandatangan dan tuntutan token serta wajibkan skop tertentu.

## Prasyarat

Gunakan CPython **3.13.17**, **mcp==2.3.0**, dan **PyJWT==2.15.1**.
Anda memerlukan penerbit yang dipercayai dan boleh mengeluarkan token akses untuk sumber setempat ini.
Untuk istilah JWT, RS256 dan JWKS, lihat
[Makmal JWT](../../code/jwt-lab/python/README.md).

## Sediakan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pada macOS atau Linux, gunakan `source .venv/bin/activate` dan
`[ -e .env ] || cp .env.example .env`. Langkah penyalinan mengekalkan fail
`.env` yang sedia ada.
Tetapkan `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, dan `MCP_RESOURCE` untuk pelayan kebenaran dipercayai anda dan titik akhir setempat. Sumber itu mestilah
untuk perintah pelancaran ini.
`http://127.0.0.1:8000/mcp` dalam perintah pelancaran ini.
Dapatkan token akses dengan sumber itu/audiens dan skop yang tepat
`Admin.Write`; tetapkan `MCP_ACCESS_TOKEN`. Pengesah memerlukan `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, dan rentetan `scope` yang dipisahkan dengan ruang.
Pastikan konfigurasi penerbit konsisten dengan URL penerbit token yang tepat.
Gunakan HTTPS untuk penerbit dan JWKS di luar pembangunan setempat.

```powershell
python server.py
```

Dalam terminal lain dengan persekitaran yang sama, jalankan `python client.py`.
Hasilnya mengandungi masa semasa dengan ofset `+00:00` UTC.
Jangan sekali-kali komit `.env`. `util.py` mengesahkan token; ia tidak lagi menjana
token atau menulis bukti kelayakan ke `.env`.

## Perkara yang anda pelajari dan sahkan

Pelayan mengesahkan tandatangan RS256 melalui URL JWKS yang dikonfigurasikan,
penerbit, audiens, masa luput, tuntutan identiti dan keahlian skop yang tepat.
SDK `AuthSettings(validate_token_resource=True)` menambahkan pengikatan sumber.
SDK menyediakan metadata sumber terlindung RFC 9728 dan cabaran 401;
RFC 8707 mengikat token yang dikeluarkan kepada sumber ini.
Pelayan tidak memajukan token akses kepada perkhidmatan lain.

Peringkat [asas](../../code/basic/python/README.md) menggunakan pengesah ini bersama-sama tetapi
mewajibkan `mcp:read`; peringkat ini menunjukkan dasar kebenaran yang berbeza.
Makmal [JWT](../../code/jwt-lab/python/README.md) menerangkan tandatangan, bukan
pengeluaran OAuth. Tiada satu pun peringkat menggantikan pelayan kebenaran sebenar.

Jalankan [ujian Python yang dikongsi](../../../tests/python/README.md) dari
akar repositori. Ujian tersebut menggunakan pendengar HTTP sebenar dan JWKS khusus ujian
penerbit, pengepala bearer yang cacat, tandatangan tidak sah, penerbit/audiens/masa luput
kegagalan, semakan skop tepat, metadata, cap masa UTC dan semakan Host/Origin.
Ujian luar talian ini tidak membuktikan integrasi penerbit luaran atau
log masuk/PKCE; kedua-duanya memerlukan pelayan kebenaran berasingan yang dikonfigurasikan.

Corak sumber: [kebenaran SDK rasmi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Uji pemahaman anda

Adakah pelayan ini mengeluarkan token? Tidak. Pelayan ini mengesahkan token akses daripada pelayan
kebenaran yang dikonfigurasikan.

## Penyelesaian masalah

Jika klien tidak dapat menyambung, pastikan pelayan sedang berjalan pada port 8000.
Bagi ralat 401 atau 403, sahkan penerbit, audiens, masa luput dan skop token
`Admin.Write` sepadan dengan tetapan. Jangan kongsi token atau log yang mengandungi
token itu.

## Ringkasan

Pelayan mengesahkan token yang dibekalkan penerbit dan menguatkuasakan skop yang diwajibkan.

## Langkah seterusnya

Teruskan ke [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->