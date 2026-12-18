# Lindungi titik akhir MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sambungkan klien MCP setempat kepada pelayan yang dilindungi oleh token yang diberikan penerbit.

## Perkara yang akan anda pelajari

Konfigurasikan pengesahan token dan bezakan pengesahan daripada pengeluaran token.

## Prasyarat

Gunakan CPython **3.13.17**, **mcp==2.3.0**, dan **PyJWT==2.15.1**.
Anda memerlukan penerbit dipercayai yang boleh mengeluarkan token akses untuk sumber setempat ini.
Untuk istilah JWT, RS256 dan JWKS, lihat [makmal JWT](../../jwt-lab/python/README.md).

## Sediakan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pada macOS atau Linux, gunakan `source .venv/bin/activate` dan
`[ -e .env ] || cp .env.example .env`. Langkah penyalinan tidak akan menggantikan
`.env` fail.
Tetapkan `OAUTH_ISSUER` dan `OAUTH_JWKS_URL` kepada penerbit dipercayai anda dan URL set kunci awamnya
dan tetapkan
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Dapatkan token akses RS256 daripada penerbit itu dengan khalayak/sumber yang sama
dengan `MCP_RESOURCE` dan skop tepat `mcp:read`. Letakkan token itu dalam `MCP_ACCESS_TOKEN`.
Gunakan HTTPS untuk penerbit dan JWKS di luar pembangunan setempat.

```powershell
python server.py
```

Jalankan `python client.py` dalam terminal kedua menggunakan persekitaran yang sama.
Klien menemui pelayan moden dan memanggil `get_time`, yang mengembalikan
cap masa UTC yang peka. Jangan sekali-kali serahkan `.env` atau gunakan kunci API penyedia sebagai token akses
MCP.

## Perkara yang dipelajari

SDK rasmi `TokenVerifier` dan `AuthSettings` menguatkuasakan pengesahan,
skop tepat dan pengikatan sumber. Peringkat ini menggunakan
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), yang menyemak tandatangan RS256
terhadap JWKS, penerbit, khalayak, tuntutan identiti yang diperlukan dan
tamat tempoh. Peringkat penyelesaian memerlukan `Admin.Write` dan bukannya `mcp:read`.
Tiada token tetap atau perisian tengah penghuraian pengepala tersuai yang tinggal.

SDK menerbitkan `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Panggilan tanpa pengesahan menerima 401 dengan `WWW-Authenticate` dan penunjuk metadata
. Token sah tanpa skop yang diperlukan menerima 403.
Meminta token untuk sumber yang tepat mematuhi RFC 8707.
Contoh ini menggunakan token sedia ada; ia tidak menunjukkan proses
log masuk, persetujuan atau PKCE interaktif.

Jalankan [ujian Python yang dikongsi](../../../../tests/python/README.md) dari punca
repositori. Ujian ini menggunakan penerbit JWKS setempat untuk ujian sahaja dengan tandatangan RSA sebenar,
bukan pengesah pintasan. Penyepaduan penerbit luaran memerlukan
bukti kelayakan dan penerbit yang dipercayai.

Corak sumber: [keizinan SDK rasmi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Uji pemahaman anda

Adakah contoh ini mengeluarkan token akses? Tidak. Ia mengesahkan token daripada penerbit yang dipercayai
penerbit.

## Penyelesaian masalah

Jika klien tidak dapat menyambung, pastikan pelayan berjalan pada port 8000.
Untuk ralat 401 atau 403, pastikan penerbit, khalayak, tamat tempoh dan `mcp:read`
skop token sepadan dengan tetapan. Jangan kongsi token atau log yang mengandunginya.

## Ringkasan

Pelayan mengesahkan token yang diberikan penerbit sebelum memproses permintaan.

## Seterusnya

Teruskan dengan [penyelesaian pengesahan](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->