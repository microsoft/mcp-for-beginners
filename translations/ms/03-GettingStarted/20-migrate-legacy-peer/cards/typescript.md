# Kad migrasi TypeScript

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kad ini untuk memindahkan pelayan dan klien MCP TypeScript daripada
`@modelcontextprotocol/sdk` pakej (2025-11-25 dan lebih awal) kepada
pakej modular (2026-07-28). Setiap nama API di sini disemak terhadap
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
kod sumber SDK.

> [!IMPORTANT]
> Langkah 5 dijalankan dengan Node.js 26.14.0 dan Python 3.13.14 (2026-12-04). Bahagian
> petikan lain tidak dijalankan secara berasingan. Nama API dan tingkah laku yang dipetik
> datang daripada sumber bertag dan dokumentasi yang dipautkan dalam setiap bahagian.

Dua panduan rasmi ialah:

- [Menaik taraf daripada v1.x kepada v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  peralihan pakej.
- [Menyokong semakan 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  peralihan protokol. Nombor baris di bawah merujuk kepada fail ini melainkan dinyatakan sebaliknya.

## Langkah 1: Tinggalkan monolit v1

v1 menghantar segala-galanya dalam `@modelcontextprotocol/sdk`. v2 memecahkannya:

| Pakej | Versi | Perkara yang anda import daripadanya |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio berada pada `./stdio` sublaluan: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio berada pada `./stdio` sublaluan: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | Zod `*Schema` pemalar. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Penyesuai Node mempunyai urutan versinya sendiri. |

Jalankan codemod pada akar pakej, bukan pada `./src`, kerana ia juga menulis semula
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod mengendalikan kebanyakan penamaan semula. Perubahan yang akan anda perhatikan:

- **Import Stdio beralih ke sublaluan**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` menjadi
  `@modelcontextprotocol/client/stdio`.
- **Variadik `server.tool()` telah dibuang**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Gunakan `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` kini menjadi `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Kegagalan setempat ialah `SdkError`, manakala kegagalan HTTP ialah
  `SdkHttpError` dengan jenis yang ditentukan `.status`.

## Langkah 2: Peningkatan itu sahaja masih menggunakan 2025-11-25

Peralihan pakej tidak mengubah protokol rangkaian. Panduan peningkatan menyatakannya dalam langkah 7
(`SKILL.md` L38-44): pelayan yang masih memanggil
`server.connect(new StdioServerTransport())` hanya menyediakan klien era 2025, dan
"klien yang dipinkan pada 2026-07-28 tidak dapat menyambung kepadanya". Pada bahagian klien pula,
"Secara lalai `Client.connect()` melakukan jabat tangan 2025 yang sama `initialize` seperti v1.x,
bait demi bait" (L43-44).

Jadi klien lalai yang dibina sendiri masih merupakan klien legasi:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Langkah 3: Pilih untuk menggunakannya pada klien

Tambahkan `versionNegotiation` pada pilihan klien (L47-58;
`packages/client/src/client/client.ts` L234):

```typescript
const client = new Client(
    { name: 'migration-lab', version: '1.0.0' },
    { versionNegotiation: { mode: 'auto', probe: { timeoutMs: 5000 } } }
);
await client.connect(transport);
client.getProtocolEra(); // 'modern' | 'legacy'
client.getNegotiatedProtocolVersion(); // '2026-07-28' against a modern server
```

`VersionNegotiationMode` ialah `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
dan `getNegotiatedProtocolVersion()` berada pada `client.ts` L1397 dan L1386.

| `mode` | Perkara yang berlaku apabila berhadapan rakan setara yang hanya menyokong 2025 |
| --- | --- |
| tiada atau `'legacy'` (lalai) | Tiada prob. `initialize`, seperti dalam v1. |
| `'auto'` | Melakukan prob `server/discover`, kemudian berundur kepada `initialize`. `getProtocolEra()` memulangkan `'legacy'`. |
| `{ pin: '2026-07-28' }` | Tiada pilihan undur. `connect()` menolak dengan `SdkError(EraNegotiationFailed)` (L57-58; "tiada pilihan undur dalam mod pin" pada `versionNegotiation.ts` L528-530). |

Baris pin ialah peraturan "penurunan taraf senyap gagal" bagi makmal ini, yang terbina dalam SDK.

### Perkara yang `'auto'` anggap sebagai bukti era

Dasar prob panduan (L68-89) sepadan dengan peraturan keserasian ke belakang spesifikasi untuk
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
dan
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, dan lebih ketat daripada Python SDK 2.3.0 dari segi pengesahan:

- **Pengesahan tidak menentukan era.** "HTTP `401` atau `403` yang menolak prob
  tidak sekali-kali menjadi bukti era". `connect()` menolak dengan `SdkHttpError` yang kodnya ialah
  `ClientHttpAuthentication` atau `ClientHttpForbidden`, dan tidak berundur
  (L75-82). Dalam kod sumber, prob itu mengelaskan keadaan ini sebagai `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Ralat 5xx juga bukan bukti era.** Ia menolak dengan
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Tamat masa bergantung pada pengangkutan.** Pada stdio, tiada jawapan dalam tempoh `timeoutMs`
  bermakna legasi, jadi klien berundur. Pada HTTP, ia menolak dengan
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` berada pada
  `versionNegotiation.ts` L53.
- **Prob stdio berjalan dalam proses saudara.** Pada `StdioClientTransport`,
  SDK melakukan prob daripada proses kedua yang berjangka hayat pendek. Proses sesi anda sendiri
  tidak pernah melihat `server/discover` (L91-98). Sebab yang diberikan dalam panduan: pelayan rmcp keluar
  apabila sebarang permintaan tiba sebelum `initialize`. Oleh itu, rakaman wayar TypeScript
  bagi proses berundur tidak akan menunjukkan prob seperti jejak Python makmal ini
  lakukan. Rekodkan proses saudara itu atau semak `getProtocolEra()`.

Panduan itu turut menyatakan pihak yang tidak patut menggunakan lalai `'auto'`: CLI yang dilancarkan bagi setiap panggilan
dan alat penyahpepijatan, kerana prob mengubah transkrip yang direkodkan (L118-123).

## Langkah 4: Sediakan kedua-dua era pada pelayan

Pelayan yang dibina berdasarkan `McpServer` tidak berubah. Titik masuknya yang berubah.

**Stdio.** Gantikan `await server.connect(new StdioServerTransport())` dengan
`serveStdio(() => buildServer())` daripada `@modelcontextprotocol/server/stdio`
(L197-213). Berikan `{ legacy: 'reject' }` untuk menolak pembukaan era 2025. Pilihan
diisytiharkan sebagai `legacy?: 'serve' | 'reject'` pada
`packages/server/src/server/serveStdio.ts` L98, dan `serveStdio` berada pada L375.

```typescript
// Before: v1 stdio entry point
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
await server.connect(new StdioServerTransport());

// After: one factory, both eras (or legacy: 'reject' for 2026-07-28 only)
import { McpServer } from '@modelcontextprotocol/server';
import { serveStdio } from '@modelcontextprotocol/server/stdio';
await serveStdio(() => buildServer());
```

**HTTP.** Gunakan `createMcpHandler(factory)` daripada `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Tetapan lalainya `legacy: 'stateless'`
menyediakan permintaan era 2025 tanpa sesi, dan `'reject'` menolaknya
(`createMcpHandler.ts` L168). Pada Node, balutnya sekali dengan `toNodeHandler(handler)`
daripada `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Jika anda mempunyai pelayan HTTP v1 yang menggunakan sesi, halakan trafik 2025 kepadanya dengan
`isLegacyRequest(request)` di hadapan pengendali `{ legacy: 'reject' }` L157-174
(Contoh era berganda SDK itu sendiri).

contoh era berganda
[menunjukkan kedua-duanya:](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
L47 `serveStdio(buildServer)` (`server.ts` dan) L50
`createMcpHandler(buildServer)` (`server.ts` , dengan klien yang menyambung)sekali dengan
dan sekali dengan `mode: 'legacy'` L24-43 `mode: 'auto'` (`client.ts` Langkah 5: Jalankan transkrip bersama).

## Penyelesaian TypeScript bagi pelajaran teras tanpa keadaan

sudah menggunakan [dan](../../17-stateless-core/solution/typescript/README.md)
dengan pakej yang dipinkan pada 2.4.0 `serveStdio(..., { legacy: 'reject' })` serta penyesuai Node pada 2.1.2. Gunakan Node.js 26.14.0 dan Python 3.13.17. Dari
`createMcpHandler(..., { legacy: 'reject' })` Jangkakan
dan
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

menjalankan transkrip ini selepas `Ran 1 test` pelajaran itu sendiri `OK`. `npm test` , dan CI sampel menjalankan
. Ujian `test_protocol.py`memainkan semula `npm test`transkrip wayar bersama
, yang sama
[yang dimainkan semula oleh setiap bahasa lain.](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json)Isu yang diketahui: stdio SDK 2.4.0 menyemak versi hanya ketika membuka sambungan
Spesifikasi menyatakan bahawa jika pelayan tidak melaksanakan versi yang diminta, pelayan itu

### MESTI

membalas dengan
**, dan bahawa "pelayan** menerima atau menolak setiap permintaan secara berasingan" `UnsupportedProtocolVersionError`Rundingan versi protokol
Dalam SDK 2.4.0,
([hanya mengelaskan mesej pembukaan. Selepas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

permintaan moden pertama yang bukan `serveStdio` , sambungan dipinkan
dan permintaan seterusnya terus dihantar ke pelayan tanpa semakan versi. Langkah `server/discover`transkrip
mengesan perkara ini: selepas
pada `unsupported-version` , sebuah `tools/list` yang mendakwa
`2026-07-28`memulangkan hasil dan bukannya `tools/list` . Pengendali HTTP tidak terjejas kerana ia menyemak setiap permintaan. `1900-01-01` Pelayan pelajaran ini mengatasinya dengan pengangkutan kecil
, yang diberikan melalui pilihan `-32022`milik

. Pengangkutan itu `VersionCheckedStdio`
menjawab sebarang permintaan yang mendakwa versi tidak disokong dengan `serveStdio`serta nilai `transport` dan
, dan meneruskan semua perkara lain. Buang `-32022` apabila keluaran SDK menyemak setiap permintaan stdio.
`supported` BELUM DISAHKAN `requested` sama ada keluaran SDK yang lebih baharu membetulkan perkara ini. Tiada isu huluan difailkan daripada
kursus ini. **Langkah 6: Jalankan latihan rakan setara lama:** Penyelesaian TypeScript bagi rakan setara lama
menjalankan
2.4.0 terhadap rakan Python beku yang sama seperti

## penyelesaian Python, dan merekodkan setiap mesej pada wayar. Gunakan Node.js

26.14.0 dan Python 3.10 atau lebih baharu. Dari [Jangkakan](../solution/typescript/README.md) dan
`@modelcontextprotocol/client` . Ujian mengesahkan jadual mod dalam Langkah 3:
kekal moden apabila berhadapan rakan setara 2026-07-28, berundur kepada
bagi setiap jawapan prob legasi, dan
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

menolak dengan `tests 30` sebelum `pass 30`. Ujian turut memerhatikan butiran ini,
`'auto'` yang tidak diperincikan dalam butiran berbulet di Langkah 3: `initialize`
Prob saudara menyembunyikan era daripada jejak anda sendiri `{ pin: '2026-07-28' }` Dengan
`EraNegotiationFailed` , jejak sesi tidak mempunyai `initialize`, jadi ia
tidak dapat membuktikan

- **kedua-duanya. Subkelas kosong bagi.** melakukan prob dalam proses sesi sendiri, tempat anda boleh
  `StdioClientTransport`merekodkannya. `server/discover`Ralat 403 boleh terlepas sebagai
  Ralat 403 biasa menghasilkan `2026-07-28` , tetapi ralat 403 dengan
  `StdioClientTransport` dan tanpa pembekal OAuth menghasilkan
  , yang bukan
- **. Kedua-duanya tidak menghantar `InsufficientScopeError`.** apa-apa. Mesej yang selebihnya menunjukkan butiran pelaksanaan teknikal yang sama.
  `SdkHttpError(ClientHttpForbidden)`Butiran pelaksanaan
  `error="insufficient_scope"` Tambahan
  `InsufficientScopeError`di sini `SdkError`.
  `initialize`.
- **Pada stdio, ralat keizinan pada probe memang memilih era.** Jika
  probe menerima `-32010`, `'auto'` menganggapnya sebagai legacy lalu menghantar `initialize`.
  Gunakan mod pin, atau tolak sendiri fallback seperti yang dilakukan oleh penyelesaian
  `refusePermissionFallback()` begitu. Perlindungan itu ialah amalan makmal ini, bukan
  peraturan spesifikasi.
- **Pengesahan output memerlukan `listTools()` terlebih dahulu.** `callTool()` menolak
  kandungan berstruktur yang melanggar alat `outputSchema`, dalam kedua-dua era, tetapi
  hanya apabila sebelumnya `listTools()` telah menyimpan skema.

Kembali ke [gambaran keseluruhan pelajaran](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->