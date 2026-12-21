# Bandingkan Skills, Server Cards dan Events

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards dan Events ialah sambungan rasmi MCP. Ketiga-tiganya berada
dalam **Beta**: "Penggunaan sebenar dialu-alukan. Perubahan yang memutuskan keserasian didokumenkan.” Setiap
satu mudah disalah anggap sebagai sesuatu yang bukan, dan tiada satu pun memberi kebenaran
untuk melakukan apa-apa. Halaman ini menerangkan perkara yang dipiawaikan oleh setiap satunya, cara alirannya
berfungsi dan perkara yang tidak dibuktikannya.

Bayangkan sebuah hotel. Skill ialah prosedur bercetak yang diberikan oleh kaunter hadapan
kepada anda, dengan cop kaunter yang memberikannya. Server Card ialah papan tanda di luar
hotel. Event pula ialah panggilan daripada kaunter ke bilik anda apabila bungkusan tiba. Anda patut
membaca prosedur sebelum mengikutinya, menyemak papan tanda dengan orang di
kaunter, dan tetap membuat keputusan sendiri sama ada hendak turun mengambil bungkusan itu.

Sambungan dilumpuhkan secara lalai. Pelayan mengiklankan sambungan melalui
`server/discover`, dan klien menggunakannya hanya selepas memilih untuk mengaktifkannya dan melihat
pengiklanan itu. SDK Python yang ditetapkan oleh makmal ini, `mcp==2.3.0`, tidak mempunyai sokongan terbina dalam
untuk mana-mana daripada tiga sambungan ini: carian dalam sumbernya tidak menemui `skills/list`,
`skills/get`, `events/list`, `events/poll`, atau `server-card`. Itulah sebabnya
satu-satunya bahagian halaman ini yang boleh dijalankan ialah pilihan Server Card, yang
dilaksanakan sendiri oleh makmal ini.

## Sekilas pandang

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Sambungan** | `io.modelcontextprotocol/skills` | MCP Server Card, jenis media `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Peringkat** | Beta, destinasi belum dinyatakan | Beta, destinasi belum dinyatakan | Beta, destinasi belum dinyatakan |
| **Label Beta pada gambaran keseluruhan sambungan sejak** | 2026-10-29 (spesifikasi itu juga berpindah ke `specification/beta/` hari tersebut) | 2026-10-29 | 2026-11-20 (spesifikasi itu ditambahkan pada peringkat Beta pada 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Muktamad. Dibuka pada 2026-04-23, digabungkan pada 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Muktamad. Dibuka pada 2026-01-21, digabungkan pada 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Muktamad. Dibuka pada 2026-10-05, digabungkan pada 2026-11-19. |
| **Perkara yang dipiawaikannya** | Menyediakan Agent Skills melalui MCP: `skills/list`, `skills/get`, pilihan `resources/directory/read`, dan entri skill dengan frontmatter serta manifes cincangan fail. Fail dibaca menggunakan `resources/read`. | Dokumen JSON yang menerangkan identiti dan butiran sambungan satu pelayan sebelum anda menyambung, ditemui melalui Katalog AI di `/.well-known/ai-catalog.json` | Melanggan peristiwa huluan dengan argumen: `events/list`, kemudian tinjauan berkala (`events/poll`), tolakan (`events/stream`)atau penghantaran webhook (`events/subscribe`) dengan kursor yang boleh disambung semula |
| **Pihak yang menyediakannya** | Pelayan MCP yang disambungkan, melalui sambungan MCP anda | Pengendali pelayan, pada asal HTTP. Katalog boleh merujuk kepada kad pada domain lain. | Pelayan MCP yang disambungkan dan menjadi perantara kepada sistem huluan, seperti e-mel atau insiden |
| **Waktu anda membacanya** | Selepas `server/discover` mengiklankan sambungan itu, apabila hos membina senarai skillnya atau model atau pengguna memilih skill | Sebelum anda menyambung kepada pelayan HTTP jauh, contohnya untuk mengkonfigurasi sambungan | Selepas `server/discover` mengiklankan sambungan itu, apabila anda melanggan dan setiap kali peristiwa tiba |
| **Perkara yang tidak dibuktikannya** | Bahawa skill itu selamat atau ditulis oleh pihak yang anda sangka. Cincangan membuktikan fail sepadan dengan entri, bukannya kedua-duanya boleh dipercayai. Nama skill tidak membawa maklumat kepengarangan atau pengesahan. | Apa-apa yang berautoriti. Klien MESTI TIDAK menganggap kandungan kad sebagai berautoriti untuk keputusan keselamatan atau kawalan akses. Sokongan sambungan mungkin berbeza mengikut pengguna. Kad tidak menyenaraikan sebarang alat. | Bahawa muatan itu benar atau selamat. Muatan tidak dipercayai, seperti hasil alat. Menerima peristiwa tidak pernah membenarkan ejen bertindak. |
| **Tidak sama dengan** | Skill vendor, seperti [skill dalam ejen Microsoft Foundry (pratonton)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), yang anda karang dan versikan dalam produk itu. Skill sistem fail setempat, yang hos MESTI TIDAK membenarkan skill yang disediakan melalui MCP menyamar sebagai skill tersebut. Alat, yang dijalankan pada pelayan dan bukannya memberikan arahan kepada model. | Pendaftaran `server.json`, tempat penerbit menyerahkan entri kepada MCP Registry di bawah ruang nama yang disahkan. `server/discover`, yang aktif dan khusus untuk setiap sambungan. Katalog alat khusus pengguna yang dibenarkan untuk anda panggil. | `notifications/tools/list_changed` dan selebihnya daripada keluarga `list_changed` , yang hanya menyatakan bahawa senarai telah berubah dan tidak membawa argumen, muatan atau kursor. `notifications/resources/updated`. Tasks, yang menjejaki operasi yang dimulakan sendiri oleh klien. |
| **Sokongan dalam `mcp==2.3.0`** | Tiada | Tiada. Makmal ini mengambil dan mengesahkan kad menggunakan kodnya sendiri. | Tiada |
| **Dalam makmal ini** | Dibandingkan di sini, tidak dijalankan | Pilihan [Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Dibandingkan di sini, tidak dijalankan |

Untuk senarai pendaftaran, Server Card, `server/discover`, dan `tools/list`
secara bersebelahan, lihat
[Empat cara untuk mengetahui tentang pelayan](README.md#four-ways-to-learn-about-a-server).

## Penemuan Skills yang terikat pada asal

Identiti sesuatu skill ialah gabungan label hos bagi pelayan yang menyediakannya
dan URI skill itu. Dua pelayan boleh menyediakan kedua-duanya
`skill://refunds/SKILL.md`, dan kedua-duanya ialah skill yang tidak berkaitan.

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

