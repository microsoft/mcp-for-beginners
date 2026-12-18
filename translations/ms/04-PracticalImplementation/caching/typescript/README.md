# Cache katalog dalam TypeScript

> Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Port ini bagi [pelajaran caching](../README.md) menyajikan katalog yang sama menggunakan
SDK TypeScript. Ujiannya mengira permintaan yang sampai ke pelayan dalam setiap
senario daripada
[jadual bilangan fetch](../README.md#count-the-requests-that-reach-the-server),
jadi selesaikan pelajaran Python dahulu.

## Prasyarat dan persediaan

Gunakan Node.js 26.14.0. Dalam direktori ini:

```powershell
npm ci
npm run build
```

Pakej modular client, server dan core ditetapkan pada 2.4.0, Zod pada
4.6.7, `@types/node` 26.0.0 dan TypeScript pada 6.0.3.

Tetapan `cross-spawn` menetapkan commit keluaran huluan 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, mengikut konvensyen repositori
untuk kebergantungan pemulaan proses Windows yang ditampal. npm mengesahkan
integriti arkib dalam lockfile; pintasan TLS tidak diperlukan.

## Jalankan

```powershell
npm run client
```

Client memulakan server melalui stdio dan mencetak hasil bagi setiap bacaan.
Seperti dalam pelajaran Python, nombor respons yang berulang bermakna client memberikan
bacaan itu daripada cache:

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

Output sebenar diinden merentasi lebih banyak baris. Setiap bacaan laporan memerlukan dua
permintaan: satu `input_required` pusingan, kemudian percubaan semula yang membawa jawapan.
Kedua-duanya tidak dicache, jadi nombornya melangkau.

`npm start` menyajikan katalog yang sama melalui stdio untuk mana-mana client MCP.

## Fahami fail-fail

| Fail | Fungsinya |
| --- | --- |
| [src/catalog.ts](../../../../../04-PracticalImplementation/caching/typescript/src/catalog.ts) | Server katalog, `RequestLog` bagi setiap permintaan yang sampai kepadanya, dan titik akhir Streamable HTTP dalam proses di sebalik token pembawa fixture. |
| [src/cache-client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/cache-client.ts) | `cachePartition()` untuk konteks pengesahan, `createCatalogClient()`, dan `readWithInput()` untuk pusingan MRTR. |
| [src/client.ts](../../../../../04-PracticalImplementation/caching/typescript/src/client.ts) dan [src/server.ts](../../../../../04-PracticalImplementation/caching/typescript/src/server.ts) | Demo stdio di atas. |
| [test/cache.test.ts](../../../../../04-PracticalImplementation/caching/typescript/test/cache.test.ts) | Satu ujian bagi setiap senario bilangan fetch. |

Server menggunakan `Server` aras rendah kerana katalog mengawal
halamannya sendiri. Ia menetapkan petunjuk senarai untuk seluruh server dengan `cacheHints` dan mengembalikan
`ttlMs` dan `cacheScope` pada setiap bacaan, seperti server Python.

`createCatalogClient()` menetapkan `2026-07-28`, menghantar `cachePartition` serta
pilihan yang dikongsi `responseCacheStore`, dan mematikan pemenuhan automatik MRTR.
Bahagian seterusnya menerangkan sebabnya.

## Cara client TypeScript membuat caching

Client TypeScript membuat caching secara lalai, dengan storan dalam memori persendirian bagi setiap
client. Ia berbeza daripada client Python dengan cara yang dapat dilihat melalui ujian:

| Tingkah laku | Python `mcp` 2.3.0 | Client TypeScript 2.4.0 |
| --- | --- | --- |
| Senarai tanpa kursor | Mencache halaman pertama sahaja. | Menelusuri setiap halaman dan mencache satu agregat di bawah petunjuk halaman pertama. Senarai tanpa cache menghantar dua permintaan di sini. |
| Senarai dengan kursor, termasuk `""` | Sentiasa mencapai server. Ralat `-32602` mengeluarkan halaman pertama yang dicache. | Sentiasa mencapai server. Ralat `-32602` tidak mengeluarkan apa-apa daripada cache, jadi makmal menghantar `cacheMode: 'refresh'` untuk bermula semula. |
| Pembahagian persendirian | `CacheConfig(partition=...)` | Pilihan `cachePartition` . |
| Jam | `CacheConfig(clock=...)` | `Date.now`, dibaca semasa anda membina client. Ujian memalsukan `Date` terlebih dahulu. |
| Perubahan senarai atau kemas kini sumber pada `subscriptions/listen` strim | SDK mengeluarkan entri secara automatik. | SDK mengeluarkan entri secara automatik. |
| Hasil yang dicapai melalui `input_required`, atau percubaan semula yang disemai | Tidak pernah dicache. | `readResource()` mencache hasil akhir pertukaran yang dipenuhi secara automatik, dikunci mengikut URI sahaja, dan menyajikan entri itu kepada percubaan semula yang disemai kemudian. |

Spesifikasi menyatakan hasil daripada percubaan semula yang membawa `inputResponses` atau
`requestState` **TIDAK BOLEH** dicache. Ia juga menyatakan bahawa client **TIDAK BOLEH** menyajikan
respons tercache bagi permintaan yang kaedah atau parameternya berbeza daripada
permintaan yang menghasilkannya. Baris terakhir melanggar kedua-dua peraturan. Ujian canary
`canary: SDK 2.4.0 readResource() caches a result reached through
input_required` membuktikannya: percubaan semula yang disemai `json` mendapat laporan `csv` yang dicache.

Oleh itu, client makmal menetapkan `inputRequired: { autoFulfill: false }`. Kemudian
`readResource()` menolak hasil `input_required` dengan
`UNSUPPORTED_RESULT_TYPE`, dan `readWithInput()` mengendalikan setiap pusingan melalui
`client.request()`, yang tidak pernah membaca atau menulis cache respons. Jika
canary mula gagal selepas naik taraf SDK, semak nota keluaran sebelum
anda mengalih keluar perlindungan ini.

Spesifikasi menerangkan setiap halaman sebagai respons yang boleh dicache secara berasingan.
Agregat itu ialah pilihan reka bentuk SDK; ia kekal selamat di sini kerana
server menggunakan satu `cacheScope` pada setiap halaman, seperti yang
dikehendaki oleh spesifikasi.

## Sahkan

```powershell
npm test
```

Jangkakan `pass 8` dan `fail 0`. Ujian menjalankan server dalam proses melalui
Streamable HTTP dengan `fetch`tersuai, jadi tiada apa-apa yang mendengar pada port. Token
fixture `Bearer local-alice` dan `Bearer local-bob` berfungsi sebagai
kredensial yang disahkan; ia bukan pengesahan sebenar.

Sebagai latihan, jadikan `cachePartition()` mengembalikan nilai malar dan jalankan semula
ujian. Ujian pertukaran pemanggil gagal kerana Bob diberikan profil Alice yang
dicache:

```text
+ 'Profile for alice (response 1)'
- 'Profile for bob (response 2)'
```

Pulihkan cincangan sebelum meneruskan.

## Asal usul sumber

- `@modelcontextprotocol/client@2.4.0`: `Client.listResources()`,
  `Client._readResource()`, `Client._onnotification()` dan
  `ClientResponseCache` dalam `dist` pakej terbitan.
- `@modelcontextprotocol/server@2.4.0`: `Server`, `createMcpHandler()`,
  `inputRequired()`, `inputResponse()` dan `acceptedContent()`.
- [Spesifikasi caching](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching)
  dan [spesifikasi penomboran](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->