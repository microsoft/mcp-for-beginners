# Konsep seni bina teras

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Ini ialah pelajaran seni bina untuk [aplikasi kongsi](../solution/README.md),
bukannya pelayan kendiri yang kedua.
Peruntukkan 45–90 minit, tidak termasuk persediaan dan muat turun. Baca
[pengenalan](../00-Introduction/README.md) dahulu; latihan luar talian
juga memerlukan [persediaan penyelesaian](../solution/README.md#run-without-external-services).

## Objektif pembelajaran

- Analisis lapisan protokol, perniagaan, data dan infrastruktur.
- Terangkan tanggungjawab setiap komponen.
- Reka bentuk skema hubungan berbilang penyewa.
- Laksanakan pengumpulan sambungan dan pengurusan jangka hayat sumber.
- Gunakan corak pengendalian ralat dan pengelogan.
- Nilai pertukaran reka bentuk seni bina.

## Ikuti graf kebergantungan

| Fail | Tanggungjawab | Baca untuk memahami |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, alat, pemeriksaan prinsipal, MRTR | Sempadan permintaan |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Tetapan, protokol repositori dan pembenam, penyesuai sebenar | Jangka hayat sumber dan SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Jadual runcit, kunci, RLS dan indeks | Integriti data |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Klien rasmi, penemuan dan panggilan eksplisit | Aliran protokol pada pihak hos |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Pengingesan pembenaman untuk operator sahaja | Pengasingan kuasa membaca dan menulis |

`create_server(repository, embedder, principal)` menggabungkan SDK rasmi dengan
kebergantungan luaran yang disuntik. Dalam persekitaran produksi, penyesuai sebenar dibina dalam
`dependencies`; ujian membina objek palsu dalam pakej ujian. Tiada pemboleh ubah persekitaran produksi yang
melumpuhkan keselamatan atau menggantikan pangkalan data dengan data palsu.

Semasa kitar hayat produksi, kumpulan sambungan dan klien HTTP dibuka sekali dan ditutup ketika
penutupan. Setiap operasi pangkalan data memperoleh sambungan dan transaksi tersendiri.
Jangan simpan sambungan yang telah diperoleh daripada kumpulan, pilihan kedai atau token pembawa pada
objek "pengguna semasa" global proses.

## Asingkan jangka hayat pengangkutan daripada kuasa

Permintaan MCP 2026-07-28 adalah serba lengkap. Penggunaan semula sambungan HTTP atau paip stdio
tidak mengesahkan operasi baharu. Prinsipal proses setempat ditetapkan oleh operator yang
dipercayai, manakala setiap panggilan alat membekalkan kedai dan parameter
pertanyaan.

Untuk operasi jauh berbilang pengguna, dapatkan prinsipal daripada token yang disahkan pada
**setiap permintaan HTTP**, kemudian gunakan prinsipal yang terhad kepada permintaan itu dalam sempadan perkhidmatan yang sama
. Jangan jadikannya `ALLOWED_STORES` dikawal oleh klien atau gunakan pengepala yang diteruskan
sebagai identiti tanpa kontrak get laluan yang dilindungi dan disahkan.

Pertanyaan terhad ini tidak memerlukan pemegang aplikasi merentas panggilan. Jika anda
menambah penomboran halaman atau tugas laporan, jadikan pemegang itu eksplisit, legap, berjangka pendek,
boleh dibatalkan dan terikat pada pemanggil yang disahkan, penyewa, operasi dan
argumen yang dinormalkan. Sahkan semula kebenaran bagi setiap carian. Pemegang bukanlah
kredensial pembawa atau kebenaran untuk menukar kedai.

## Reka bentuk lapisan pangkalan data

Setiap jadual milik penyewa merangkumi `store_id`. Kunci asing komposit menghalang
item baris dalam satu kedai daripada merujuk produk atau jualan milik kedai lain.
Pertanyaan menyertakan syarat kedai yang eksplisit **dan** menggunakan RLS sebagai pertahanan berlapis.

`PostgresRepository.connection` membuka `transaction(readonly=True)` dan membuat panggilan
`set_config('app.store_id', $1, true)`. Akhirnya, `true` menjadikan konteks
setempat untuk transaksi. Komit, gulung balik dan pembatalan semuanya mesti melepaskan
sambungan tanpa mengekalkan kedai pemanggil seterusnya.

Peranan masa jalan bukan pemilik jadual, pengguna super atau `BYPASSRLS` peranan. Ia hanya mempunyai keistimewaan
SELECT. Kumpulan sambungan mengehadkan sambungan serentak kepada lima dan
menguatkuasakan tamat masa arahan selama sepuluh saat/bagi penyataan. Ini ialah had contoh,
bukannya nasihat penentuan saiz yang universal.

## Pilih ralat dan telemetri yang berguna

Kegagalan input, kebenaran dan kebergantungan yang dijangka menjadi ralat alat,
bukannya laporan berjaya yang kosong. Butiran/penyedia pangkalan data kekal dalam
diagnostik operator sahaja sebagai jenis kegagalan yang telah disanitasi. Nama alat dan masa berlalu ialah
label operasi yang selamat; gesaan mentah, nilai SQL, token dan baris pelanggan
tidak selamat.

Alat laporan menulis bilangan baris yang telah disanitasi ke stderr melalui modul Python
`logging` . Ia tidak menghantar pemberitahuan log MCP: pengelogan protokol
(`logging/setLevel`, `notifications/message`) telah ditamatkan dalam 2026-07-28, jadi
sampel ini tidak bergantung pada pembantu log SDK yang telah ditamatkan. Permintaan yang
membekalkan kunci metadata `io.modelcontextprotocol/logLevel` tetap tidak menerima pemberitahuan log
protokol. Log operator kekal pada stderr supaya stdout terus mengandungi MCP
JSON-RPC.

## Latihan

Jalankan [suite luar talian](../solution/README.md#run-without-external-services).
Jejaki satu laporan yang berjaya dan satu kegagalan pangkalan data melalui kod sumber dan
ujian. Kemudian lukis sempadan lapisan anda sendiri untuk prinsipal jauh yang disahkan menggunakan token
tanpa mengubah antara muka repositori.

Bandingkan reka bentuk RLS skema kongsi dengan pangkalan data berasingan bagi setiap penyewa. Bincangkan
bilangan sambungan, migrasi, pemulihan sandaran, kesilapan operator dan jejari
kesan. Terangkan sebab memaksa imbasan indeks atau membesarkan kumpulan sambungan tanpa pengukuran
boleh memburukkan prestasi.

Semak jawapan anda: tetapan kedai setempat transaksi tamat bersama transaksi,
sedangkan kumpulan sambungan boleh menggunakan semula sambungan itu. Pangkalan data berasingan bagi setiap penyewa menyediakan
sempadan pengasingan yang berbeza, tetapi menambah kerja penyediaan dan migrasi.

## Perkara yang anda pelajari

Kongsi infrastruktur, bukan kuasa pengguna yang tersirat.
[Sebelumnya: pengenalan](../00-Introduction/README.md) |
[Seterusnya: keselamatan dan berbilang penyewa](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->