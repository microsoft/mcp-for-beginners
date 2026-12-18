# Lab autentikasi perusahaan: solusi TypeScript

> Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Port ini menjalankan kontrak inti lab di dalam proses, dengan penerbit lokal,
audiens, dan ID klien yang sama seperti [solusi Python](../python/README.md). Port ini
tidak memerlukan MCP SDK, karena mencakup penerbitan dan pemeriksaan token, bukan
transport MCP. Setiap kali dijalankan, kunci penandatanganannya dibuat, jadi repositori ini tidak menyimpan
kunci.

## Prasyarat

- Node.js 26.14.0
- Tidak memerlukan sumber daya cloud, akun, atau akses jaringan

## Jalankan

Dari folder ini, jalankan:

```powershell
npm ci
npm run build
npm test
```

Hasil yang diharapkan adalah `tests 13`, `pass 13`, dan `fail 0`. Untuk mencetak ringkasan tiap skenario tanpa token, jalankan
Untuk mencetak ringkasan tanpa token, jalankan `npm start`.

## Yang dibuktikan oleh pengujian

Setiap pengujian diakhiri dengan audit, dalam `src/audit.ts`, yang memverifikasi setiap token
yang diterbitkan atau diterima, serta menghentikan proses jika ada alur yang memperluas akses. Alur yang harus
berhenti juga tidak menghasilkan respons token maupun hasil alat.

| Kriteria | Pengujian |
| --- | --- |
| Tiga audiens berbeda dalam pertukaran ID-JAG, dan server MCP menolak ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token kredensial klien tidak memiliki subjek pengguna dan tidak dapat memanggil alat yang didelegasikan pengguna | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token dengan audiens yang salah ditolak, sementara token kontrol dengan audiens yang benar diterima | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Beralih ke delegasi pengguna jika EMA tidak diiklankan | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Kegagalan yang bersih ketika EMA diwajibkan atau tidak ada alternatif | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Ketidakcocokan RFC 9207 `iss` menghentikan klien sebelum permintaan token apa pun | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Token refresh yang ditolak menyebabkan otorisasi ulang dengan cakupan yang sama | `handles a declined refresh token by re-authorizing with the same scopes` |
| Tidak ada `offline_access` permintaan saat AS tidak mencantumkannya | `doesn't ask for offline_access when the AS doesn't list it` |
| Refresh tidak pernah menambahkan cakupan | `never lets a refresh add scopes` |
| URL metadata dengan path dalam urutan SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Kredensial dikaitkan dengan penerbit | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegasi pengguna dengan PKCE, `resource`dan autentikasi step-up | `user delegation steps up to notes:write and acts for Alice` |

Jika Anda menghapus `iss` perbandingan dari `checkAuthorizationResponse` dalam
`src/client.ts`, kedua pengujian RFC 9207 akan gagal.

## Hal yang tidak diulang oleh port ini

Lab Python juga mencakup hal-hal berikut, yang tidak ada di port ini:

- Penyedia autentikasi MCP Python SDK terhadap fixture
- Pendaftaran CIMD dan DCR setelah server berpindah, serta DCR `application_type`
- Tabel pelanggaran klaim ID-JAG dan kebijakan grup IdP
- Pengujian yang mengirimkan header `Mcp-Method` yang tidak cocok atau `Mcp-Name` header. Server sumber daya memeriksanya, tetapi tidak ada pengujian di port ini yang mengirimkan ketidakcocokan.
  Server sumber daya memeriksanya, tetapi tidak ada pengujian di port ini yang mengirimkan ketidakcocokan.
- Pemeriksaan konsistensi transkrip dan README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->