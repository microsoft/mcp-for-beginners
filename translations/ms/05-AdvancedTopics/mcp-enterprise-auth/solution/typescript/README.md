# Makmal pengesahan perusahaan: penyelesaian TypeScript

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Port ini menjalankan kontrak teras makmal dalam proses yang sama, dengan penerbit setempat yang sama,
audien dan ID klien yang sama seperti [penyelesaian Python](../python/README.md). Ia
tidak memerlukan SDK MCP, kerana ia merangkumi pengeluaran dan pemeriksaan token, bukannya pengangkutan MCP. Setiap pelaksanaan menjana kunci tandatangannya sendiri, jadi repositori ini tidak menyimpan sebarang
kunci.
kunci.

## Prasyarat

- Node.js 26.14.0
- Tiada sumber awan, akaun atau akses rangkaian

## Jalankannya

Dari folder ini, jalankan:

```powershell
npm ci
npm run build
npm test
```

Jangkakan `tests 13`, `pass 13`, serta `fail 0`. Untuk mencetak ringkasan tanpa token bagi setiap senario, jalankan
Untuk mencetak ringkasan tanpa token bagi setiap senario, jalankan `npm start`.

## Perkara yang dibuktikan oleh ujian

Setiap ujian berakhir dengan audit, dalam `src/audit.ts`, yang mengesahkan setiap token
yang dikeluarkan atau diterima dan mencetuskan ralat jika mana-mana aliran meluaskan akses. Aliran yang mesti
dihentikan juga tidak menghasilkan respons token atau keputusan alat.

| Kriteria | Ujian |
| --- | --- |
| Tiga audien berbeza dalam pertukaran ID-JAG, dan pelayan MCP menolak ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token kelayakan klien tidak mempunyai subjek pengguna dan tidak boleh memanggil alat yang diwakilkan kepada pengguna | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token dengan audien yang salah ditolak, bersama kawalan yang mempunyai audien yang betul | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Kembali kepada perwakilan pengguna apabila EMA tidak diiklankan | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Kegagalan yang jelas apabila EMA diperlukan atau tiada pilihan sandaran | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Ketidakpadanan RFC 9207 `iss` menghentikan klien sebelum sebarang permintaan token dibuat | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Token muat semula yang ditolak membawa kepada kebenaran semula dengan skop yang sama | `handles a declined refresh token by re-authorizing with the same scopes` |
| Tiada `offline_access` permintaan apabila AS tidak menyenaraikannya | `doesn't ask for offline_access when the AS doesn't list it` |
| Muat semula tidak pernah menambah skop | `never lets a refresh add scopes` |
| URL metadata berlaluan mengikut turutan SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Kredensial diindekskan mengikut penerbit | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Perwakilan pengguna dengan PKCE, `resource`, dan peningkatan tahap | `user delegation steps up to notes:write and acts for Alice` |

Jika anda membuang `iss` perbandingan daripada `checkAuthorizationResponse` dalam
`src/client.ts`, kedua-dua ujian RFC 9207 akan gagal.

## Perkara yang tidak diulangi oleh port ini

Makmal Python turut merangkumi perkara berikut, tetapi port ini tidak:

- Penyedia pengesahan MCP Python SDK terhadap lekapan ujian
- Pendaftaran CIMD dan DCR selepas pelayan berpindah, serta DCR `application_type`
- Jadual pelanggaran tuntutan ID-JAG dan dasar kumpulan IdP
- Ujian yang menghantar pengepala `Mcp-Method` atau `Mcp-Name` yang tidak sepadan. Pelayan sumber
  memeriksanya, tetapi tiada ujian dalam port ini yang menghantar ketidakpadanan.
- Pemeriksaan konsistensi transkrip dan README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->