1. Pelayan mengisytiharkan `resources` dan `io.modelcontextprotocol/skills` dalam
   `server/discover`. Klien memanggil `skills/list` dan `skills/get` hanya selepas
   melihat pengisytiharan itu.
2. `skills/list` mengembalikan frontmatter setiap skill dan manifes lengkap
   failnya berserta cincangan SHA-256 dan saiz. Apabila hos hanya mempunyai URI,
   `skills/get` mengembalikan entri itu sahaja. URI yang tidak diketahui mengembalikan `-32602`.
3. Apabila hos membaca fail yang disenaraikan, ia MESTI mengesahkan saiz dan cincangan, dan
   MESTI TIDAK menggunakan kandungan yang tidak sepadan. Ia juga MESTI membandingkan
   `SKILL.md` frontmatter dengan entri.
4. Hos MESTI menandakan kandungan skill dengan pelayan asalnya pada saat kandungan itu
   memasuki konteks model, dan MESTI mengenal pasti pelayan menggunakan label yang diberikan oleh hos,
   bukannya `serverInfo.name`.
5. Jika hos menyimpan kelulusan, ia MESTI mengikatnya kepada setiap `uri` dan
   `digest` dalam entri itu. Set yang berbeza bermakna kelulusan dibatalkan, dan
   hos MESTI meminta kelulusan sekali lagi sebelum memuatkan atau melaksanakan.

Penemuan bukan kebenaran. Hos MESTI menganggap kandungan skill sebagai input yang tidak dipercayai
dan MESTI TIDAK menganggapnya lebih berautoriti daripada konteks lain. Pelaksanaan kod pada pihak hos
dan medan `allowed-tools` memerlukan kelulusan yang jelas bagi setiap skill. Spesifikasi
membenarkan hos mensyaratkan kelulusan sebelum pemuatan; amalan makmal ini adalah
untuk berbuat demikian, dan meminta kelulusan sekali lagi setiap kali manifes berubah.

