# Cache katalog di TypeScript

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Porting ini dari [pelajaran caching](../README.md) menyajikan katalog yang sama menggunakan
SDK TypeScript. Pengujiannya menghitung permintaan yang sampai ke server dalam setiap
skenario dari
[tabel jumlah pengambilan](../README.md#count-the-requests-that-reach-the-server),
jadi selesaikan pelajaran Python terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Node.js 26.14.0. Di direktori ini:

```powershell
npm ci
npm run build
```

Paket modular client, server, dan core dipatok ke 2.4.0, Zod ke
4.6.7, `@types/node` ke 26.0.0 dan TypeScript ke 6.0.3.

Penggantian `cross-spawn` mematok commit rilis upstream 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, mengikuti konvensi repositori
untuk dependensi pemanggilan proses Windows yang ditambal. npm memverifikasi
integritas arsip lockfile; tidak diperlukan cara pintas TLS.

## Jalankan

```powershell
npm run client
```

Client menjalankan server melalui stdio dan mencetak hasil setiap pembacaan.
Seperti dalam pelajaran Python, nomor respons yang berulang berarti client menyajikan
pembacaan tersebut dari cache-nya:

```json
{
  "protocol_version": "2026-07-28",
  "catalog": { "ttl_ms": 60000, "cache_scope": "public", "resources": 6 },
  "item_reads": ["Item 001 (response 1)", "Item 001 (response 1)"],
  "live_reads": ["Live status (response 2)", "Live status (response 3)"],
  "profile_reads": [
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 4)",
    "Profile for the signed-in user (response 5)",
    "Profile for the signed-in user (response 5)"
  ],
  "report_reads": [
    "Report for the signed-in user as csv (response 7)",
    "Report for the signed-in user as json (response 9)"
  ]
}
```

Keluaran sebenarnya memiliki indentasi di beberapa baris lagi. Setiap pembacaan laporan memerlukan dua
permintaan: satu putaran `input_required` lalu percobaan ulang yang membawa jawaban.
Keduanya tidak di-cache, jadi nomornya melompat.

`npm start` menyajikan katalog yang sama melalui stdio untuk klien MCP apa pun.

## Pahami file-file

| File | Fungsinya |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Server katalog, sebuah `RequestLog` penghitung untuk setiap permintaan yang sampai ke server, dan endpoint Streamable HTTP dalam proses di balik token bearer fixture. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` untuk konteks otorisasi, `createCatalogClient()`, dan `readWithInput()` untuk putaran MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) dan [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Demo stdio di atas. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Satu pengujian untuk setiap skenario jumlah pengambilan. |

Server menggunakan `Server` tingkat rendah karena katalog mengendalikan
halamannya sendiri. Server menetapkan petunjuk daftar untuk seluruh server dengan `cacheHints` dan mengembalikan
`ttlMs` dan `cacheScope` pada setiap pembacaan, seperti server Python.

`createCatalogClient()` mematok `2026-07-28`, meneruskan `cachePartition` dan sebuah
opsional yang digunakan bersama `responseCacheStore`, serta menonaktifkan pemenuhan otomatis MRTR.
Bagian berikutnya menjelaskan alasannya.

## Cara client TypeScript melakukan caching

Secara default, client TypeScript melakukan caching dengan penyimpanan dalam memori privat untuk setiap
client. Perbedaannya dari client Python terlihat dalam pengujian:

| Perilaku | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Daftar tanpa kursor | Hanya meng-cache halaman pertama. | Menelusuri setiap halaman dan meng-cache satu gabungan berdasarkan petunjuk halaman pertama. Daftar yang cache-nya kosong mengirim dua permintaan di sini. |
| Daftar dengan kursor, termasuk `""` | Selalu menghubungi server. Kesalahan `-32602` menghapus halaman pertama yang di-cache. | Selalu menghubungi server. Kesalahan `-32602` tidak menghapus apa pun, jadi lab dapat meneruskan `cacheMode: 'refresh'` untuk memulai lagi. |
| Partisi privat | `CacheConfig(partition=...)` | Opsi `cachePartition` . |
| Jam | `CacheConfig(clock=...)` | `Date.now`, dibaca saat Anda membuat client. Pengujian terlebih dahulu memalsukan `Date` . |
| Perubahan daftar atau pembaruan sumber daya pada `subscriptions/listen` stream | SDK menghapus entri secara otomatis. | SDK menghapus entri secara otomatis. |
| Hasil yang diperoleh melalui `input_required`, atau percobaan ulang yang sudah diberi nilai awal | Tidak pernah di-cache. | `readResource()` meng-cache hasil akhir dari pertukaran yang dipenuhi otomatis, dengan URI saja sebagai kunci, lalu menyajikan entri tersebut untuk percobaan ulang berikutnya yang sudah diberi nilai awal. |

Spesifikasi menyatakan bahwa hasil dari percobaan ulang yang membawa `inputResponses` atau
`requestState` **TIDAK BOLEH** di-cache. Spesifikasi juga menyatakan bahwa klien **TIDAK BOLEH** menyajikan
respons yang di-cache untuk permintaan dengan metode atau parameter yang berbeda dari
permintaan yang menghasilkannya. Baris terakhir melanggar kedua aturan tersebut. Pengujian canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` membuktikannya: percobaan ulang yang sudah diberi nilai awal `json` mendapat laporan yang di-cache. `csv` laporan.

Karena itu, client lab menetapkan `inputRequired: { autoFulfill: false }`. Lalu
`readResource()` menolak hasil `input_required` dengan
`UNSUPPORTED_RESULT_TYPE`, dan `readWithInput()` menjalankan setiap putaran melalui
`client.request()`, yang tidak pernah membaca atau menulis cache respons. Jika
pengujian canary mulai gagal setelah peningkatan SDK, periksa catatan rilis sebelum
Anda menghapus pengaman ini.

Spesifikasi menjelaskan setiap halaman sebagai respons yang dapat di-cache secara terpisah.
Gabungan tersebut adalah pilihan desain SDK; di sini tetap aman karena
server menerapkan satu `cacheScope` ke setiap halaman, sebagaimana diwajibkan spesifikasi
.

## Verifikasi

```powershell
npm test
```

Harapkan `pass 8` dan `fail 0`. Pengujian menjalankan server dalam proses melalui
Streamable HTTP dengan `fetch`kustom, sehingga tidak ada yang mendengarkan pada port. Token
fixture `Bearer local-alice` dan `Bearer local-bob` berfungsi sebagai
kredensial yang divalidasi; token tersebut bukan autentikasi sungguhan.

Sebagai latihan, buat `cachePartition()` mengembalikan nilai konstan lalu jalankan kembali pengujian. Pengujian pergantian pemanggil gagal karena Bob disajikan profil Alice yang
di-cache:
di-cache:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Pulihkan hash sebelum melanjutkan.

## Asal-usul sumber

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` dan
  `ClientResponseCache` dalam bundel yang diterbitkan `dist` .
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` dan `acceptedContent()`.
- [Spesifikasi caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  dan [spesifikasi paginasi](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->