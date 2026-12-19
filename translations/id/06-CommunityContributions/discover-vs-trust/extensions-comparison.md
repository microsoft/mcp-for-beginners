# Perbandingan Skills, Server Cards, dan Events

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards, dan Events adalah ekstensi MCP resmi. Ketiganya berstatus
dalam **Beta**: "Penggunaan nyata dipersilakan. Perubahan yang berpotensi merusak kompatibilitas didokumentasikan." Masing-masing
mudah disalahartikan sebagai sesuatu yang bukan dirinya, dan tidak satu pun memberi izin
untuk melakukan apa pun. Halaman ini menjelaskan apa yang distandardisasi oleh masing-masing, bagaimana alurnya
bekerja, dan apa yang tidak dibuktikannya.

Bayangkan sebuah hotel. Skill adalah prosedur tercetak yang diberikan resepsionis
kepada Anda, dengan cap nama meja resepsionis yang memberikannya. Server Card adalah papan nama di
depan. Event adalah resepsionis yang menelepon kamar Anda saat paket tiba. Anda akan
membaca prosedurnya sebelum mengikutinya, mencocokkan papan nama dengan orang di
meja, dan tetap memutuskan sendiri apakah akan turun mengambil paket.

Ekstensi dinonaktifkan secara default. Server mengiklankan ekstensi di
`server/discover`, dan klien menggunakannya hanya setelah memilih untuk mengaktifkannya dan melihat
SDK Python yang dipatok oleh lab ini, `mcp==2.3.0`, tidak memiliki dukungan bawaan
untuk ketiganya: pencarian pada kode sumbernya tidak menemukan `skills/list`,
`skills/get`, `events/list`, `events/poll`, ataupun `server-card`. Karena itu,
satu-satunya bagian halaman ini yang dapat dijalankan adalah pilihan Server Card, yang
diimplementasikan sendiri oleh lab ini.

## Sekilas

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Ekstensi** | `io.modelcontextprotocol/skills` | MCP Server Card, jenis media `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Tahap** | Beta, tujuan belum ditetapkan | Beta, tujuan belum ditetapkan | Beta, tujuan belum ditetapkan |
| **Label Beta pada ikhtisar ekstensi sejak** | 2026-10-29 (spesifikasi juga beralih ke `specification/beta/` hari itu) | 2026-10-29 | 2026-11-20 (spesifikasi ditambahkan dengan status Beta pada 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. Dibuka pada 2026-04-23, digabung pada 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. Dibuka pada 2026-01-21, digabung pada 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. Dibuka pada 2026-10-05, digabung pada 2026-11-19. |
| **Yang distandardisasi** | Menyediakan Agent Skills melalui MCP: `skills/list`, `skills/get`, opsional `resources/directory/read`, dan entri skill dengan frontmatter serta manifest digest file. File dibaca menggunakan `resources/read`. | Dokumen JSON yang menjelaskan identitas dan detail koneksi satu server sebelum Anda terhubung, ditemukan melalui Katalog AI di `/.well-known/ai-catalog.json` | Berlangganan ke event dari sistem hulu dengan argumen: `events/list`, lalu melakukan polling (`events/poll`), push (`events/stream`), atau pengiriman webhook (`events/subscribe`) dengan kursor yang dapat dilanjutkan |
| **Penyedianya** | Server MCP yang terhubung, melalui koneksi MCP Anda | Operator server, pada origin HTTP. Katalog dapat menunjuk ke kartu di domain lain. | Server MCP terhubung yang menjembatani sistem hulu, seperti email atau insiden |
| **Kapan Anda membacanya** | Setelah `server/discover` mengiklankan ekstensi tersebut, saat host menyusun daftar skill atau model maupun pengguna memilih sebuah skill | Sebelum Anda terhubung ke server HTTP jarak jauh, misalnya untuk mengonfigurasi koneksi | Setelah `server/discover` mengiklankan ekstensi tersebut, saat Anda berlangganan dan setiap kali event tiba |
| **Yang tidak dibuktikannya** | Bahwa skill tersebut aman atau ditulis oleh pihak yang Anda kira. Digest membuktikan bahwa file cocok dengan entri, bukan bahwa salah satunya dapat dipercaya. Nama skill tidak menunjukkan kepengarangan atau dukungan. | Apa pun yang berwenang. Klien TIDAK BOLEH memperlakukan isi kartu sebagai sumber otoritatif untuk keputusan keamanan atau kontrol akses. Dukungan ekstensi dapat berbeda untuk tiap pengguna. Kartu tidak mencantumkan tools. | Bahwa payload benar atau aman. Payload tidak tepercaya, seperti hasil tool. Menerima event tidak pernah memberi wewenang kepada agen untuk bertindak. |
| **Tidak sama dengan** | Skill vendor, seperti [skill di agen Microsoft Foundry (pratinjau)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), yang Anda tulis dan versikan di dalam produk tersebut. Skill sistem file lokal, yang TIDAK BOLEH ditiru oleh skill yang disediakan MCP menurut ketentuan host. Tool, yang dijalankan di server alih-alih memberi instruksi kepada model. | Registri `server.json`, tempat penerbit mengirimkan entri ke MCP Registry di bawah namespace terautentikasi. `server/discover`, yang bersifat langsung dan per koneksi. Katalog per pengguna yang berisi tools yang boleh Anda panggil. | `notifications/tools/list_changed` dan bagian lain dari keluarga `list_changed` , yang hanya menyatakan bahwa sebuah daftar berubah dan tidak membawa argumen, payload, atau kursor. `notifications/resources/updated`. Tasks, yang melacak operasi yang dimulai sendiri oleh klien. |
| **Dukungan di `mcp==2.3.0`** | Tidak ada | Tidak ada. Lab ini mengambil dan memvalidasi kartu dengan kodenya sendiri. | Tidak ada |
| **Di lab ini** | Dibandingkan di sini, tidak dijalankan | Pilihan [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Dibandingkan di sini, tidak dijalankan |

Untuk melihat daftar registri, Server Card, `server/discover`, dan `tools/list`
secara berdampingan, lihat
[Empat cara untuk mengetahui tentang server](README.md#four-ways-to-learn-about-a-server).

## Penemuan Skills yang terikat pada origin

Identitas skill adalah pasangan label server yang diberikan host kepada server penyedianya
dan URI skill. Dua server dapat sama-sama menyediakan
`skill://refunds/SKILL.md`, dan keduanya merupakan skill yang tidak terkait.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. Server menyatakan `resources` dan `io.modelcontextprotocol/skills` di
   `server/discover`. Klien memanggil `skills/list` dan `skills/get` hanya setelah
   melihat deklarasi tersebut.
