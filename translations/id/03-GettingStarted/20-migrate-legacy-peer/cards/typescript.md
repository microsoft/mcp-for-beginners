# Kartu migrasi TypeScript

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan kartu ini untuk memindahkan server dan klien MCP TypeScript dari
`@modelcontextprotocol/sdk` paket (2025-11-25 dan yang lebih lama) ke
paket modular (2026-07-28). Setiap nama API di sini telah diperiksa terhadap
[tag v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0)
dari kode sumber SDK.

> [!IMPORTANT]
> Langkah 5 dijalankan dengan Node.js 26.14.0 dan Python 3.13.14 (2026-12-04).
> Cuplikan lainnya tidak dijalankan secara terpisah. Nama API dan perilaku yang dikutip
> berasal dari kode sumber bertag dan dokumentasi yang ditautkan di setiap bagian.

Dua panduan resmi adalah:

- [Memutakhirkan dari v1.x ke v2](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/upgrade-to-v2.md):
  perpindahan paket.
- [Mendukung revisi 2026-07-28](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md):
  perpindahan protokol. Nomor baris di bawah merujuk ke berkas ini kecuali dinyatakan lain.

## Langkah 1: Tinggalkan monolit v1

v1 menyertakan semuanya dalam `@modelcontextprotocol/sdk`. v2 memisahkannya:

| Paket | Versi | Yang Anda impor darinya |
| --- | --- | --- |
| `@modelcontextprotocol/client` | 2.4.0 | `Client`, `StreamableHTTPClientTransport`. Stdio berada di `./stdio` subjalur: `StdioClientTransport`. |
| `@modelcontextprotocol/server` | 2.4.0 | `McpServer`, `createMcpHandler`. Stdio berada di `./stdio` subjalur: `serveStdio`, `StdioServerTransport`. |
| `@modelcontextprotocol/core` | 2.4.0 | konstanta `*Schema` Zod. |
| `@modelcontextprotocol/node` | 2.1.2 | `toNodeHandler`. Adaptor Node memiliki urutan versinya sendiri. |

Jalankan codemod di root paket, bukan di `./src`, karena codemod juga menulis ulang
`package.json` (`skills/mcp-typescript-sdk-upgrade-to-v2/SKILL.md` L21-26):

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
grep -rn '@mcp-codemod-error' .
```

Codemod menangani sebagian besar perubahan nama. Perubahan yang akan Anda perhatikan:

- **Impor Stdio berpindah ke subjalur**
  ([imports-transports.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/imports-transports.md)
  L14-30). `@modelcontextprotocol/sdk/client/stdio.js` menjadi
  `@modelcontextprotocol/client/stdio`.
- **Argumen variadik `server.tool()` dihapus**
  ([server-registration.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/server-registration.md)
  L3-17). Gunakan `server.registerTool(name, { description, inputSchema, outputSchema }, handler)`.
- **`McpError` sekarang menjadi `ProtocolError`**
  ([errors.md](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/skills/mcp-typescript-sdk-upgrade-to-v2/references/errors.md)
  L5-9, L33-35). Kegagalan lokal adalah `SdkError`, sedangkan kegagalan HTTP adalah
  `SdkHttpError` dengan tipe `.status`.

## Langkah 2: Pemutakhiran saja masih menggunakan 2025-11-25

Perpindahan paket tidak mengubah protokol. Panduan pemutakhiran menyatakannya di langkah 7
(`SKILL.md` L38-44): server yang masih memanggil
`server.connect(new StdioServerTransport())` hanya melayani klien era 2025, dan
"klien yang dipatok ke 2026-07-28 tidak dapat terhubung dengannya". Di sisi klien,
"Secara default, `Client.connect()` melakukan jabat tangan 2025 yang sama `initialize` persis
seperti v1.x" (L43-44).

Jadi, klien default yang dibuat sendiri masih merupakan klien lama:

```typescript
// Still 2025-11-25 after the upgrade: no versionNegotiation option
import { Client } from '@modelcontextprotocol/client';
import { StdioClientTransport } from '@modelcontextprotocol/client/stdio';

