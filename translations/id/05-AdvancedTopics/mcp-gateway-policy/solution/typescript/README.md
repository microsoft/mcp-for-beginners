# Kebijakan gateway dalam TypeScript

> Pelajaran ini mengacu pada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Portasi ini dari [fixture Python](../python/README.md) menggunakan
TypeScript SDK 2.4.0 (`@modelcontextprotocol/client` dan
`@modelcontextprotocol/server`). Isinya hanya tes, tanpa panduan langkah demi langkah
skrip. Baca [ikhtisar pelajaran](../../README.md) terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Node.js 26.14.0. Di direktori ini:

```powershell
npm ci
```

`npm ci` memasang versi persis yang tercantum dalam `package-lock.json`. Paket SDK
dikunci pada versi 2.4.0. Lab ini juga menggunakan `jose` untuk menandatangani dan memverifikasi token lab
serta `zod` untuk skema input alat.

## Verifikasi

```powershell
npm test
npm run build
```

Harapkan 27 tes lulus: ringkasan menampilkan `tests 27`, `pass 27`, dan
`fail 0`. `npm run build`
memeriksa tipe kode sumber dan tes dalam mode ketat serta menulis `dist/`.

Tes berjalan secara luring. Hanya gateway yang mendengarkan pada port loopback, yang dipilih oleh
sistem operasi. Gateway memanggil server MCP dan stub penyedia
di dalam proses, jadi port ini tidak memiliki server atau penyedia terpisah yang mendengarkan.

| Kelompok tes | Kriteria |
| --- | --- |
| "header perutean harus cocok dengan isi badan" | `Mcp-Method`, `Mcp-Name`, dan versi protokol harus cocok dengan isi badan; `tools/list` tanpa `Mcp-Name` berhasil. |
| "Mcp-Param-Region mencerminkan argumen region beranotasi" | Klien SDK mencerminkan `Region`; anotasi tidak valid dan ketidakcocokan header/dengan isi badan ditolak. |
| "otorisasi berasal dari token, bukan dari header" | Kegagalan penerbit, audiens, dan masa berlaku (401) terpisah dari kegagalan cakupan (403); identitas hanya berasal dari token. |
| "otorisasi tingkat lanjut" | Tantangan, persetujuan, gabungan cakupan, satu percobaan ulang, penolakan, percobaan ulang terbatas, dan RFC 9207 `iss`. |
| "konteks trace W3C melintasi hop MCP" | ID trace sama, ID span baru, `tracestate`, dan baggage sensitif yang dibuang. |
| "respons yang dibuang dicoba ulang tanpa efek samping kedua" | ID permintaan baru dengan kunci operasi yang sama menghasilkan satu pemesanan. |

Tabel [Verifikasi perilaku](../../README.md#verify-the-behavior) dalam pelajaran ini
memetakan setiap nama tes ke kriterianya.

## Berkas

| Berkas | Isinya |
| --- | --- |
| `src/gateway.ts` | Gateway kebijakan, `startStack()`, dan simulasi kegagalan respons yang dibuang. |
| `src/mcpParams.ts` | `x-mcp-header` pemindaian, `Mcp-Param-*` pengodean, dan validasi/isi badan. |
| `src/server.ts` | `McpServer` dengan `get_forecast` dan `book_slot`, yang idempoten `BookingStore`, dan `ProviderStub`. |
| `src/client.ts` | `HostClient`: pencerminan header, otorisasi tingkat lanjut terbatas, konteks trace, dan percobaan ulang yang aman. |
| `src/tokens.ts` | Penerbit lab: token HS256, hierarki cakupan, persetujuan, dan pertukaran kode dengan `iss`. |
| `src/tracing.ts` | W3C `traceparent` penguraian, penyaringan baggage, dan log span dalam memori. |
| `test/gateway.test.ts` | 27 `node:test` tes dijalankan melalui `tsx`. |

## Perbedaan dari fixture Python

- TypeScript SDK 2.4.0 mencatat peringatan untuk `x-mcp-header`
  anotasi tidak valid dan tetap mendaftarkan alat. Python menimbulkan `InvalidSignature`.
  Jadi `src/mcpParams.ts` memindai anotasi sendiri, dan gateway menggunakan hasil
  pemindaian itu.
- SDK menangani pemeriksaan header peruteannya secara internal, jadi `src/gateway.ts` memeriksa
  `Mcp-Method`, `Mcp-Name`, serta versi protokol itu sendiri.
- Hanya pengujian Python yang mencakup pemeriksaan `resources/read` , penolakan `Origin`
  dan GET, serta demonstrasi pemesanan ganda dengan kunci baru. Gateway
  TypeScript juga menolak `Origin` header dan permintaan non-POST, tetapi
  tidak ada tes TypeScript yang menguji jalur tersebut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->