Pilihan [Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
menguji setiap langkah bernombor berdasarkan petikan keadaan yang direkodkan dalam
`SkillsElectiveTests` dalam
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Tiada pelayan `skills/list` langsung dalam makmal ini.

## Pengambilan Server Card awam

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

1. Klien yang melakukan penemuan pada peringkat domain SEPATUTNYA mencuba
   `/.well-known/ai-catalog.json`.
2. Entri Server Card mempunyai `identifier`, satu `type` daripada
   `application/mcp-server-card+json`, dan tepat satu daripada `url` atau `data`.
3. Klien SEPATUTNYA menghantar `Accept: application/mcp-server-card+json` apabila ia
   mendapatkan kad itu. Pelayan BOLEH mengehoskan kadnya di
   `<streamable-http-url>/server-card`.
4. Kad yang dihoskan MESTI menggunakan HTTPS dalam persekitaran pengeluaran. HTTP hanya untuk pembangunan setempat
   sahaja, sebab itulah pilihan ini kekal pada `127.0.0.1`.
5. Klien SEPATUTNYA mengesahkan dakwaan kad terhadap sambungan langsung dan
   mengutamakan nilai masa jalan jika terdapat percanggahan. Klien MESTI TIDAK menganggap kandungan kad
   sebagai berautoriti untuk keputusan keselamatan atau kawalan akses.

Penemuan bukan kebenaran. Kad ialah penerangan awam yang disediakan lebih awal. Kad itu
tidak menyenaraikan alat, bukan khusus untuk setiap pengguna dan sokongan sambungan
dirundingkan dalam `server/discover`.

## Penghantaran Upstream Events

Urutan ini menunjukkan penghantaran melalui tinjauan berkala. Tolakan dan webhook menghantar bentuk kejadian
yang sama.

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

1. Klien MESTI TIDAK menghantar permintaan `events/*` kepada pelayan yang belum
   mengiklankan sambungan itu.
2. `events/list` menerangkan setiap jenis peristiwa. Klien melanggan dengan nama
   dan argumen, manakala `null` kursor bermaksud “bermula dari sekarang”.
3. Setiap kejadian ialah `{eventId, name, timestamp, data, cursor}`. Klien
   menyimpan kursor dan menyambung semula daripadanya.
4. `truncated: true` bermaksud peristiwa mungkin telah terlepas. Klien SEPATUTNYA menganggap
   perkara itu sebagai jurang dan menyimpan kursor baharu.
5. Muatan MESTI dikendalikan dengan kewaspadaan yang sama seperti hasil alat, dan
   klien SEPATUTNYA membersihkan atau mengasingkannya sebelum muatan itu sampai kepada model.

Penemuan bukan kebenaran. Menerima peristiwa tidak membenarkan ejen untuk
bertindak. Panggilan alat susulannya melalui kebenaran MCP biasa, dan dalam
hos seperti makmal ini, melalui pintu kelulusan alat yang sama.

> [!NOTE]
> Ketiga-tiga aliran ini berada pada peringkat Beta dan bersifat pilihan. Anda tidak memerlukannya untuk menamatkan
> makmal ini. Semak [gambaran keseluruhan sambungan](https://modelcontextprotocol.io/extensions/overview)
> untuk mengetahui peringkat terkini sebelum membina sesuatu berasaskannya.

## Asal usul sumber

Peringkat dan tarikh peringkat:

- [Gambaran keseluruhan sambungan](https://modelcontextprotocol.io/extensions/overview),
  sumber bagi setiap label peringkat dan penerangan Beta. Sejarahnya dalam
  `modelcontextprotocol/modelcontextprotocol` menetapkan tarikh label:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills dan Server
  Cards) serta `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  “Pindahkan spesifikasi Skills ke peringkat spesifikasi/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  “Tambahkan spesifikasi sambungan Events pada peringkat Beta”, 2026-11-19.
- Tarikh permintaan tarik SEP diperoleh daripada GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  dan [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Aliran dan peraturan:

- Skills:
  [gambaran keseluruhan](https://modelcontextprotocol.io/extensions/skills/overview) dan
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (rundingan keupayaan L35-67, URI skill L196-205, integriti L476-512,
  pertimbangan keselamatan L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) dan
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI terkenal L20-31, entri katalog L33-43, aliran klien L102-126,
  konsistensi L146-179, lokasi pengehosan L181-200, keselamatan pengangkutan
  L287-290).
- Events:
  [gambaran keseluruhan](https://modelcontextprotocol.io/extensions/events/overview) dan
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (pengenalan L11-17, sandaran L78, kursor tinjauan berkala L281, jurang L689,
  muatan tidak dipercayai L823-831, kebenaran L837-843).
- Skill vendor:
  [Gunakan skill dengan ejen Microsoft Foundry (pratonton)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Sama ada ciri itu boleh menggunakan skill yang disediakan melalui MCP adalah BELUM DISAHKAN.
- Sokongan SDK: carian dalam pakej `mcp==2.3.0` yang dipasang untuk nama kaedah
  dan pengecam sambungan di atas tidak menemukan sebarang padanan.

Kembali ke [makmal](README.md) atau ke [sumbangan komuniti](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->