# Pelajari klaim JWT yang ditandatangani

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tandatangani dan verifikasi token pembelajaran lokal tanpa menjalankan server MCP.

## Yang akan Anda pelajari

Kenali klaim JWT umum dan jelaskan apa yang diverifikasi oleh tanda tangan.

## Prasyarat

Gunakan CPython **3.13.17** dan **PyJWT[crypto]==2.15.1**.
Contoh MCP di sekitarnya menggunakan **mcp==2.3.0**; praktik lab prasyarat ini tidak
menyediakan endpoint MCP.

## Siapkan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

Di macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Program ini membuat kunci RSA sementara, menandatangani JWT RS256 berdurasi lima menit,
lalu memverifikasi tanda tangan, penerbit, audiens, dan masa berlaku sebelum mencetak klaim.
Kunci dan token tidak ditulis ke disk.

Output-nya berupa kamus Python yang berisi `iss` (penerbit), `aud` (yang ditujukan untuk
audiens), `sub` (subjek), `client_id`, `scope`, `iat` (waktu penerbitan), dan
`exp` (masa berlaku). Waktunya berubah setiap kali dijalankan.

## Yang Anda pelajari

JSON Web Token (JWT) memuat klaim: pernyataan seperti siapa yang menerbitkan token dan
untuk siapa token tersebut ditujukan. RS256 adalah algoritme tanda tangan yang menggunakan kunci privat
untuk menandatangani dan kunci publik untuk memverifikasi. JWKS adalah kumpulan kunci publik yang dipublikasikan dan
dapat digunakan verifikator untuk memeriksa tanda tangan.

Penandatanganan JWT menunjukkan integritas, bukan proses login OAuth atau server
otorisasi. Kunci yang dibuat oleh sampel ini hanya untuk pembelajaran; jangan gunakan praktik lab ini
untuk membuat token bagi server yang dilindungi.
Sebagai gantinya, [server MCP dasar](../../basic/python/README.md) memercayai JWKS dari penerbit
eksternal dan mensyaratkan token akses yang terikat pada resource.

Jalankan [pengujian Python bersama](../../../../tests/python/README.md) dari
root repositori untuk menguji praktik lab dan kasus kegagalan verifikator HTTP yang sebenarnya.
Login interaktif dan PKCE tidak diimplementasikan dalam praktik lab ini.

Referensi: [penggunaan PyJWT](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Pemecahan masalah

Jika Python tidak dapat mengimpor `jwt` atau `cryptography`, aktifkan lingkungan virtual
dan jalankan ulang `python -m pip install -r requirements.txt` dari direktori ini.

## Uji pemahaman Anda

Apakah menandatangani JWT menerapkan login OAuth? Tidak. Penandatanganan menunjukkan integritas;
login dan otorisasi memerlukan mekanisme tambahan.

## Ringkasan

Tanda tangan JWT melindungi klaim dari perubahan yang tidak terdeteksi; tanda tangan itu tidak
menerapkan login.

## Berikutnya

Lanjutkan dengan [server MCP dasar](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->