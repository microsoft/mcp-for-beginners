# Dasar gerbang dalam TypeScript

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pemindahan [fixture Python](../python/README.md) menggunakan
SDK TypeScript 2.4.0 (`@modelcontextprotocol/client` dan
`@modelcontextprotocol/server`). Ia hanya mengandungi ujian, tanpa panduan langkah demi langkah
skrip. Baca [gambaran keseluruhan pelajaran](../../README.md) dahulu.

## Prasyarat dan persediaan

Gunakan Node.js 26.14.0. Dalam direktori ini:

```powershell
npm ci
```

`npm ci` memasang versi tepat yang dinyatakan dalam `package-lock.json`. Pakej SDK
ditetapkan kepada versi 2.4.0. Makmal ini juga menggunakan `jose` untuk menandatangani dan mengesahkan token makmal
dan `zod` untuk skema input alat.

## Sahkan

```powershell
npm test
npm run build
```

Jangkakan 27 ujian lulus: ringkasan menunjukkan `tests 27`, `pass 27`, dan
`fail 0`. `npm run build`
menyemak jenis sumber dan ujian dalam mod ketat serta menulis `dist/`.

Ujian dijalankan tanpa sambungan. Hanya gerbang mendengar pada port gelung balik, yang dipilih oleh
sistem pengendalian. Gerbang memanggil pelayan MCP dan stub penyedia
dalam proses, jadi port ini tidak mempunyai pendengar pelayan atau penyedia yang berasingan.

| Kumpulan ujian | Kriteria |
| --- | --- |
| "pengepala penghalaan mesti sepadan dengan isi" | `Mcp-Method`, `Mcp-Name`, dan versi protokol sepadan dengan isi; `tools/list` tanpa `Mcp-Name` lulus. |
| "Mcp-Param-Region mencerminkan argumen rantau beranotasi" | Klien SDK mencerminkan `Region`; anotasi tidak sah dan ketidakpadanan pengepala/isi ditolak. |
| "kebenaran datang daripada token, bukan pengepala" | Kegagalan penerbit, khalayak dan tamat tempoh (401) berasingan daripada kegagalan skop (403); identiti hanya berasal daripada token. |
| "kebenaran langkah tambahan" | Cabaran, persetujuan, gabungan skop, satu percubaan semula, penolakan, percubaan semula terhad dan RFC 9207 `iss`. |
| "konteks jejak W3C merentasi lompatan MCP" | ID jejak yang sama, ID span baharu, dikekalkan `tracestate`, dan bagasi sensitif digugurkan. |
| "respons yang digugurkan dicuba semula tanpa kesan sampingan kedua" | ID permintaan baharu dengan kunci operasi yang sama menghasilkan satu tempahan. |

Jadual [Sahkan tingkah laku](../../README.md#verify-the-behavior) memetakan setiap nama ujian kepada kriterianya.
Jadual

## Fail

| Fail | Kandungan |
| --- | --- |
| `src/gateway.ts` | Gerbang dasar, `startStack()`, dan kerosakan respons yang digugurkan. |
| `src/mcpParams.ts` | `x-mcp-header` pengimbasan, `Mcp-Param-*` pengekodan dan pengepala/pengesahan isi. |
| `src/server.ts` | `McpServer` dengan `get_forecast` dan `book_slot`, yang idempoten `BookingStore`, dan `ProviderStub`. |
| `src/client.ts` | `HostClient`: pencerminan pengepala, peningkatan kebenaran terhad, konteks jejak dan percubaan semula yang selamat. |
| `src/tokens.ts` | Penerbit makmal: token HS256, hierarki skop, persetujuan dan pertukaran kod dengan `iss`. |
| `src/tracing.ts` | W3C `traceparent` penghuraian, penapisan bagasi dan log span dalam memori. |
| `test/gateway.test.ts` | 27 `node:test` ujian dijalankan melalui `tsx`. |

## Perbezaan daripada fixture Python

- SDK TypeScript 2.4.0 mencatatkan amaran untuk `x-mcp-header`
  anotasi tidak sah dan masih mendaftarkan alat tersebut. Python mencetuskan `InvalidSignature`.
  Jadi `src/mcpParams.ts` mengimbas anotasi sendiri, dan gerbang menggunakan hasil
  imbasan itu.
- SDK menyimpan semakan pengepala penghalaannya secara dalaman, jadi `src/gateway.ts` menyemak
  `Mcp-Method`, `Mcp-Name`, serta versi protokol itu sendiri.
- Hanya ujian Python meliputi `resources/read` semakan URI, `Origin`
  serta penolakan GET dan demonstrasi tempahan berganda dengan kunci baharu. Gerbang
  TypeScript juga menolak `Origin` pengepala dan permintaan bukan POST, tetapi
  tiada ujian TypeScript yang menguji laluan tersebut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->