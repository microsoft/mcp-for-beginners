# Kajian Kes: Menerbitkan ke Rangkaian Sosial dari Agen dengan Pelayan MCP Jauh

> **Penafian:** Beberapa perkhidmatan dan projek sumber terbuka boleh menerbitkan ke rangkaian sosial, dan satu pasukan juga boleh mengintegrasikan API setiap rangkaian secara langsung. Senario di bawah disediakan sebagai satu contoh bagaimana sebuah **pelayan MCP jauh yang boleh menulis** boleh direka bentuk dan digunakan. Publora adalah perkhidmatan komersial dengan tahap percuma; corak yang diterangkan di sini terpakai kepada mana-mana pelayan MCP yang melakukan tindakan tidak boleh balik atas nama pengguna.

## Gambaran Keseluruhan

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Masa:** 20–40 minit, tidak termasuk penyediaan akaun.
Lengkapkan [kes dokumentasi](./docs-mcp/README.md) dan semak
[keselamatan](../02-Security/README.md). Ini ialah latihan berasaskan kertas; ia
tidak memerlukan akaun Publora atau akses kepada rangkaian sosial.

Alat *yang berkeupayaan menulis* mengubah data atau melakukan tindakan luaran. Draf ialah
tidak sama dengan gerbang kelulusan yang dikuatkuasakan. *Idempotensi* bermaksud bahawa pengulangan
permintaan yang sama menghasilkan kesan yang dimaksudkan hanya sekali di bawah kontrak yang didokumenkan.
OAuth ialah cara pengguna memberikan akses terhad kepada aplikasi tanpa
berkongsi kata laluan. PKCE (Proof Key for Code Exchange) membantu melindungi kod
keizinan OAuth daripada pemintasan.

## Objektif pembelajaran

- Bezakan draf daripada sempadan kelulusan yang dikuatkuasakan oleh pelayan.
- Kenal pasti tindakan yang selamat apabila hasil permintaan penerbitan tidak dapat dipastikan.

