# Lindungi endpoint MCP

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hubungkan klien MCP lokal ke server yang dilindungi oleh token dari penerbit.

## Yang akan Anda pelajari

Konfigurasikan verifikasi token dan bedakan autentikasi dari penerbitan token.

## Prasyarat

Gunakan CPython **3.13.17**, **mcp==2.3.0**, dan **PyJWT==2.15.1**.
Anda memerlukan penerbit tepercaya yang dapat menerbitkan token akses untuk sumber daya lokal ini.
Untuk istilah JWT, RS256, dan JWKS, lihat [lab JWT](../../jwt-lab/python/README.md).

## Siapkan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Di macOS atau Linux, gunakan `source .venv/bin/activate` dan
`[ -e .env ] || cp .env.example .env`. Langkah penyalinan ini mempertahankan file
`.env` .
Atur `OAUTH_ISSUER` dan `OAUTH_JWKS_URL` ke penerbit tepercaya Anda dan URL kumpulan kunci
publiknya, lalu atur
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Dapatkan token akses RS256 dari penerbit tersebut dengan audiens/sumber daya yang sama
dengan `MCP_RESOURCE` dan cakupan persis `mcp:read`. Simpan di `MCP_ACCESS_TOKEN`.
Gunakan HTTPS untuk penerbit dan JWKS di luar pengembangan lokal.

```powershell
python server.py
```

Jalankan `python client.py` di terminal kedua dengan lingkungan yang sama.
Klien menemukan server modern dan memanggil `get_time`, yang mengembalikan
stempel waktu UTC dengan informasi zona waktu. Jangan pernah melakukan commit terhadap `.env` atau menggunakan kunci API penyedia sebagai token akses
MCP.

## Yang akan Anda pelajari

SDK resmi `TokenVerifier` dan `AuthSettings` menerapkan autentikasi,
cakupan persis, dan pengikatan sumber daya. Tahap ini menggunakan
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), yang memeriksa tanda tangan
RS256 terhadap JWKS, penerbit, audiens, klaim identitas wajib, dan
Tahap solusi mewajibkan `Admin.Write` alih-alih `mcp:read`.
Tidak ada token tetap atau middleware penguraian header khusus yang tersisa.

SDK menyediakan `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Panggilan tanpa autentikasi menerima 401 dengan `WWW-Authenticate` penunjuk metadata.
Token valid tanpa cakupan yang diwajibkan menerima 403.
Meminta token untuk sumber daya yang persis sama mengikuti RFC 8707.
Contoh ini menggunakan token yang sudah ada; contoh ini tidak memperagakan
login interaktif, persetujuan, atau PKCE.

Jalankan [pengujian Python bersama](../../../../tests/python/README.md) dari
akar repositori. Pengujian ini menggunakan penerbit JWKS lokal khusus pengujian dengan tanda tangan RSA sungguhan,
bukan verifier yang melewati pemeriksaan. Integrasi penerbit eksternal memerlukan
kredensial dan penerbit tepercaya.

Pola sumber: [otorisasi SDK resmi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Periksa pemahaman Anda

Apakah contoh ini menerbitkan token akses? Tidak. Contoh ini memvalidasi token dari penerbit
tepercaya.

## Pemecahan masalah

Jika klien tidak dapat terhubung, pastikan server berjalan di port 8000.
Untuk respons 401 atau 403, pastikan penerbit, audiens, masa berlaku, dan `mcp:read`
cakupan token sesuai dengan pengaturan. Jangan bagikan token atau log yang memuatnya.

## Ringkasan

Server memvalidasi token dari penerbit sebelum melayani permintaan.

## Langkah berikutnya

Lanjutkan dengan [solusi autentikasi](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->