const client = new Client({ name: 'migration-lab', version: '1.0.0' });
await client.connect(new StdioClientTransport({ command: 'node', args: ['build/server.js'] }));
```

## Langkah 3: Aktifkan secara eksplisit di klien

Tambahkan `versionNegotiation` ke opsi klien (L47-58;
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

`VersionNegotiationMode` adalah `'legacy' | 'auto' | { pin: string }`
(`packages/client/src/client/versionNegotiation.ts` L90). `getProtocolEra()`
dan `getNegotiatedProtocolVersion()` berada di `client.ts` L1397 dan L1386.

| `mode` | Apa yang terjadi saat berhadapan dengan peer yang hanya mendukung 2025 |
| --- | --- |
| tidak ada atau `'legacy'` (default) | Tidak ada probe. `initialize`, seperti pada v1. |
| `'auto'` | Melakukan probe `server/discover`, lalu kembali ke `initialize`. `getProtocolEra()` mengembalikan `'legacy'`. |
| `{ pin: '2026-07-28' }` | Tidak ada fallback. `connect()` menolak dengan `SdkError(EraNegotiationFailed)` (L57-58; "tidak ada fallback dalam mode pin" di `versionNegotiation.ts` L528-530). |

Baris pin adalah aturan lab ini yang menyatakan "penurunan versi diam-diam gagal", dan sudah diterapkan di SDK.

### Yang `'auto'` dianggap sebagai bukti era

Kebijakan probe dalam panduan (L68-89) sesuai dengan aturan kompatibilitas mundur spesifikasi untuk
[stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio#backward-compatibility)
dan
[Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#backward-compatibility)
, dan lebih ketat daripada Python SDK 2.3.0 dalam hal autentikasi:

- **Autentikasi tidak pernah menentukan era.** "Permintaan HTTP `401` atau `403` penolakan probe
  tidak pernah menjadi bukti era". `connect()` menolak dengan `SdkHttpError` yang kodenya adalah
  `ClientHttpAuthentication` atau `ClientHttpForbidden`, dan tidak beralih ke fallback
  (L75-82). Dalam kode sumber, probe mengklasifikasikannya sebagai `'auth-required'`
  (`versionNegotiation.ts` L410).
- **Respons 5xx juga bukan bukti era.** Menolaknya dengan
  `SdkHttpError(EraNegotiationFailed)` (L82-83).
- **Waktu habis bergantung pada transport.** Di stdio, tidak ada jawaban dalam waktu `timeoutMs`
  berarti versi lama, sehingga klien beralih ke fallback. Di HTTP, klien menolak dengan
  `SdkError(RequestTimeout)` (L83-87). `timeoutMs` berada di
  `versionNegotiation.ts` L53.
- **Probe stdio berjalan di proses saudara.** Di `StdioClientTransport`,
  SDK melakukan probe dari proses kedua yang berumur singkat. Proses milik sesi Anda sendiri
  tidak pernah melihatnya `server/discover` (L91-98). Alasan dalam panduan: server rmcp berhenti
  pada setiap permintaan yang datang sebelum `initialize`. Jadi, rekaman
  wire TypeScript tentang fallback tidak akan menampilkan probe seperti yang dilakukan jejak Python lab ini.
  Rekam proses saudaranya, atau periksa `getProtocolEra()`.

Panduan juga menyebutkan siapa yang sebaiknya tidak menggunakan default `'auto'`: CLI yang diluncurkan untuk setiap pemanggilan
dan alat debugging, karena probe mengubah transkrip yang direkam (L118-123).

## Langkah 4: Sajikan kedua era di server

Server yang dibangun dengan `McpServer` tidak berubah. Titik masuknya yang berubah.

**Stdio.** Ganti `await server.connect(new StdioServerTransport())` dengan
`serveStdio(() => buildServer())` dari `@modelcontextprotocol/server/stdio`
(L197-213). Berikan `{ legacy: 'reject' }` untuk menolak pembukaan era 2025. Opsi
dideklarasikan sebagai `legacy?: 'serve' | 'reject'` di
`packages/server/src/server/serveStdio.ts` L98, dan `serveStdio` berada di L375.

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

**HTTP.** Gunakan `createMcpHandler(factory)` dari `@modelcontextprotocol/server`
(L138-155; `createMcpHandler.ts` L682). Secara default, `legacy: 'stateless'`
melayani permintaan era 2025 tanpa sesi, dan `'reject'` menolaknya
(`createMcpHandler.ts` L168). Di Node, bungkus sekali dengan `toNodeHandler(handler)`
dari `@modelcontextprotocol/node` (L176; `packages/middleware/node/src/toNodeHandler.ts`
L129). Jika Anda memiliki server HTTP v1 yang memakai sesi, arahkan lalu lintas 2025 kepadanya dengan
`isLegacyRequest(request)` di depan handler `{ legacy: 'reject' }` yang menangani permintaan
(L157-174).

Contoh
[era ganda](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/dual-era)
milik SDK sendiri `serveStdio(buildServer)` (`server.ts` menampilkan keduanya:) L47
`createMcpHandler(buildServer)` (`server.ts` dan)L50
, dengan klien yang terhubung `mode: 'legacy'` sekali dengan `mode: 'auto'` (`client.ts` dan sekali dengan).

## L24-43

Langkah 5: Jalankan transkrip bersama [Solusi TypeScript untuk pelajaran inti tanpa status](../../17-stateless-core/solution/typescript/README.md)
sudah menggunakan `serveStdio(..., { legacy: 'reject' })` dan
`createMcpHandler(..., { legacy: 'reject' })` dengan paket yang dipatok ke 2.4.0
serta adaptor Node pada 2.1.2. Gunakan Node.js 26.14.0 dan Python 3.13.17. Dari
`03-GettingStarted\17-stateless-core\solution\typescript`:

```powershell
npm ci
npm run build
python -W error ..\..\test_transcript.py -- node build\server.js
```

Harapkan `Ran 1 test` dan `OK`. `npm test` menjalankan transkrip ini setelah
langkah milik pelajaran itu sendiri `test_protocol.py`, dan pengujian CI sampel dijalankan `npm test`. Pengujian
memutar ulang
[transkrip wire bersama](../../../../../03-GettingStarted/17-stateless-core/wire-transcript.json), transkrip yang sama
yang diputar ulang oleh semua bahasa lainnya.

### Masalah yang diketahui: pemeriksaan stdio SDK 2.4.0 hanya memeriksa versi saat membuka koneksi

Spesifikasi menyatakan bahwa jika server tidak mengimplementasikan versi yang diminta, server
**HARUS** merespons dengan `UnsupportedProtocolVersionError`, dan bahwa "server
menerima atau menolak setiap permintaan secara terpisah"
([Negosiasi versi protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).

Pada SDK 2.4.0, `serveStdio` hanya mengklasifikasikan pesan pembuka. Setelah
permintaan modern pertama yang bukan `server/discover`, koneksi dipatok
dan permintaan berikutnya langsung diteruskan ke server tanpa pemeriksaan versi. Langkah
transkrip `unsupported-version` ini menangkap masalah tersebut: setelah `tools/list` di
`2026-07-28`, sebuah `tools/list` yang menyatakan `1900-01-01` mengembalikan hasil alih-alih
menghasilkan `-32022`. Handler HTTP tidak terpengaruh karena memeriksa setiap permintaan.

Server pelajaran mengatasinya dengan `VersionCheckedStdio`
transport kecil, yang diteruskan melalui opsi `serveStdio`milik `transport` . Transport tersebut
menjawab setiap permintaan yang menyatakan versi yang tidak didukung dengan `-32022` serta nilai
`supported` dan `requested` , lalu meneruskan semua permintaan lainnya. Hapus
setelah rilis SDK memeriksa setiap permintaan stdio. **BELUM DIVERIFIKASI:** apakah
rilis SDK yang lebih baru memperbaiki masalah ini. Belum ada laporan masalah yang diajukan dari
kursus ini.

## Langkah 6: Jalankan latihan peer lama

Solusi [TypeScript untuk peer lama](../solution/typescript/README.md) menjalankan
`@modelcontextprotocol/client` 2.4.0 terhadap peer Python beku yang sama dengan solusi Python,
dan merekam setiap pesan di wire. Gunakan Node.js
26.14.0 dan Python 3.10 atau yang lebih baru. Dari
`03-GettingStarted\20-migrate-legacy-peer\solution\typescript`:

```powershell
npm ci
npm run build
npm test
```

Harapkan `tests 30` dan `pass 30`. Pengujian mengonfirmasi tabel mode pada Langkah 3:
`'auto'` tetap dalam mode modern saat berhadapan dengan peer 2026-07-28, beralih ke `initialize`
untuk setiap jawaban probe versi lama, dan `{ pin: '2026-07-28' }` menolak dengan
`EraNegotiationFailed` sebelum `initialize`. Pengujian juga mengamati detail berikut,
yang tidak dijelaskan dalam butir-butir Langkah 3:

- **Probe proses saudara menyembunyikan era dari jejak Anda sendiri.** Dengan
  `StdioClientTransport`, jejak sesi tidak berisi `server/discover`, sehingga
  tidak dapat membuktikan `2026-07-28` keduanya. Subkelas kosong dari
  `StdioClientTransport` melakukan probe di proses sesi itu sendiri, sehingga Anda dapat
  merekamnya.
- **Respons 403 dapat lolos sebagai `InsufficientScopeError`.** Respons 403 biasa menghasilkan
  `SdkHttpError(ClientHttpForbidden)`, tetapi respons 403 dengan
  `error="insufficient_scope"` dan tanpa penyedia OAuth menghasilkan
  `InsufficientScopeError`, yang bukan merupakan `SdkError`.
  `initialize`.
- **Di stdio, kesalahan izin pada probe memang menentukan era.** Jika
  probe menerima `-32010`, `'auto'` menganggapnya sebagai versi lama dan mengirimkan `initialize`.
  Gunakan mode pin, atau tolak fallback sendiri seperti yang dilakukan solusi
  `refusePermissionFallback()` tersebut. Pengamanan itu adalah praktik lab ini, bukan
  aturan spesifikasi.
- **Validasi output memerlukan `listTools()` terlebih dahulu.** `callTool()` menolak
  konten terstruktur yang melanggar `outputSchema`, di kedua era, tetapi
  hanya jika permintaan sebelumnya `listTools()` menyimpan skema dalam cache.

Kembali ke [ringkasan pelajaran](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->