Keupayaan produk di bawah dikaitkan dengan
[README pada semakan baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Petikan sumber dan perkhidmatan yang dihoskan berbeza. Protokol, penerbitan yang dihoskan,
percubaan semula dan tingkah laku pengujian belum disahkan di sini; tiada satu pun
versi disahkan di sini sebagai pelaksanaan MCP 2026-07-28.

Ejen mungkin merangka hantaran untuk beberapa rangkaian, masing-masing dengan API dan
peraturan media tersendiri. Alat penerbitan boleh melaksanakan langkah seterusnya, tetapi panggilan yang tersilap
boleh mendedahkan kandungan kepada umum. Kes ini memfokuskan perlindungan bagi operasi tulis tersebut.

## Senario

Satu pasukan kecil perhubungan pembangun merangka pos di dalam agen (Claude, VS Code, Cursor — pelanggan tidak penting). Mereka mahu agen itu:

- melihat akaun sosial mana yang telah disambungkan oleh pasukan,
- merangka pos dan menyimpannya sebagai draf untuk diluluskan oleh manusia,
- melampirkan imej,
- menjadualkannya ke beberapa rangkaian pada masa yang dipilih,
- dan kemudian melaporkan bagaimana prestasinya.

Yang penting, mereka mahu agen itu *tidak boleh* menerbitkan secara tidak sengaja semasa mereka masih mencuba.

## Alat Digunakan

- [Pelayan MCP Publora](https://github.com/publora/mcp-server) — vendor tersebut
  mendokumentasikan perkhidmatan Streamable HTTP terhos dengan alat penerbitan, penjadualan,
  media dan akaun. README semasanya menyatakan bahawa analitik LinkedIn
  tersedia melalui API REST-nya, **bukan** MCP terhos. Penyenaraian registri dan
  nama alat bukan bukti pematuhan protokol atau keselamatan kebenaran.

## Aliran kerja konseptual

Urutan di bawah menerangkan aliran kerja yang dimaksudkan, bukan pelaksanaan terhos yang telah disahkan
Semak skema alat dan kebenaran semasa sebelum bergantung pada
sebarang operasi. Untuk pelajaran ini, jangan sambungkan akaun atau terbitkan siaran.

1. **Sambungkan pelayan.** Vendor mendokumenkan log masuk melalui pelayar untuk
   klien OAuth yang disokong dan kunci API untuk persekitaran lain. Pelaksanaan tanpa kepala tidak
   semestinya bermakna OAuth tidak disokong. Sahkan keupayaan sebenar klien dan
   pelayan; jangan letakkan kelayakan dalam konfigurasi yang disimpan dalam repositori.
2. **Senaraikan sambungan.** Ejen memanggil `list_connections` dan menerima akaun yang disambungkan bersama pengecamnya.
3. **Draf.** Ejen memanggil `create_post` *tanpa* masa yang dijadualkan. Siaran disimpan sebagai draf — tiada apa-apa diterbitkan.
4. **Lampirkan media.** URL imej awam dihantar dalam panggilan yang sama; pelayan memuat turun dan mengesahkannya.
5. **Jadualkan.** Selepas seseorang meluluskan, `update_post` menetapkan status kepada dijadualkan dengan masa ISO 8601.
6. **Ukur.** Temui alat statistik yang tersedia untuk rangkaian anda.
   Vendor mendokumenkan `post_stats` untuk akaun Mastodon dan Bluesky yang disokong;
   gunakan dokumentasi REST API-nya untuk analitik LinkedIn dan bukannya menganggap
   bahawa alat yang lebih lama `linkedin_post_stats` itu masih wujud sebagai alat MCP pada perkhidmatan yang dihoskan.

## Contoh Petikan Arahan

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Carta Alir Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Pelaksanaan Teknikal

Pengajaran di bawah ialah keperluan reka bentuk untuk dinilai dalam integrasi yang boleh menulis
, bukan dakwaan bahawa tingkah laku vendor yang belum dilaksanakan telah disahkan.

### Penemuan terbuka, pelaksanaan diautentikasi

Pelaksanaan mungkin menjadikan skema alat tersedia kepada umum sambil memerlukan kebenaran
untuk pelaksanaan, atau mungkin melindungi kedua-duanya. Jangan anggap bahawa Publora membenarkan
akses tanpa nama `tools/list`: snapshot sumber yang diterbitkan menyemak kunci API sebelum mengendalikan
permintaan MCP
([sumber](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Bagi pelaksanaan protokol semasa, gunakan metadata bagi setiap permintaan dan
`server/discover`, bukannya `initialize` jabat tangan. Bagi operasi yang dilindungi OAuth,
ikuti keperluan spesifikasi semasa bagi `401` cabaran, metadata sumber terlindung,
serta keperluan penemuan pelayan kebenaran. Penemuan terbuka ialah pilihan
penggunaan, bukan kebenaran untuk memanggil alat.

### Pendaftaran: pendaftaran pelanggan dinamik, dan apa yang menggantikannya

Vendor mendokumenkan log masuk OAuth melalui pelayar, tetapi metadata yang dihoskan, PKCE,
tingkah laku token muat semula dan mekanisme pendaftaran belum disahkan di sini.
Periksa metadata sumber terlindung yang sebenar dan pelayan kebenaran yang berkaitan
sebelum memilih aliran pendaftaran.

Pendaftaran klien dinamik (DCR) membolehkan klien mendaftar dengan pelayan
kebenaran. Dalam MCP 2026-07-28, anggapnya sebagai tingkah laku keserasian yang telah usang.
Alternatif yang disyorkan ialah Dokumen Metadata ID Klien (CIMD): klien
mengehoskan metadatanya pada URL HTTPS yang digunakan sebagai `client_id`. Prapendaftaran juga disokong.
Klien mengesahkan penerbit dalam respons kebenaran, menggunakan PKCE,
dan meminta token untuk sumber yang dimaksudkan. Semak pelayan sebenar sebelum
menganggap bahawa ia menyokong CIMD.

### Anotasi alat bukan hiasan

Untuk pelaksanaan anda, berikan alat tajuk yang berguna dan petunjuk yang berkenaan:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, dan `openWorldHint`.

Klien boleh menggunakan petunjuk ini apabila membentangkan pilihan pengesahan. Petunjuk ini ialah
petunjuk yang tidak dipercayai, bukannya penguatkuasaan kebenaran atau kelulusan; pelayan mesti menguatkuasakan
peraturannya sendiri. Semak keperluan semakan semasa bagi setiap direktori penyambung
dan bukannya menganggap terdapat dasar sejagat.

### Buat pengecam tidak boleh direka

Salin pengecam platform daripada `list_connections` bukannya meneka pengecam tersebut.
Pada pelayan anda, sahkan pengecam tersebut dan pemilikannya sebelum mengubah
atau menerbitkan siaran. Tingkah laku penolakan di pihak vendor belum disahkan di sini.

Tolak pengecam yang tidak diketahui atau tidak dibenarkan, bukannya bertindak berdasarkan nilai yang diteka.

### Gagal sebelum menerbitkan, dengan mesej boleh tindakan

Sesetengah rangkaian memerlukan media. Sahkan keperluan khusus platform sebelum
menjadualkan dan pulangkan ralat yang mengenal pasti keperluan yang belum dipenuhi.

Contohnya, "Instagram memerlukan media — lampirkan imej atau video" lebih
mudah ditindaklanjuti berbanding yang bersifat umum `400` ralat.

### Buat percubaan semula selamat

Jangan anggap bahawa `create_post` atau `update_post` menerima atau menguatkuasakan suatu
kunci idempotensi: tingkah laku perkhidmatan terhos mereka belum disahkan. Semak versi terkini bagi
skema dan baca kontrak percubaan semula penyedia. Jika tamat masa menyebabkan status penerbitan
tidak pasti, periksa hantaran sedia ada sebelum mencuba semula dan bukannya mencipta
satu lagi.

Untuk pelayan yang anda kawal, terima kunci idempotensi, ikatkannya pada pemanggil dan
permintaan, tolak penggunaan semula yang bercanggah, dan ulang hasil yang direkodkan untuk
cubaan semula yang serupa. Uji permintaan pendua dan serentak dengan penyedia penerbitan yang disuntik
sebelum bergantung pada jaminan itu.

### Sediakan cara untuk menguji yang tidak menerbitkan apa-apa

Gunakan kotak pasir yang didokumenkan oleh penyedia atau penerbit yang disuntik apabila menguji laluan
penulisan. Rentetan sasaran yang direka-reka bukan sempadan keselamatan; jangan anggap bahawa ia
menghalang penerbitan.

Bagi pelayan yang anda kawal, asingkan kelayakan dan destinasi ujian daripada
persekitaran produksi, uji kelulusan dan pengendalian permintaan pendua, serta pastikan bahawa
penerbit tidak menerima sebarang permintaan akaun sebenar. Jangan jalankan ujian mutasi semata-mata
untuk mengetahui sama ada no-op yang tidak didokumenkan wujud.

## Berlatih dan semak

Menggunakan senario di atas, tulis cadangan tiga langkah: tunjukkan draf dan
destinasi kepada manusia, rekodkan kelulusan, kemudian jadualkan kandungan yang diluluskan.
Sekarang andaikan panggilan penjadualan tamat masa. Jangan hantar permintaan tulis kedua secara membuta tuli:
periksa dahulu siaran sedia ada dan kontrak percubaan semula penyedia. Prompt
sahaja tidak menguatkuasakan kelulusan; lapisan dasar atau kelayakan berasingan mesti
menguatkuasakannya.

Jika permintaan penemuan baca sahaja gagal, semak pengesahan penyedia dan
dokumentasi protokol. Jangan menguji kebenaran akses dengan menerbitkan kepada akaun sebenar.
Tanpa kotak pasir yang didokumenkan, lakukan latihan ini secara teori.

## Ringkasan

- Langkah penerbitan beralih daripada pelayar ke perbualan yang sama tempat kandungan ditulis, dan amalan mengutamakan draf memastikan manusia terus terlibat. Nyatakan dengan tepat maksudnya: draf ialah suatu konvensyen, bukannya sempadan. Kredensial yang sama boleh menjadualkan atau menerbitkan kandungan, jadi sesiapa yang memerlukan gerbang kelulusan sebenar perlu menguatkuasakannya di luar permukaan alat — menggunakan kredensial berasingan atau lapisan dasar di hadapan pelayan.
- Perbezaan antara rangkaian — keperluan media, rangkaian kiriman dan kawalan balasan — dikendalikan sekali sahaja di pelayan, bukannya dalam setiap ejen yang berkomunikasi dengannya.
- Vendor mendokumentasikan berbilang integrasi klien. Sama ada sesuatu
  integrasi menyokong penemuan protokol semasa atau CIMD perlu disemak
  secara berasingan; kedua-duanya tidak disahkan di sini.

## Rujukan

- [Pelayan MCP Publora (sumber)](https://github.com/publora/mcp-server)
- [Dokumentasi API dan MCP Publora](https://docs.publora.com)
- [Entri Pendaftaran MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Spesifikasi MCP — Kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Spesifikasi MCP — Alat dan anotasi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Langkah Seterusnya

- Kes pilihan terdahulu: [Pengurusan API](./apimsample.md)
- Kembali ke: [Gambaran keseluruhan kajian kes](./README.md)
- Selepas kes: [Topik lanjutan](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->