2. `skills/list` mengembalikan frontmatter setiap skill dan manifest lengkap berisi
   file-file beserta digest dan ukuran SHA-256-nya. Jika host hanya memiliki URI,
   `skills/get` mengembalikan entri tersebut. URI yang tidak dikenal akan menghasilkan `-32602`.
3. Saat host membaca file yang tercantum, host WAJIB memverifikasi ukuran dan digest, serta
   TIDAK BOLEH menggunakan konten yang tidak cocok. Host juga WAJIB membandingkan
   `SKILL.md` frontmatter dengan entri.
4. Host WAJIB menandai konten skill dengan server asalnya saat konten tersebut
   masuk ke konteks model, dan WAJIB mengidentifikasi server menggunakan label yang ditetapkan host,
   bukan dengan `serverInfo.name`.
5. Jika host menyimpan persetujuan, host WAJIB mengikatnya ke setiap `uri` dan
   `digest` di dalam entri. Kumpulan yang berbeda berarti persetujuan dicabut, dan
   host WAJIB meminta persetujuan lagi sebelum memuat atau menjalankan.

Penemuan bukanlah izin. Host WAJIB memperlakukan konten skill sebagai masukan yang tidak tepercaya
dan TIDAK BOLEH menganggapnya lebih berwenang daripada konteks lainnya. Eksekusi kode di sisi host
dan kolom `allowed-tools` memerlukan persetujuan eksplisit untuk setiap skill. Spesifikasi
mengizinkan host mensyaratkan persetujuan sebelum pemuatan; praktik lab ini adalah
melakukannya, dan meminta persetujuan lagi setiap kali manifest berubah.

