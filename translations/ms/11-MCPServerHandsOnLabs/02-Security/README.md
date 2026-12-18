# Keselamatan dan berbilang penyewa

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Baca [keperluan kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [amalan terbaik keselamatan](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
bersama-sama dengan [aplikasi yang boleh dijalankan](../solution/README.md).
Peruntukkan 45–90 minit, tidak termasuk persediaan dan muat turun. Baca
[makmal seni bina](../01-Architecture/README.md) dahulu; semakan pengasingan langsung
juga memerlukan pangkalan data khusus daripada [makmal 04](../04-Database/README.md).

## Objektif pembelajaran

- Laksanakan dan sahkan RLS untuk pengasingan data berbilang penyewa.
- Reka bentuk pengesahan dan kebenaran dengan Microsoft Entra ID.
- Konfigurasikan pengelogan audit dengan perlindungan data yang sewajarnya.
- Gunakan pertahanan berlapis merentas aplikasi dan pangkalan data.
- Sahkan kawalan melalui ujian sistematik.
- Pantau peristiwa keselamatan dan tetapkan prosedur tindak balas.

## Tetapkan sempadan kepercayaan

Aplikasi yang disediakan ialah **stdio sahaja**. Operator setempat yang dipercayai membekalkan
`DATABASE_URL` dan `ALLOWED_STORES`. Argumen alat, respons pencetusan,
metadata klien dan teks produk yang diperoleh tidak dipercayai. Tiada satu pun daripadanya boleh menambahkan kedai
ke senarai yang dibenarkan bagi prinsipal. Gunakan proses berasingan dan kelayakan pangkalan data yang
dihadkan untuk setiap sempadan keselamatan setempat.

`Principal.authorize` berjalan untuk setiap operasi alat sebelum capaian/pembekal
MRTR hanya mendapatkan pilihan kedai yang tiada; ia tidak pernah memberikan akses.
Pemanggil boleh menghantar respons pencetusan sewenang-wenangnya, maka kebenaran dijalankan
sekali lagi selepas pemilihan. Tiada panggilan alat terdahulu, respons penemuan, sambungan,
atau keadaan sambungan legap yang menjadi bukti identiti.

## Lapiskan kawalan pangkalan data

Semak [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) dan
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Gunakan log masuk masa jalan bukan pemilik dan bukan pengguna super yang mewarisi `mcp_reader`,
   tidak mempunyai `BYPASSRLS`, serta tidak mempunyai keistimewaan menulis atau mencipta skema.
1. Dayakan dan kuatkuasakan RLS pada setiap jadual milik penyewa, termasuk embeddings
   dan baris item. Kunci asing komposit merangkumi kunci penyewa.
1. Gunakan dasar SELECT dengan tetapan kedai yang tiada/gagal secara tertutup.
1. Buka transaksi baca sahaja sebelum menetapkan konteks dengan
   `set_config('app.store_id', $1, true)`.
1. Ikat setiap nilai pertanyaan. Dedahkan operasi bernama, bukan SQL pemanggil atau pengecam jadual dan
   lajur yang/sewenang-wenangnya.
1. Hadkan julat tarikh, bilangan hasil, saiz pool dan masa pelaksanaan.

Tetapan PostgreSQL tersuai **bukan mekanisme pengesahan**. Mana-mana pemegang
log masuk pangkalan data mungkin boleh menetapkannya. Aplikasi mesti merahsiakan
kelayakan pangkalan datanya, menolak kedai yang tidak dibenarkan dan tidak mendedahkan laluan
SQL sewenang-wenangnya. Untuk perlindungan lebih kukuh terhadap aplikasi yang terjejas, gunakan
kelayakan penyewa berasingan/pangkalan data atau pemetaan identiti yang dikuatkuasakan oleh pangkalan data.

`FORCE ROW LEVEL SECURITY` tidak mengehadkan pengguna super atau `BYPASSRLS` peranan.
Peruntukan dan pengingesan menggunakan kuasa operator yang berasingan. Jangan sekali-kali meletakkan
kelayakan tersebut dalam konfigurasi hos MCP. Contoh ini hanya membaca nama pelanggan sintetik;
penambahan PII memerlukan semakan pengelasan dan pengekalan data.

## Reka bentuk sempadan kebenaran HTTP jauh

Prinsipal setempat tidak mencukupi untuk Azure Container Apps atau pelayan HTTP kongsi
OAuth mewakilkan akses menggunakan token; **penerbit** mencipta token dan
medan **audience** mengenal pasti penerima yang dimaksudkan. Proof Key for Code
Exchange (PKCE) mengikat kod kebenaran kepada klien yang memintanya.
Pemalsuan permintaan merentas laman (CSRF) memperdaya pelayar supaya membuat permintaan yang tidak diingini;
pemalsuan permintaan sebelah pelayan (SSRF) memperdaya pelayan supaya mengambil destinasi yang tidak diingini. Pengikatan semula DNS menukar hasil resolusi nama untuk menghalakan
permintaan ke alamat yang tidak dimaksudkan. Transport Layer Security
TLS (melindungi) trafik rangkaian. Lengkapkan kawalan ini sebelum mendedahkan titik akhir:
trafik rangkaian. Lengkapkan kawalan ini sebelum mendedahkan titik akhir:

| Bidang | Reka bentuk yang diperlukan |
| --- | --- |
| Penemuan sumber terlindung | Terbitkan metadata RFC 9728 dan cabaran `WWW-Authenticate` yang berguna; klien menemui metadata pelayan kebenaran yang dipercayai melalui penemuan RFC 8414 atau OpenID Connect. |
| Aliran kod kebenaran | Gunakan OAuth 2.1, PKCE dengan S256, padanan URI ubah hala yang tepat, perlindungan CSRF dan keadaan sekali guna yang berjangka hayat pendek. |
| Penunjuk sumber | Sertakan RFC 8707 `resource` dalam permintaan kebenaran dan token, dengan mengenal pasti URI kanonik pelayan MCP. |
| Pengesahan token | Pada setiap permintaan, sahkan tandatangan/algoritma, penerbit dipercayai, audience pelayan MCP, tamat tempoh/masa belum sah, dan skop khusus operasi; petakan identiti yang disahkan kepada kedai di sebelah pelayan. |
| Pengesahan respons penerbit | Rekodkan penerbit jangkaan yang disahkan bersama permintaan PKCE. Bandingkan sebarang nilai yang hadir `iss` dengan tepat, termasuk pada respons ralat, sebelum menghantar kod kepada titik akhir token. Tolak nilai yang tiada `iss` jika metadata mengiklankan `authorization_response_iss_parameter_supported=true`; jika tidak diiklankan dan tiada, spesifikasi membenarkan proses diteruskan. Jangan normalkan rentetan penerbit. |
| Pendaftaran klien | Utamakan Dokumen Metadata ID Klien (CIMD) atau prapendaftaran, mengikut sokongan yang tersedia. Pendaftaran Klien Dinamik telah ditamatkan dan bukan pilihan lalai contoh baharu ini. Anggap metadata yang diambil sebagai tidak dipercayai dan lindungi daripada SSRF serta pengikatan semula DNS. |
| Kelayakan hiliran | Jangan sekali-kali meneruskan token akses MCP klien ke PostgreSQL atau Foundry. Dapatkan token hiliran berasingan dengan skop yang sewajarnya/kelayakan. |
| Sempadan rangkaian | Gunakan TLS, sahkan Host dan Origin berdasarkan senarai yang dibenarkan secara jelas, tolak origin yang tidak sah, lindungi resolusi DNS dan kekalkan pendengar setempat pada loopback. Origin yang tiada bukan pengesahan. |
| Persetujuan dan skop | Minta keistimewaan minimum dan tingkatkan hanya untuk operasi semasa. Proksi memerlukan persetujuan pengguna bagi setiap klien sebelum kebenaran pihak ketiga. |

Gunakan sokongan Streamable HTTP tanpa keadaan dan protokol semasa dalam SDK, serta
klien protokol semasa. Permintaan HTTP mentah memerlukan pengepala penghalaan yang sepadan (`Mcp-Method`,
serta `Mcp-Name` untuk operasi bernama), metadata versi dan Authorization pada
setiap permintaan. Jangan perkenalkan semula jabat tangan, ID sesi, titik akhir SSE legasi,
atau tetapan `logging/setLevel` berterusan.

Pelajaran ini menerangkan sempadan jauh; aplikasi ini tidak menyertakan pengesah token
atau titik akhir awan. Uji kesalingoperasian pelayan kebenaran, get laluan dan Entra
dalam penggunaan sebenar, termasuk ujian negatif.

## Audit dan sahkan

Simpan peristiwa audit operator bagi penolakan kebenaran, hasil alat, tempoh
dan pengecam korelasi yang tidak sensitif. Hadkan akses dan tempoh penyimpanan.
Jangan log token bearer, rentetan sambungan, argumen penuh, embeddings produk
atau data pelanggan. Mesej log ialah bukti untuk penyiasatan,
bukan bukti bahawa akses telah ditolak oleh PostgreSQL.

Jalankan [ujian luar talian](../solution/README.md#run-without-external-services)
untuk kedai yang ditolak dan pembatalan MRTR. Jalankan
[ujian pangkalan data langsung](../solution/README.md#verify-real-postgresql-isolation)
untuk RLS sebenar, penggunaan semula pool, rollback dan keistimewaan baca sahaja. Mock hanya menguji
kontrak aplikasi; ujian penghuraian SQL hanya menguji sintaks.

## Uji

Cipta jadual ancaman yang merangkumi pemanggil alat yang tidak dipercayai, hos yang terjejas, penerangan produk berniat jahat,
kelayakan pangkalan data yang bocor dan peranan operator yang tersilap.
Bagi setiap satunya, kenal pasti pencegahan, pengesanan, risiko baki dan pemilik.

Bagi kebenaran jauh, tambahkan rancangan ujian negatif untuk audience yang salah, token tamat tempoh, penerbit yang salah,
token yang hadir tetapi tidak sepadan `iss`, Origin tidak dipercayai yang tiada `iss`,
akses kedai yang dibatalkan dan penggunaan semula pemegang merentas penyewa. Rekodkan
kegagalan protokol HTTP/yang dijangka dan sahkan bahawa tiada panggilan hiliran berlaku.

Semak jadual ancaman anda: kelayakan pangkalan data masa jalan yang bocor ialah risiko baki
kerana tetapan pangkalan data sahaja tidak mengesahkan kedai. Panggilan alat yang ditolak
tidak sepatutnya sampai ke repositori atau pembekal.

Bagi insiden, hadkan akses, simpan bukti yang telah dinyahkenal pasti, batalkan
kelayakan/dan pemegang melalui proses yang diluluskan, sahkan sempadan penyewa,
dan ikuti [dasar keselamatan](../../SECURITY.md)repositori. Jangan terbitkan
butiran kerentanan yang belum didedahkan secara terbuka.

## Perkara yang dipelajari

Pengesahan menentukan siapa yang membuat panggilan; kebenaran mengehadkan operasi;
RLS menyediakan kawalan pangkalan data tambahan.
[Sebelumnya: seni bina](../01-Architecture/README.md) |
[Seterusnya: persediaan persekitaran](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->