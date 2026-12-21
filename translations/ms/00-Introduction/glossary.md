# Glosari MCP

Gunakan glosari ini apabila anda tidak biasa dengan sesuatu istilah, kemudian kembali ke
[panduan pembelajaran](../study_guide.md) atau [pengenalan](./README.md).
Takrif menerangkan MCP, bukannya antara muka mana-mana aplikasi hos tertentu.
Tiga entri terakhir menamakan produk Microsoft Foundry dan corak kursus.

Pengajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Rujukan protokol di bawah disemak pada 3 Disember 2026.

## Cari istilah

[MCP](#model-context-protocol-mcp), [Hos](#host), [Klien](#client),
[Pelayan](#server), [LLM](#large-language-model-llm), [Ejen](#agent),
[Alat](#tool), [Sumber](#resource), [Prompt](#prompt),
[Konteks](#context), [Pengangkutan](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Skema](#schema), [SDK](#software-development-kit-sdk),
[Penemuan](#discovery), [Keupayaan](#capability),
[Metadata permintaan](#request-metadata), [Jenis hasil](#result-type),
[Tanpa keadaan](#stateless), [Elicitation](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Sambungan](#extension),
[Tugas](#task), [Pengesahan](#authentication),
[Keizinan](#authorization), [OAuth](#oauth), [Token](#access-token),
[Skop](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Suntikan prompt](#prompt-injection), [Anotasi alat](#tool-annotation),
[Penomboran halaman](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Pembenaman](#embedding), [Roots](#roots), [Pensampelan](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Jambatan MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Protokol terbuka untuk bertukar konteks dan menggunakan keupayaan antara
aplikasi dan pelayan. MCP menyeragamkan sempadan klien/pelayan, bukannya
API yang digunakan untuk memanggil model. Mulakan dengan [pengenalan](./README.md).

## Hos

Aplikasi yang menyelaraskan antara muka pengguna, akses model, keizinan,
dan klien MCP. Contohnya, editor boleh menjadi hos. Hos menentukan sama ada
panggilan alat yang dicadangkan model hendak dihantar; model itu sendiri bukan klien MCP.

## Klien

Komponen protokol yang dicipta oleh hos untuk berkomunikasi dengan satu pelayan MCP.
Hos boleh mengurus beberapa klien, setiap satunya dikaitkan dengan pelayan yang berbeza.
Ketahui perbezaannya dalam [konsep teras](../01-CoreConcepts/README.md).

## Pelayan

Proses setempat atau perkhidmatan jauh yang mendedahkan keupayaan MCP seperti alat,
sumber dan prompt. Pelayan kalkulator boleh menawarkan `add` alat tanpa
menjalankan LLM. Cuba [pelayan pertama](../03-GettingStarted/01-first-server/README.md).

## Model bahasa besar (LLM)

Model yang memproses dan menjana bahasa. Aplikasi boleh memberikan penerangan alat kepada LLM
dan memintanya mencadangkan panggilan. Aplikasi tetap mengawal
pelaksanaan dan hasil yang dikongsi dengan model.

## Ejen

Aliran kerja aplikasi yang menggunakan model untuk membantu memilih tindakan demi mencapai matlamat.
Ejen mungkin menggunakan alat MCP, tetapi MCP tidak mentakrifkan gelung perancangannya atau
memberikannya kebenaran secara automatik untuk bertindak.

## Alat

Operasi bernama yang boleh dipanggil oleh klien dengan argumen berstruktur, seperti
`add(a, b)` atau carian dokumen. Alat boleh mempunyai kesan sampingan. Skema input
menerangkan argumen yang sah; ia tidak memberikan keizinan untuk melaksanakannya.

## Sumber

Data yang didedahkan oleh pelayan melalui URI, seperti dokumen atau skema pangkalan data.
Templat sumber menerangkan sekumpulan URI dengan parameter. Mengetahui URI
sumber tidak memberikan akses kepada kandungannya.

## Prompt

Dalam penggunaan AI biasa, input atau arahan yang diberikan kepada model. Satu **prompt MCP**
ialah templat mesej boleh guna semula yang disediakan pelayan dan boleh diperoleh oleh klien,
secara pilihan bersama argumen. Mendapatkan prompt tidak dengan sendirinya memanggil model.
Bandingkan [alat, sumber dan prompt](../04-PracticalImplementation/README.md).

## Konteks

Maklumat yang diberikan untuk membantu model atau aplikasi melaksanakan tugas, seperti
petikan dokumen atau hasil alat. Konteks tidak semestinya boleh dipercayai dan
tidak mengatasi keizinan. Terokai
[konteks eksplisit](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Pengangkutan

Mekanisme yang membawa mesej protokol. MCP mentakrifkan pengikatan stdio dan Streamable
HTTP; kedua-duanya membawa semantik mesej teras yang sama. Lihat gambaran keseluruhan
[pengangkutan rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Input standard dan output standard, digunakan untuk bertukar mesej dengan
subproses yang dilancarkan klien. Hantar log diagnostik ke ralat standard (`stderr`),
bukan output standard protokol (`stdout`). Cuba
[pengajaran stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Pengangkutan HTTP standard untuk MCP. Setiap mesej ialah POST HTTP ke titik akhir MCP;
respons boleh berupa JSON atau strim SSE khusus permintaan. Ia tidak
memerlukan sesi protokol MCP. Cuba
[penstriman HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Peristiwa dihantar pelayan (SSE)

Format respons HTTP untuk menstrim peristiwa daripada pelayan. Streamable HTTP
boleh menggunakan pembingkaian SSE; ini tidak sama dengan pengangkutan HTTP+SSE yang telah ditamatkan.
Respons SSE tidak membuktikan bahawa model sedang menstrim teks yang dijana.

## JSON-RPC

Format mesej berstruktur untuk permintaan, respons, ralat dan pemberitahuan.
MCP menggunakan JSON-RPC 2.0. Permintaan mempunyai ID supaya responsnya boleh dipadankan;
pemberitahuan tidak meminta respons.

## Skema

Penerangan struktur data yang boleh dibaca mesin. Skema input alat menggunakan
JSON Schema untuk menerangkan argumen seperti sifat wajib dan jenis nombor.
Pengesahan menyemak bentuk, bukannya sama ada operasi dibenarkan.

## Kit pembangunan perisian (SDK)

Pustaka dan alat sokongan untuk melaksanakan klien atau pelayan dalam sesuatu
bahasa pengaturcaraan. Versi pakej SDK dan semakan spesifikasi MCP
ialah pengecam yang berbeza. Semak kebergantungan sampel dan semakan protokol yang disokong
secara berasingan dalam [Bermula](../03-GettingStarted/README.md).

## Penemuan

Mencari versi dan keupayaan yang diiklankan oleh pelayan melalui
`server/discover`. Penemuan bukan pengesahan, dan sokongan yang diiklankan bukan
keizinan untuk menggunakan alat. Lihat
[penemuan pelayan](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Keupayaan

Pengisytiharan bahawa klien atau pelayan menyokong sesuatu ciri. Klien menyertakan keupayaannya
dalam setiap permintaan; pelayan mengiklankan keupayaannya melalui penemuan.
Ciri pilihan memerlukan sokongan yang berkenaan pada kedua-dua pihak.
Lihat [seni bina rasmi](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadata permintaan

Maklumat protokol yang dibawa dalam medan `_meta` permintaan, termasuk
versi dan keupayaan klien. Streamable HTTP turut mencerminkan medan terpilih
dalam pengepala. Metadata bukan bukti identiti pemanggil.

## Jenis hasil

Medan `resultType` yang mengenal pasti jenis hasil protokol yang berjaya,
seperti `complete` atau `input_required`. Ralat JSON-RPC ialah ralat berasingan
respons, bukannya hasil yang berjaya. Ketahui lebih lanjut dalam
[pengajaran ciri protokol](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Tanpa keadaan

Setiap permintaan protokol berdikari dan tidak bergantung pada jabat tangan permulaan atau sesi protokol terdahulu.
Aplikasi masih boleh mengurus keadaan secara eksplisit, contohnya melalui pemegang yang dibenarkan.
Tanpa keadaan tidak
bermakna setiap operasi boleh diulang atau selamat untuk dicuba semula.

## Elicitation

Cara untuk pelayan meminta input pengguna tambahan sebagai sebahagian daripada respons.
Hos memaparkan permintaan dan mengumpulkan input yang diluluskan. Dalam
protokol semasa, ini menggunakan corak MRTR, bukannya panggilan balik pelayan tanpa diminta.

## Permintaan berbilang perjalanan pergi balik (MRTR)

Corak yang membolehkan pelayan memulangkan `input_required`, klien mendapatkan
input yang diminta, kemudian klien mencuba semula operasi dengan respons input
dan keadaan permintaan legap. Permintaan baharu itu tetap perlu dibenarkan.
Lihat [takrif MRTR rasmi](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Sambungan

Penambahan pilihan kepada MCP yang memerlukan sokongan keupayaan secara eksplisit.
Sambungan tidak tersedia secara automatik dalam setiap hos atau pelayan.
Contohnya termasuk Tasks dan MCP Apps; lihat
[gambaran keseluruhan spesifikasi](https://modelcontextprotocol.io/specification/2026-07-28).

## Tugas

Dalam sambungan Tasks pilihan, operasi yang berjalan lama diwakili oleh
pemegang yang boleh digunakan klien untuk menyemak kemajuan dan mendapatkan hasil.
Ini tidak sama dengan panggilan alat biasa atau latihan kurikulum.
Baca [konsep teras](../01-CoreConcepts/README.md) sebelum menggunakan sambungan ini.

## Pengesahan

Menentukan siapa atau apa yang membuat permintaan. Contohnya, mengesahkan kelayakan
boleh menentukan identiti pemanggil. Ini berbeza daripada menentukan operasi
tertentu yang boleh dilakukan oleh identiti tersebut.

## Keizinan

Menentukan perkara yang boleh diakses atau dilakukan oleh pemanggil yang telah disahkan. Gunakan pada setiap
operasi dan sumber yang diminta, bukan hanya pada masa sambungan.
Mulakan dengan [keselamatan MCP](../02-Security/README.md).

## OAuth

Rangka kerja untuk akses terdelegasi menggunakan token akses. Dalam aliran
keizinan HTTP MCP, pelayan MCP ialah pelayan sumber yang dilindungi dan klien MCP
mendapatkan token daripada pelayan keizinan. OAuth sahaja bukan protokol
log masuk pengguna; OpenID Connect menambah lapisan identiti.
Lihat [keizinan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [latihan OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Token akses

Kelayakan yang dikemukakan kepada perkhidmatan terlindung. Pelayan mesti mengesahkan
token, termasuk pengeluar, khalayak yang dimaksudkan, tempoh luput dan
keizinan yang berkenaan. Jangan sekali-kali log token atau majukan token yang ditujukan untuk satu perkhidmatan kepada
perkhidmatan lain sebagai jalan pintas.

## Skop

Keizinan bernama yang diminta atau diberikan melalui aliran keizinan.
Skop mengehadkan akses; ia tidak menggantikan pemeriksaan terhadap data atau
operasi tertentu. Minta hanya keizinan yang diperlukan.

## Kunci bukti untuk pertukaran kod (PKCE)

Perlindungan OAuth yang mengikat pertukaran kod keizinan pada rahsia yang dijana oleh
klien dan dipanggil pengesah kod. Permintaan keizinan menghantar
cabaran terbitan; permintaan token membuktikan pengetahuan tentang pengesah tersebut.
Keizinan MCP menggunakan kaedah cabaran S256.

## Token Web JSON (JWT)

Format untuk mewakili tuntutan, yang sering digunakan bagi token akses. JWT bertandatangan
tidak boleh dipercayai hanya kerana ia boleh dinyahkod: sahkan tandatangannya, pengeluar,
khalayak, tempoh luput dan keizinan yang berkenaan sebelum menerimanya.
Lihat [pengesahan ringkas](../03-GettingStarted/11-simple-auth/README.md).

## Dokumen Metadata ID Klien (CIMD)

Dokumen metadata klien OAuth yang diambil menggunakan URL HTTPS sebagai ID klien.
Pelayan keizinan mengesahkan dokumen dan lokasi ubah hala yang didaftarkan.
Dokumen itu menerangkan klien; ia tidak memberikan akses kepada data.
Lihat [keizinan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Pendaftaran Klien Dinamik (DCR)

Mekanisme OAuth untuk mendaftarkan klien secara berprogram. DCR telah ditamatkan
dalam MCP 2026-07-28; integrasi baharu patut menggunakan Dokumen Metadata ID Klien
atau prapendaftaran, mengikut kesesuaian. Sampel
[perbandingan](../02-Security/samples/cimd-dcr-auth/README.md)
mengekalkan laluan legasi untuk pembelajaran, bukan sebagai laluan lalai bagi kerja baharu.

## Suntikan prompt

Kandungan tidak dipercayai yang cuba mengalihkan model atau aplikasi daripada
arahan yang dimaksudkan. Halaman yang diperoleh atau hasil alat boleh mengandungi
kandungan sedemikian. Anggap teks luaran sebagai data dan kuatkuasakan keizinan di luar model.
Terokai [kawalan keselamatan](../02-Security/mcp-security-controls.md).

## Anotasi alat

Petunjuk metadata tentang alat, seperti `readOnlyHint`, `destructiveHint`, atau
`idempotentHint`. Petunjuk membantu klien menerangkan atau mengendalikan panggilan; ia bukan
penguatkuasaan keselamatan atau bukti bahawa sesuatu alat selamat.

## Penomboran halaman

Memulangkan sebahagian senarai yang terhad bersama kursor untuk halaman seterusnya.
Ia mengehadkan saiz respons dan membolehkan klien mendapatkan selebihnya dengan sengaja.
Cuba penomboran halaman [penomboran halaman](../04-PracticalImplementation/pagination/README.md).

## Penjanaan diperkukuh pengambilan (RAG)

Corak aplikasi yang mendapatkan maklumat berkaitan dan membekalkannya kepada
model sebelum menjana jawapan. MCP boleh mendedahkan alat atau data untuk pengambilan,
tetapi MCP tidak mentakrifkan atau menjamin kualiti saluran paip RAG.
Terokai [makmal pangkalan data dan RAG](../11-MCPServerHandsOnLabs/README.md).

## Pembenaman

Perwakilan berangka bagi kandungan yang digunakan untuk operasi seperti carian
keserupaan. Keserupaan bukan bukti ketepatan atau kebenaran untuk mengakses hasil.
Cuba [carian semantik](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Ciri MCP yang sudah ditamatkan penggunaannya untuk menerangkan lokasi sistem fail yang berkaitan.
Roots bersifat maklumat, bukannya sempadan kawalan akses. Untuk kerja baharu, hantarkan
laluan yang diluluskan melalui argumen alat, URI sumber atau konfigurasi pelayan,
dan kuatkuasakan akses secara berasingan.

## Pensampelan

Ciri MCP yang sudah ditamatkan penggunaannya, yang membolehkan pelayan meminta penjanaan model
daripada klien. Ini tidak bermakna penjanaan model biasa sudah ditamatkan penggunaannya.
Untuk penyepaduan baharu di bahagian pelayan, gunakan API penyedia model yang dibenarkan secara jelas;
lihat [penjanaan terus oleh penyedia](../05-AdvancedTopics/mcp-sampling/README.md).
Daftar [rasmi penamatan penggunaan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
membezakan ciri yang ditamatkan penggunaannya daripada ciri yang telah dialih keluar.

## Foundry Toolkit

Microsoft Foundry Toolkit untuk Visual Studio Code: sambungan untuk membina
dan menguji ejen, model dan pelayan MCP dalam editor anda. Ia ialah alat
pembangunan, bukan titik akhir MCP, walaupun ia boleh menjana kod permulaan
untuk [Foundry Toolbox](#foundry-toolbox). Ia bukan [jambatan MCP](#mcp-bridge).
Cuba [pelajaran Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
atau baca [gambaran keseluruhan Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Titik akhir MCP terurus dalam projek Microsoft Foundry. Ia menyediakan ejen satu
titik akhir untuk banyak alat, seperti pelayan MCP, OpenAPI, A2A dan carian web,
serta memerlukan sumber Azure yang (berbayar). Alat yang ditandakan sebagai `require_approval=always`
tidak menyekat `tools/call`; kod ejen perlu meminta kebenaran pengguna terlebih dahulu.
Keserasian dengan MCP 2026-07-28 belum diuji
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Bandingkan [Foundry Toolkit](#foundry-toolkit) dengan [jambatan MCP](#mcp-bridge), atau
baca [gambaran keseluruhan Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Jambatan MCP

Dalam kursus ini, kod hos menawarkan alat pelayan MCP kepada ejen Foundry
sebagai alat fungsi. Hos menyemak senarai yang dibenarkan, meminta anda meluluskan setiap
panggilan, menjalankannya dengan klien MCP dan memulangkan hasilnya. Ini ialah corak
kursus, bukannya produk Microsoft, dan berbeza daripada
[Foundry Toolbox](#foundry-toolbox) dan [Foundry Toolkit](#foundry-toolkit).
Lihat [pelajaran 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
dan [panggilan fungsi Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Teruskan pembelajaran

Kembali ke [laluan pembelajaran lima peringkat](../study_guide.md#five-stage-learning-path)
atau [konsep teras](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->