Pilihan [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
menguji setiap langkah bernomor berdasarkan snapshot yang direkam di
`SkillsElectiveTests` di
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Tidak ada server `skills/list` langsung di lab ini.

## Pengambilan Server Card publik

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Klien yang melakukan penemuan tingkat domain SEBAIKNYA mencoba
   `/.well-known/ai-catalog.json`.
2. Entri Server Card memiliki `identifier`, sebuah `type` dari
   `application/mcp-server-card+json`, dan tepat satu dari `url` atau `data`.
3. Klien SEBAIKNYA mengirim `Accept: application/mcp-server-card+json` saat
   menerima kartu. Server BOLEH meng-host kartunya di
   `<streamable-http-url>/server-card`.
4. Kartu yang di-host WAJIB menggunakan HTTPS di lingkungan produksi. HTTP hanya untuk pengembangan lokal
   saja, itulah sebabnya pilihan ini tetap menggunakan `127.0.0.1`.
5. Klien SEBAIKNYA memverifikasi klaim kartu terhadap koneksi langsung dan
   mengutamakan nilai runtime jika keduanya berbeda. Klien TIDAK BOLEH memperlakukan isi kartu
   sebagai sumber otoritatif untuk keputusan keamanan atau kontrol akses.

Penemuan bukanlah izin. Kartu adalah deskripsi publik yang diberikan sebelumnya. Kartu
tidak mencantumkan tools, bukan per pengguna, dan dukungan ekstensi
dinegosiasikan melalui `server/discover`.

## Pengiriman Events dari sistem hulu

Urutan ini menunjukkan pengiriman melalui polling. Push dan webhook mengirimkan bentuk
kemunculan yang sama.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Klien TIDAK BOLEH mengirim permintaan `events/*` ke server yang belum
   mengiklankan ekstensi tersebut.
2. `events/list` menjelaskan setiap jenis event. Klien berlangganan menggunakan nama
   dan argumen, sedangkan `null` kursor berarti "mulai dari sekarang".
3. Setiap kemunculan adalah `{eventId, name, timestamp, data, cursor}`. Klien
   menyimpan kursor dan melanjutkan dari sana.
4. `truncated: true` berarti event mungkin terlewat. Klien SEBAIKNYA menganggapnya
   sebagai celah dan menyimpan kursor terbaru.
5. Payload WAJIB diperlakukan dengan kehati-hatian yang sama seperti hasil tool, dan
   klien SEBAIKNYA membersihkan atau mengisolasinya sebelum sampai ke model.

Penemuan bukanlah izin. Menerima event tidak memberi wewenang kepada agen untuk
bertindak. Pemanggilan tool tindak lanjutnya mengikuti otorisasi MCP normal, dan di
host seperti lab ini, melalui gerbang persetujuan tool yang sama.

> [!NOTE]
> Ketiga alur ini berstatus Beta dan bersifat pilihan. Anda tidak memerlukannya untuk menyelesaikan
> lab. Periksa [ikhtisar ekstensi](https://modelcontextprotocol.io/extensions/overview)
> untuk melihat tahap terkini sebelum mengandalkan salah satunya.

## Asal sumber

Tahap dan tanggal tahap:

- [Ikhtisar ekstensi](https://modelcontextprotocol.io/extensions/overview),
  sumber setiap label tahap dan deskripsi Beta. Riwayatnya di
  `modelcontextprotocol/modelcontextprotocol` mencatat label berikut:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills dan Server
  Cards) serta `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Pindahkan spesifikasi Skills ke spesifikasi/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Tambahkan spesifikasi ekstensi Events dengan status Beta", 2026-11-19.
- Tanggal pull request SEP bersumber dari GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  dan [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Alur dan aturan:

- Skills:
  [ikhtisar](https://modelcontextprotocol.io/extensions/skills/overview) dan
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (negosiasi kapabilitas L35-67, URI skill L196-205, integritas L476-512,
  pertimbangan keamanan L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) dan
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, entri katalog L33-43, alur klien L102-126,
  konsistensi L146-179, lokasi hosting L181-200, keamanan transport
  L287-290).
- Events:
  [ikhtisar](https://modelcontextprotocol.io/extensions/events/overview) dan
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (pengantar L11-17, fallback L78, kursor polling L281, celah L689,
  payload tidak tepercaya L823-831, otorisasi L837-843).
- Skill vendor:
  [Menggunakan skill dengan agen Microsoft Foundry (pratinjau)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Apakah fitur tersebut dapat menggunakan skill yang disediakan MCP belum TERVERIFIKASI.
- Dukungan SDK: pencarian pada paket `mcp==2.3.0` yang terpasang untuk nama metode
  dan pengenal ekstensi di atas tidak menemukan kecocokan.

Kembali ke [lab](README.md) atau ke [kontribusi komunitas](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->