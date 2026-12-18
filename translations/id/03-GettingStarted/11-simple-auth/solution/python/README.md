# Verifikasi token akses OAuth dengan cakupan terbatas

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server MCP lokal yang menerima token dengan cakupan terbatas dari penerbit tepercaya.

## Yang akan Anda pelajari

Verifikasi tanda tangan dan klaim token serta wajibkan cakupan tertentu.

## Prasyarat

Gunakan CPython **3.13.17**, **mcp==2.3.0**, dan **PyJWT==2.15.1**.
Anda memerlukan penerbit tepercaya yang dapat menerbitkan token akses untuk sumber daya lokal ini.
Untuk istilah JWT, RS256, dan JWKS, lihat
[lab JWT](../../code/jwt-lab/python/README.md).

## Siapkan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Di macOS atau Linux, gunakan `source .venv/bin/activate` dan
`[ -e .env ] || cp .env.example .env`. Langkah penyalinan mempertahankan
`.env` file yang sudah ada.
Tetapkan `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, dan `MCP_RESOURCE` untuk server otorisasi tepercaya Anda
dan endpoint lokal. Sumber daya harus
`http://127.0.0.1:8000/mcp` untuk perintah peluncuran ini.
Dapatkan token akses dengan sumber daya itu/audiens dan cakupan yang persis sama
`Admin.Write`; tetapkan `MCP_ACCESS_TOKEN`. Verifikator mewajibkan `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, dan string `scope` yang dipisahkan spasi.
Pastikan konfigurasi penerbit konsisten dengan URL penerbit yang persis tercantum dalam token.
Gunakan HTTPS untuk penerbit dan JWKS di luar pengembangan lokal.

```powershell
python server.py
```

Di terminal lain dengan lingkungan yang sama, jalankan `python client.py`.
Hasilnya berisi waktu saat ini dengan `+00:00` offset UTC.
Jangan pernah commit `.env`. `util.py` memverifikasi token; kini tidak lagi membuat
token atau menulis kredensial ke `.env`.

## Yang Anda pelajari dan verifikasi

Server memvalidasi tanda tangan RS256 melalui URL JWKS yang dikonfigurasi,
penerbit, audiens, masa berlaku, klaim identitas, dan keanggotaan cakupan yang persis.
SDK `AuthSettings(validate_token_resource=True)` menambahkan pengikatan sumber daya.
SDK menyediakan metadata sumber daya terlindungi RFC 9728 dan tantangan 401;
RFC 8707 mengikat token yang diterbitkan ke sumber daya ini.
Server tidak meneruskan token akses ke layanan lain.

Tahap [dasar](../../code/basic/python/README.md) menggunakan verifikator yang sama tetapi
mewajibkan `mcp:read`; tahap ini menunjukkan kebijakan otorisasi yang berbeda.
Lab [JWT](../../code/jwt-lab/python/README.md) menjelaskan tanda tangan, bukan
penerbitan OAuth. Tidak satu pun tahap menggantikan server otorisasi sungguhan.

Jalankan [pengujian Python bersama](../../../tests/python/README.md) dari
root repositori. Pengujian ini menjalankan listener HTTP sungguhan dan menguji JWKS
penerbit khusus pengujian, header bearer yang cacat, tanda tangan tidak valid, serta kegagalan validasi penerbit,/audiens/dan masa berlaku
yang tidak valid, pemeriksaan cakupan persis, metadata, stempel waktu UTC, serta pemeriksaan Host/dan Origin.
Pengujian offline ini tidak membuktikan integrasi dengan penerbit eksternal atau
login/PKCE; keduanya memerlukan server otorisasi terpisah yang dikonfigurasi.

Pola sumber: [otorisasi SDK resmi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Uji pemahaman Anda

Apakah server ini menerbitkan token? Tidak. Server ini memvalidasi token akses dari server
otorisasi yang dikonfigurasi.

## Pemecahan masalah

Jika klien tidak dapat terhubung, periksa apakah server berjalan di port 8000.
Untuk 401 atau 403, pastikan penerbit, audiens, masa berlaku, dan
`Admin.Write` cakupan sesuai dengan pengaturan. Jangan bagikan token atau log yang berisi
token itu.

## Ringkasan

Server memvalidasi token yang disediakan penerbit dan menerapkan cakupan yang diwajibkan.

## Berikutnya

Lanjutkan ke [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->