<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Laporan pemulihan kurikulum MCP

## Keputusan dan skop

**Status dikemas kini pada 3 Disember 2026, berdasarkan `main` pada
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** PR migrasi yang diterangkan di bawah
(#1277 hingga #1302) dan PR perjalanan pemula (#1318 hingga #1332) telah
digabungkan ke dalam `main`; tiada PR lain yang terbuka semasa status ini disemak. Contoh pihak pertama menyasarkan MCP
Contoh `2026-07-28`, dengan bukti pelaksanaan luar talian natif untuk
skop di bawah. Ini **bukan pelepasan keselamatan atau pensijilan bagi setiap
SDK, penggunaan, integrasi luaran atau petikan dokumentasi**.

Audit asal bermula pada `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. Semakan
pengesahan sumber gabungan ialah
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. Bukti bagi setiap modul di bawah
direkodkan berdasarkan semakan sebelum penggabungan tersebut dan bersifat **sejarah**; ; bukti semasa yang
dihoskan terdapat dalam [CI, liputan kemas kini dan
penghasilan semula](#ci-update-coverage-and-reproduction). Laporan ini menggantikan dakwaan
status migrasi dalam [audit sejarah bertarikh](AUDIT_REPORT.md); laporan ini
tidak mengubah keputusan asal audit tersebut.

Modul **00 hingga 12** diliputi. Fail terjana `translations/` dan
`translated_images/` tidak disunting atau dikira sebagai program pihak pertama.
Eksport keselamatan mentah yang disahkan, daftar amaran lengkap, bukti keselamatan sumber
dan log arahan terperinci kekal dalam artifak sesi terhad, bukan dalam
repositori awam ini.

## Asas rasmi

Keluaran rasmi/spesifikasi disemak pada 2–3 Disember 2026. Sejarah keluaran spesifikasi
lengkap tidak mengandungi semakan stabil yang lebih baharu atau calon keluaran
yang lebih baharu. Versi lama `2026-07-28-RC` bukan semakan akhir.

| Komponen                            | Sasaran yang diperhatikan                                          | Bukti rasmi                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, terakhir                                      | [Spesifikasi][spec], [keluaran][spec-release], [log perubahan][spec-changelog]                |
| Python SDK                           | `mcp==2.3.0`                                             | [Keluaran][python-release]                                                                  |
| TypeScript SDK                       | Klien modular/pelayan/teras `2.4.0`; penyesuai Node `2.1.2` | [Keluaran][typescript-release]                                                              |
| Pakej TypeScript monolitik legasi | `@modelcontextprotocol/sdk` keluaran `1.32.2`             | [Keluaran][legacy-typescript-release]; bukan SDK monolitik `2.4.0`                         |
| C# SDK                               | `ModelContextProtocol` `2.4.0`                           | [Keluaran][csharp-release]                                                                  |
| Java SDK / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| Rust SDK                             | `rmcp` `3.12.1`                                          | [Keluaran][rust-release]                                                                    |
| Go                                   | Tidak berkenaan                                           | Tiada sumber Go atau `go.mod` yang dijejak dalam skop                                                  |
| MCP Inspector                        | Keluaran sumber rasmi `2.17.0`                         | [Keluaran][inspector-release]; pelaksanaan sumber, bukan pemasangan artifak npm yang berjaya |
| Keselamatan / kebenaran             | Semakan `2026-07-28`                                    | [Panduan keselamatan][security-spec], [kebenaran][authorization-spec]                    |

Rantai alat yang diuji ialah Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
masa jalan `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`dan Rust `1.100.1`.
Ini ialah **versi yang diuji**, bukan bukti bahawa setiap masa jalan minimum yang diisytiharkan
berfungsi. Alat dan persekitaran diasingkan; masa jalan global, kelayakan,
tetapan keselamatan atau pengesahan sijil tidak diubah.

## Syot kilat sejarah amaran keselamatan dan kebolehgunaan setempat

> **Syot kilat sejarah, bukan status amaran semasa.** Semua yang terkandung dalam bahagian ini
> dikumpulkan pada 3 Disember 2026, kira-kira dari 02:00 hingga 02:32 UTC, sebelum
> PR migrasi digabungkan. Status amaran semasa belum disemak semula untuk
> laporan ini dan tidak dinyatakan di sini. Perubahan yang digabungkan tidak membuktikan bahawa mana-mana
> amaran GitHub telah ditutup. Penyelenggara yang diberi kuasa patut menyemak tab Keselamatan
> dan menjalankan semula pertanyaan berhalaman (lihat [kerja operator
> yang masih diperlukan](#documentation-and-remaining-operator-work)).

Pengumpulan API berhalaman terakhir pada **3 Disember 2026, kira-kira 02:00
UTC**, pada mulanya mengembalikan **ID rekod yang sama sebanyak 185** seperti pengumpulan
asal. Semua halaman telah dikumpulkan. Yang penting, titik akhir yang ditanya dengan
`state=open` mengandungi **satu rekod yang telah ditandakan sebagai telah dibaiki pada 23 Oktober**. Pertanyaan
berulang yang berasingan mengesahkan percanggahan ini. Pengiraan berdasarkan keadaan rekod sebenar memberikan
jumlah **184 amaran terbuka**, bukan 185. Eksport sejarah dikekalkan
tanpa memadam rekod yang telah dibaiki secara senyap. Pertanyaan terakhir pada **02:32 UTC**
mengembalikan **182 rekod terbuka serta rekod yang telah dibaiki itu**. Bacaan API individu secara langsung
mengesahkan bahawa dua rekod kritikal lain yang lapuk pada garis dasar telah menjadi dibaiki
pada 02:28 UTC. Tiada penutupan dikaitkan dengan PR migrasi, yang masih belum
digabungkan ketika itu.

| Tahap keterukan  | Terbuka terdahulu | Terbuka terakhir | Baharu di luar julat asal secara setempat | Dibaiki semasa audit, lapuk pada garis dasar | Masih dalam julat asal secara setempat |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Kritikal  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Tinggi      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Sederhana    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Rendah       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Jumlah** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Ini ialah **bilangan tika amaran**, bukan nasihat unik atau laluan eksploit yang terbukti
Penyelarasan membandingkan julat yang diberikan bagi setiap nasihat dengan fail kunci integrasi asal
dan yang telah dikomit:

- **75** tika mempunyai pakej yang kekal di luar julat asalnya.
- **98** tika mempunyai pakej yang tiada dalam pepohon kebergantungan yang dijana semula.
- **9** tika melibatkan manifes kebergantungan terbundel lapuk yang telah dialih keluar.
- **2 rekod yang pada mulanya terbuka** sebenarnya sudah bersih dalam garis dasar dan
  ditandakan sebagai dibaiki oleh GitHub semasa syot kilat.
- **1 lagi rekod yang telah dibaiki** juga sudah bersih dalam garis dasar.

Ketiadaan bukan keputusan ujian: bukti program pengganti direkodkan
secara berasingan. Perbandingan julat setempat bukan imbasan baharu untuk semua nasihat, tindakan mengetepikan amaran
atau penutupan oleh GitHub. Kiraan sepanduk tolakan sepadan dengan keadaan terbuka sebenar masing-masing, bukan
kiraan baris yang dikembalikan tanpa penapisan.

| Sumber atau tetapan                  | Keputusan diperhatikan ((syot kilat))                   | Tindakan yang masih diperlukan                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Dependabot terbuka / ditolak        | `182` / `0`; satu rekod tetap tambahan dikembalikan | Jalankan semula pertanyaan berhalaman dan semak keadaan sekarang setelah PR digabungkan                  |
| Amaran pengimbasan kod yang terbuka          | `0`                                          | Jangan simpulkan konfigurasi pengimbas lengkap daripada senarai kosong                            |
| Nasihat repositori              | `0`                                          | Bukan bukti ketiadaan kecacatan yang tidak didedahkan                                               |
| Amaran pengimbasan rahsia             | **BELUM DISAHKAN**, HTTP `404`                   | Pentadbir mesti membezakan akses yang tidak tersedia daripada pengimbasan yang dilumpuhkan                  |
| PR terbuka yang dikarang oleh Dependabot       | `0`                                          | PR pemulihan disediakan secara manual, bukan PR bot                                   |
| Konfigurasi persediaan lalai CodeQL | **BELUM DISAHKAN**, HTTP `403`                   | Pentadbir mesti memeriksa tetapan yang berkuat kuasa                                             |
| Kemas kini keselamatan / tetapan amaran | **BELUM DISAHKAN**, HTTP `404`                   | Tiada tetapan diubah                                                                  |
| Pelaporan persendirian                  | API mengembalikan `enabled: false`                | Ikuti [SECURITY.md](SECURITY.md) dan MSRC; jangan dayakan alternatif tanpa kelulusan |

Daftar **Amaran 185 baris persendirian** mengekalkan kesemua 182 rekod yang terbuka pada
syot kilat dan tiga rekod yang telah dibaiki tetapi lapuk pada garis dasar. Daftar ini merangkumi sumber/ID,
GHSA/CVE, CVSS, pakej/ekosistem, manifes dan baris garis dasar, sampel, julat terjejas
versi tampalan pertama, hubungan kebergantungan, status PR bot, umur UTC, garis dasar,
versi/semasa, keadaan GitHub, kumpulan pembaikan dan pelupusan. Data API yang tiada
ditandakan secara jelas sebagai **BELUM DISAHKAN**. Tiga entri yang lapuk pada garis dasar tidak
dikreditkan kepada perubahan ini dan tidak diketepikan. Tiada penutupan langsung dikreditkan kepada
kerja ini.

### Kumpulan pemulihan kebergantungan

Kesemua lapan PR di bawah telah digabungkan ke dalam `main` pada 3 Disember 2026.

| Skop                     | Tika asal yang baru ditangani | PR keselamatan     | Migrasi semasa |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Modul 02                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Modul 03, termasuk Rust |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Modul 04                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| Modul 10                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

Migrasi lengkap Modul 04 (#1301) menggantikan kemas kini kebergantungan legasi yang minimum
itu (#1282); kedua-duanya telah digabungkan. Kiraan tika ialah penyelarasan julat asal
yang direkodkan dalam syot kilat di atas dan bukan kiraan amaran semasa.

## Penjejak migrasi dan pelaksanaan natif

Semua PR dalam jadual ini telah digabungkan ke dalam `main` (3 Disember 2026). Bukti setempat
direkodkan pada sumber setiap PR sebelum penggabungan, bukan pada `main`; pelaksanaan
dihoskan kemudian pada `main` dihuraikan di bawah [CI, liputan kemas kini dan
penghasilan semula](#ci-update-coverage-and-reproduction). **LULUS** bermaksud semakan yang dinamakan
lulus secara setempat pada sumber yang direkodkan. Olokan pembekal menguji integrasi SDK
tanpa membuktikan akses pembekal langsung. Suit kongsi dan semakan Inspector
natif/yang bertindih tidak boleh dijumlahkan sebagai kiraan aplikasi berasingan
.

| Modul | Tindakan dan bukti                                                                                                                                                                                                                   | PR yang digabungkan       | Had yang dinyatakan dengan jelas                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Hos yang diperbetulkan/klien/peranan model, penemuan, MRTR, persekutuan dan dakwaan kawalan data; empat rujukan setempat dan semakan lint Markdown berskop lulus                                                                                           | [#1293][pr1293] | Tiga rajah disemak sumbernya, bukan dirender                                                                                  |
| 01     | Menggantikan API empat bahasa yang direka-reka dan/lapuk; C#/kompilasi Java, Python/muatan JS/semakan sintaks lulus; 36 pertukaran wayar sebenar berskop; semakan skema JSON akhir                                                                                | [#1302][pr1302] | Contoh sebaris diuji secara berasingan; pematuhan huluan penuh tidak diperakui                                                    |
| 02     | Pelajaran keselamatan OAuth/semasa dan sampel SDK rasmi yang dilindungi; pemasangan npm bersih/binaan, 21 ujian, senarai Inspector terlindung yang berasingan/dua panggilan                                                                                      | [#1284][pr1284] | Pelayar/pembekal/CIMD/integrasi awan dan penyegaran nasihat akhir masih belum disahkan                                          |
| 03     | Kesemua 14 akar npm dipulihkan; 13 binaan serta sintaks JS, enam suit tertumpu dan 14 semakan protokol pusat; tujuh binaan .NET/ujian asap dikongsi; enam akar Java/19 ujian; enam kumpulan natif Rust; 46 semakan Python                              | [#1289][pr1289] | Satu tamat masa permulaan proses anak Python berlaku; ulangan lengkap tanpa perubahan lulus; model langsung/identiti/editor/penggunaan belum disahkan |
| 04     | JS/empat ujian protokol sebenar TS; Python/lima ujian penomboran halaman dan kedua-dua klien yang didokumenkan; ujian asap HTTP kendiri .NET dan terurus Aspire; tiga ujian Java dan pengesahan bersih; lapan operasi Inspector                                | [#1301][pr1301] | Data penyiapan disimulasikan secara jelas; penggunaan awan dan penyegaran akhir audit npm belum disahkan                              |
| 05     | Menggantikan saluran belakang legasi dengan aliran semasa yang jelas, panggilan milik pembekal dan contoh boleh laksana; 31 semakan Python, empat ujian Java, semakan buku nota luar talian dan lima operasi Inspector                                      | [#1285][pr1285] | Azure langsung/Foundry/carian/broker/kualiti dan imbasan NVD belum disahkan                                                             |
| 06     | Menggantikan API sumbangan/pustaka standard yang direka-reka dengan pelayan CSV sebenar berskop; enam ujian, klien yang didokumenkan dan senarai Inspector/ujian panggilan penapis lulus                                                                                   | [#1296][pr1296] | URL/akses fail; penerbitan dan platform lain belum disahkan                                                                 |
| 07     | Menggantikan API yang tidak disokong/statistik/dakwaan pematuhan dengan tiga senario sintetik berasaskan sumber; sembilan ujian, senarai klien dan Inspector/panggilan kehilangan perpuluhan lulus                                                                  | [#1298][pr1298] | Tiada kesahan klinikal atau EHR langsung/kewangan/dakwaan penyedia; sokongan semakan pelayan luaran belum disahkan                          |
| 08     | Menggantikan pseudokod yang tidak lengkap dengan carian dokumen dan aliran kerja klien semasa; tujuh ujian baharu, enam ujian sisi SQLite yang dikekalkan dan senarai Inspector/panggilan carian lulus                                                               | [#1297][pr1297] | Sidecar ialah pembantu Python biasa, bukan titik akhir MCP                                                                     |
| 09     | Menghapuskan Chainlit/Semantic Kernel `mcp<2` penghalang; stdio setempat semasa/lalai HTTP dan CLI pelan kajian terhad; 11 semakan unittest, pengkompilasian dan arahan yang didokumenkan lulus                                                           | [#1286][pr1286] | Titik akhir Learn awam menolak penemuan moden; saling kendali legasi eksplisit pilihan adalah berasingan                        |
| 10     | Menyatukan makmal SDK semasa dan menghapuskan pepohon Inspector terkumpul yang usang; 17 ujian dalam persekitaran pip berkunci cincang dan uv beku; pendengar sebenar, Chromium, Git sementara dan pelancaran editor yang direkodkan; bukti CLI dan GUI Inspector sebenar | [#1290][pr1290] | Inferens langsung, Toolkit disahkan/UI Copilot, klon luaran dan GUI editor sebenar belum disahkan                             |
| 11     | Menambah satu pangkalan data kanonik/aplikasi RAG untuk 13 pelajaran; 39 ujian lulus, satu ujian pangkalan data langsung dilangkau; regresi penemuan sebenar dan semakan alat Inspector                                                                                 | [#1283][pr1283] | PostgreSQL langsung/RLS, identiti, pembenaman, penggunaan dan beban belum disahkan                                                     |
| 12     | Membetulkan persediaan alat dan keserasian/sempadan keselamatan; destinasi setempat dan luaran lulus; kalkulator sedia ada dan semakan moden mentah lulus                                                                                   | [#1288][pr1288] | UI aplikasi semasa/OAuth/langkah awan tidak dilaksanakan                                                                                 |

Inventori semasa yang terhad melengkapi 77 akar calon asal
dengan suite kongsi dan contoh pengganti yang baharu diperkenalkan. Inventori ini merekodkan
kebergantungan yang diisytiharkan secara berasingan daripada masa jalan yang diuji dan
tingkah laku protokol yang diperhatikan. Pelajaran berbentuk dokumentasi, akar agregat, notebook, pembantu, klien dan
bundel pelancaran yang dihapuskan tidak dilaporkan sebagai pelayan yang berjalan secara bebas.
Pengisytiharan SDK dan fail kunci semasa dikekalkan untuk kebolehulangan berdasarkan
bukti asli yang direkodkan, bukan sebagai jaminan keserasian kekal.
Kekangan lama lalai Modul 09 bagi `mcp<2` telah dihapuskan. Tiada pengisytiharan yang dikekalkan
menghalang pembetulan bagi julat amaran asal; kesimpulan itu tidak menggantikan
imbasan nasihat baharu yang terhalang. Inventori keputusan pin peribadi
membezakan pengisytiharan SDK sebenar daripada hasil carian luas pada nama atau
sifat projek.

## Perubahan protokol dan panduan keselamatan

| Keperluan             | Dilaksanakan atau diuji                                                                                                             | Had                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Teras tanpa keadaan          | Penemuan sebenar; permintaan `_meta`, identiti pelayan, hasil lengkap; tiada jabat tangan legasi/pengepala sesi dalam laluan moden yang diuji        | Bukan suite pematuhan SDK huluan yang menyeluruh                                                            |
| Pengangkutan               | Klien stdio dan Streamable HTTP asli/pelayan; penghalaan HTTP moden/semakan hasil                                                  | Dasar proksi, pelayar, penggunaan dan asal pengeluaran memerlukan pengesahan khusus persekitaran              |
| MRTR                    | Resolusi input sebenar yang dimiliki klien/integrasi penyedia, respons bertip dan keadaan terlindung dalam sampel yang berkenaan                 | Integriti bukan penggunaan sekali sahaja atau idempotensi kesan; main semula dibenarkan yang tepat boleh mengulangi kesan |
| Bukti penemuan      | Klien Python menghantar penemuan secara eksplisit, mengesahkan `DiscoverResult`, kemudian menggunakannya                                                   | Mod paksa `discover()` sahaja boleh mengembalikan data cache sintetik dan bukan bukti protokol                       |
| Hasil/tingkah laku cache   | Semakan mentah meliputi `resultType`, medan cache, identiti pelayan, penyenaraian deterministik dan input tidak sah/hilang dalam suite yang dinamakan       | Penormalan Inspector bukan bukti bagi setiap medan mentah                                                 |
| Penomboran halaman              | Katalog 12 sumber tidak berubah, halaman empat item, pengesahan kursor, entri boleh dibaca dan ralat kursor lapuk/tidak sah                  | Tiada dakwaan tentang semantik syot kilat berbilang penulis dalam pengeluaran                                                      |
| Ciri tidak digunakan lagi     | Sampling/Roots/Perbezaan Logging, pengganti semasa, langganan ikut serta/pelabelan kemajuan dan sambungan Tasks                | Tiada dakwaan bahawa setiap sambungan pilihan telah digunakan atau diuji                                            |
| OAuth dan kebenaran | Tanggungjawab pelayan sumber berbanding klien/penyedia, semakan audiens/pengeluar/skop, tiada penghantaran token terus, CIMD/PKCE/panduan SSRF | Integrasi pengeluar interaktif dan kawalan berbilang penyewa pengeluaran belum disahkan                              |
| Kepercayaan dan kesan sampingan  | Kebenaran terikat kepada pemanggil, input terhad, keistimewaan minimum, kandungan alat tidak dipercayai dan panduan penyelarasan                      | Tiada dakwaan umum bahawa pemegang, anotasi atau penapis kandungan menguatkuasakan kebenaran                         |

Carian corak lapuk dalam sumber yang dijejaki menghasilkan **19** padanan, yang dikelaskan dan bukannya
dihapuskan secara membuta tuli: empat panggilan pembina stdio C# yang sah, enam penegasan bahawa
pengepala sesi tiada, satu penegasan kaedah pensampelan MRTR terbenam, satu pemulaan penjana
kunci RSA, dan tujuh penggunaan/ujian bagi kelas SDK `ClientSession`
. Ini tidak membuktikan tingkah laku protokol legasi. Perbandingan sejarah,
mod keserasian luaran yang eksplisit, alias CLI dan penjelasan ciri
yang tidak digunakan lagi sengaja dikekalkan dengan label.

Semakan statik bebas yang tertumpu pada sempadan kepercayaan pengeluaran yang diubah
melaporkan **tiada kerentanan sumber baharu dengan tahap keyakinan tinggi dalam
skop yang disemak**. Ia bukan penilaian keselamatan menyeluruh bagi garis dasar, masa jalan, kebergantungan, penggunaan atau penilaian
formal. Bukti terhad mengekalkan batasan kes pinggir SDK; tiada
penemuan sensitif diterbitkan sebagai nasihat awam.

## Bukti dan jurang pengimbas

| Semakan                           | Bukti semasa                                                                                                              | Batasan                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Julat amaran GitHub asal    | Kesemua 185 ID asal diselaraskan pada syot kilat 3 Dis: 182 terbuka dan tiga telah dibaiki tetapi lapuk dalam garis dasar; 182 baharu tiada isu secara setempat       | Keadaan amaran bersejarah, bukan semasa; bukan liputan nasihat baharu atau penutupan langsung yang dikreditkan kepada kerja ini         |
| Audit npm                      | Beberapa audit berskop lulus; beberapa penyegaran akhir mengembalikan HTTP `429`; kegagalan TLS titik akhir langsung dikekalkan            | **BELUM DISAHKAN** apabila gagal; graf keselamatan sahaja yang terdahulu bukan hasil audit migrasi moden             |
| NuGet                           | Dua belas imbasan projek melaporkan tiada kerentanan yang diketahui dalam semakan pemilik terkumpil                                           | Bukan bukti keselamatan semua aplikasi                                                                        |
| Cargo                           | Enam audit asli lulus selepas pemulihan; amaran penyelenggaraan bermaklumat dikekalkan                                       | Padanan nasihat dan bilangan kejadian amaran GitHub ialah ukuran yang berbeza                                     |
| dependency-check Java           | Pangkalan data NVD/akses API tidak lengkap                                                                                            | **BELUM DISAHKAN**, bukan imbasan bersih                                                                             |
| Python                          | Bukti audit asli terdahulu dikekalkan; persekitaran berpinkan baharu dipulihkan dan lulus `pip check`                                  | Ketekalan kebergantungan bukan imbasan kerentanan; hasil terdahulu tidak memperakui setiap persekitaran akhir |
| Binaan sumber pilihan Inspector | Penggantian eksplisit Modul 10: audit akar, web dan pelancar mengembalikan sifar; penyegaran subprojek CLI berasingan gagal `429`/TLS | Keluaran sumber, penerbitan npm, CLI, GUI dan audit seluruh pepohon ialah dakwaan berasingan                           |
| CodeQL                          | Semakan PR Modul 03 lulus lima analisis bahasa; [`main` yang dijalankan pada `5fea3b7`][main-codeql] lulus kesemua enam (menambah Actions)   | Pelaksanaan yang diperhatikan bukan bukti konfigurasi seluruh repositori; tetapan default-setup **BELUM DISAHKAN**       |
| Rahsia                         | Imbasan akhir pepohon kerja yang disunting menemukan satu JWT makmal yang tidak berubah dan telah tamat tempoh; tiada kelayakan aktif yang disahkan; API tidak dapat diakses         | Bukan imbasan kesahan kelayakan langsung atau sejarah lengkap; tiada penggiliran atau penulisan semula sejarah                      |

Semakan CLI Inspector menggunakan komit sumber rasmi
`2069a1a4d8c777360621f4c90c04017012bd5fae`. Pelaksanaan versi `2.17.0` telah
dibuktikan daripada sumber tersebut. Kesetaraan penerbitan npm masih tidak tersedia.
Modul 10 mendokumenkan penggantian alat pilihan yang terhad dan boleh diulang serta
bukti GUI berasingan; hasil tersebut tidak memperakui pepohon CLI asal yang digunakan di tempat lain.

## CI, liputan kemas kini dan penghasilan semula

[PR #1281][pr1281] menambah pengesahan asli yang ditapis mengikut laluan, penemuan manifes,
hubungan kebergantungan suite kongsi dan liputan Dependabot. Ia telah digabungkan ke dalam
`main`.

### Bukti dihoskan semasa pada `main`

Pada `main` komit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, yang merangkumi semua
PR migrasi dan perjalanan pemula:

- Pelaksanaan [Pengesahan sampel][main-ci] (peristiwa push; [takrif
  aliran kerja](.github/workflows/samples-ci.yml)) **berjaya: 29 daripada 29 kerja
  lulus**. Ini terdiri daripada kerja pemilihan serta **28 unit pelaksanaan asli**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet dan 9 pip). Tiada yang dilangkau.
- Pelaksanaan [CodeQL][main-codeql] lulus kesemua **enam** kerja analisis: Rust,
  Actions, Python, JavaScript/TypeScript, Java/Kotlin dan C#. GitHub melaporkan
  peristiwanya sebagai `dynamic`; konfigurasi default-setup yang berkuat kuasa masih
  **BELUM DISAHKAN** (lihat [jadual tetapan](#historical-security-alert-snapshot-and-local-applicability)).
- Pelaksanaan semula setempat pada komit yang sama lulus **50** regresi infrastruktur
  (syot kilat terdahulu di bawah merekodkan 49). Laporan pemilihan penuh sekali lagi
  menemukan **71** entri ekosistem/direktori yang meliputi **99** fail manifes
  dan kunci yang dijejaki, **28** unit boleh laksana dan **43** ahli yang diliputi
  oleh suite kongsi.

PR perjalanan pemula yang kemudian kebanyakannya berupa dokumentasi, tetapi empat daripadanya
(#1323, #1325, #1329 dan #1332) juga mengubah notebook, kod atau ujian, dan
PR #1332 mengubah pendaftaran sampel. Perubahan tersebut berlaku selepas bukti prapenggabungan
penjejak modul; pelaksanaan dihoskan yang berjaya pada `main` meliputinya.
Pelaksanaan itu tidak membuktikan akses penyedia langsung, tingkah laku alat grafik atau
teknologi bantuan, privasi fail token Windows, atau setiap contoh
dokumentasi sebaris.
Modul 00, 01 dan 12 tidak mempunyai unit pelaksanaan dihoskan; buktinya ialah
semakan setempat dan sebaris terdahulu yang direkodkan di atas, bukan matriks dihoskan.

### Bukti prapenggabungan bersejarah

Pada syot kilat sumber bersepadu terdahulu (`a76d99d1…`):

- **77** calon audit asal mengekalkan pengelasan eksplisit.
- **71** entri ekosistem/direktori yang ditemukan meliputi **99** fail manifes
  dan kunci yang dijejaki.
- **28** unit pelaksanaan asli meliputi dirinya sendiri dan **43** ahli suite
  kongsi; tiada satu pun daripada 71 entri itu dibuang secara senyap.
- **49** regresi infrastruktur lulus, termasuk liputan Dependabot-YAML
  sebenar, penghalaan klien kendiri/penomboran halaman/pembantu dan laluan solution
  yang dijejaki.
- Inventori statik yang dijana semula menemukan **72** pengisytiharan kebergantungan dan
  menghuraikan **96** fail Python. Penghuraian sintaks bukan pelaksanaan program.

Kiraan ini menggunakan penyebut eksplisit yang berbeza. Suite kongsi tidak diulang
bagi setiap projek pengeluaran. Tidak semua contoh Markdown sebaris dilaksanakan oleh
aliran kerja; bukti empat bahasa Modul 01 yang berasingan tidak boleh
dianggap sebagai liputan matriks dihoskan.

Tatasusunan argumen pemasangan/binaan/ujian yang tepat bagi setiap unit diselenggara dalam
[pendaftaran sampel](../../.github/samples.json) dan dijelaskan dalam
[dokumentasi runner](.github/scripts/README.md). Perintah yang tiada, kod keluar
bukan sifar dan penemuan ujian kosong menyebabkan kegagalan dan bukannya dilangkau.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

Perintah di atas menghasilkan laporan pemilihan setempat; jangan komit log yang dijana
atau eksport yang disahkan. Pengkompilasian sintaks Python bukan binaan pakej,
dan pemilih yang berjaya bukan matriks aplikasi yang berjaya.

Pelaksanaan [integrasi pertama][initial-ci] gagal akibat laluan solution Modul 04 yang tidak betul
dan manifes Modul 08/10 terdahulu yang tiada. Manifes tersebut dibekalkan oleh
migrasi masing-masing. Pelaksanaan kedua mengesahkan kecacatan laluan solution. Ia
dibetulkan dalam PR #1281, dengan regresi yang gagal sebelum pembetulan. Pelaksanaan
kedua lulus 28 kerja yang lain, termasuk pengganti Modul 08/10.
Pelaksanaan [sumber gabungan yang dibetulkan][final-ci] mengesahkan semakan prapenggabungan
`a76d99d1…`: **BERJAYA, 29 daripada 29 kerja lulus**. Ini terdiri daripada kerja penemuan
dan infrastruktur serta semua **28 unit pelaksanaan asli**. Tiada kerja yang
tertunda, dibatalkan, gagal atau dilangkau apabila hasil akhir dibaca. Langkauan
kes ujian yang didokumenkan, seperti kes pangkalan data langsung, masih terpakai; kerja yang berjaya
tidak membuktikan liputan integrasi langsung atau setiap contoh dokumentasi sebaris.

### Sejarah integrasi

PR modul disediakan sebagai tindanan asli dan PR bebas, kemudian digabungkan
ke dalam `main` pada 3 Disember 2026. Urutan semakan terdahulu dikekalkan sebagai
rujukan:

- Tindanan asli **1287**: [#1278][pr1278] kemudian [#1284][pr1284].
- Tindanan asli **1299**: [#1279][pr1279], [#1289][pr1289], kemudian [#1301][pr1301];
  Suite .NET Modul 04 menggunakan pembantu Modul 03.
- Tindanan asli **1300**: [#1277][pr1277] kemudian [#1290][pr1290].
- PR modul yang selebihnya adalah bebas. Kemas kini dokumen sejarah akar
  terdapat dalam [#1280][pr1280]; laporan ini dan infrastruktur CI terdapat dalam
  [#1281][pr1281].

Asas tindanan/urutan/kepala/pengawal barisan diperiksa sebelum pendaftaran dan
pascasyarat tepat disahkan selepas itu. Pendaftaran tindanan **tidak** dengan sendirinya menggabungkan
PR, mendayakan auto-merge, menolak amaran, membuat rebase pada cabang pemilik lain, atau mengubah
tetapan. Penggabungan seterusnya direkodkan dalam sejarah PR.

## Dokumentasi dan baki kerja pengendali

Rujukan setempat yang disahkan tiada dan destinasi yang telah ditamatkan pada asalnya
telah dibaiki atau dialih keluar melalui PR modul masing-masing. Pautan pengganti telah
Destinasi bersyarat yang aksesnya terhad/kekal
secara jelas belum disahkan. Bukti lint berskop bukan dakwaan bahawa seluruh repositori bersih
daripada isu: dapatan pemformatan yang dikekalkan, terutamanya baris panjang dalam Modul 01/02/04 dan
sesetengah bahan lanjutan, dinyatakan dalam PR individu. Pemeriksaan pautan Markdown sebelum penggabungan menyelesaikan
rujukan setempat **818** dalam **174
dokumen**. Daripada **sasaran luaran**, **441** 449 berjaya; lapan kekal
belum disahkan kerana respons bersyarat yang ditolak/, tamat masa rangkaian atau dua
halaman navigasi sosial GitHub yang memulangkan HTTP 404 kepada pengguna tanpa nama. Sauh, HTML mentah,
URL masa jalan dan tingkah laku UI selepas log masuk tidak diperakui. Pemeriksaan berasingan setempat sahaja
terhadap dokumen bahasa Inggeris semasa penyegaran ini (di luar `translations/` dan
`translated_images/`) menemui **rujukan fail setempat** 1,520 **dokumen**
175 dan tiada sasaran yang benar-benar hilang; satu-satunya item yang ditandai ialah positif palsu pagar kod
dalam `03-GettingStarted/10-advanced/README.md`. Ia menggunakan kaedah pengiraan yang berbeza
daripada angka sejarah di atas, jadi kedua-dua set itu tidak
boleh dibandingkan, dan pautan luaran tidak diperiksa semula, yang kekal **BELUM DISAHKAN**
untuk keadaan selepas penggabungan.

Setiap sumber Markdown bahasa Inggeris yang diubah memerlukan terjemahan semula selepas semakan. Setiap
PR modul dan perjalanan pemula menyenaraikan laluan sumbernya yang tepat; PR
akhir yang terhad `retranslation-paths.json` menyediakan gabungan untuk PR migrasi. Penyegaran ini
juga mengubah `README.md`, `changelog.md` dan `REMEDIATION_REPORT.md`.
Jangan edit terjemahan yang dijana secara manual. Pada `main` komit `5fea3b7`, tiada komit
telah menyentuhnya `translations/` sejak 2 Disember 2026, jadi salinan terjemahan ketinggalan
daripada perubahan bahasa Inggeris yang telah digabungkan. Hanya `samples-ci.yml` dijejak di bawah
`.github/workflows/`; aliran kerja terjemahan yang `AGENTS.md` merujuk kepada
tiada dalam checkout ini. Penyelenggara mesti mengesahkan proses Co-op Translator yang diselenggara, bukannya menganggap penjanaan semula telah dijalankan.
Tindakan yang masih berbaki memerlukan penyelenggara yang diberi kuasa atau persekitaran yang diluluskan:

Kini setelah PR digabungkan, jalankan semula semua eksport amaran berpaginasi dan imbasan nasihat asli yang terkini,

1. kemudian bandingkannya dengan petikan sejarah di atas.
   Jangan anggap tampalan yang telah digabungkan bermakna amaran telah ditutup. Selaraskan tiga
   rekod lapuk garis dasar sebelum sebarang penolakan.
   Sahkan pengimbasan rahsia, perlindungan push, tetapan kemas kini keselamatan dan
2. liputan CodeQL yang berkesan. Ikuti MSRC untuk pelaporan sensitif.
   Lengkapkan pemeriksaan langsung bagi issuer
3. PKCE/CIMD, pangkalan data/RLS, model, awan/proksi, UI dan/pelaksanaan dengan sumber dan kelayakan yang diluluskan. Jangan anggap mock
   atau lekapan gelung balik sebagai integrasi tersebut.
   Periksa batasan SDK huluan dan bukti pengimbas yang disekat, serta sahkan
4. suit pematuhan penuh sebelum membuat dakwaan pematuhan penuh.
   Jana semula terjemahan melalui proses yang diselenggara dan pastikan proses itu
5. telah dijalankan, kerana perubahan bahasa Inggeris yang digabungkan belum tercermin.
   Kesimpulannya

**perubahan migrasi dan perjalanan pemula telah digabungkan ke dalam:** . Pada
`main`, pengesahan Sample yang dihoskan berjaya dengan `5fea3b7`29 daripada 29 tugas (dan CodeQL) enam daripada enam analisis
(dijalankan dengan jayanya, contoh pengajaran pihak pertama kini mempunyai) pengganti luar talian yang berfungsi, dan jurang yang masih ada telah direkodkan. Keadaan semasa
tab Security tidak disemak semula untuk laporan ini: 182 amaran terbuka
dalam petikan sejarah mendahului penggabungan dan bukan jumlah semasa.
Pengesahan pelaksanaan, pengimbas dan protokol yang lengkap
belum **ditetapkan**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->