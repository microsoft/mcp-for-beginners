# Pemantauan dan kebolehcerapan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Mulakan dengan telemetri yang sudah dijana oleh
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) dan [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Peruntukkan 45–90 minit, tidak termasuk persediaan dan penyediaan sumber. Selesaikan
[ujian](../08-Testing/README.md); latihan awan pilihan juga memerlukan
sumber Azure Monitor yang diluluskan dan pengeksport yang dikonfigurasikan secara berasingan.

## Objektif pembelajaran

- Rancang penyepaduan Application Insights.
- Reka log berstruktur yang mengambil kira privasi.
- Kumpulkan metrik prestasi yang bermakna.
- Konfigurasikan amaran yang boleh diambil tindakan.
- Bina papan pemuka operasi.
- Sediakan panduan operasi untuk penyelesaian masalah insiden.

## Perhatikan laluan setempat yang dilaksanakan

Pembungkus operasi alat mengukur masa berlalu menggunakan jam monotonik dan
merekodkan nama alat yang stabil serta tempoh ke stderr. Kegagalan yang dijangka merekodkan jenis
kegagalan; penyesuai/penyedia pangkalan data menyamarkan butiran respons peribadi daripada
ralat yang dipaparkan kepada alat. Proses ini tidak sekali-kali mencetak diagnostik ke saluran
MCP stdout.

`tool_finished` bermaksud operasi telah tamat, **bukan** bahawa operasi itu berjaya. Kaitkan
dengan `tool_failed` dan hasil alat; jangan gunakan bilangan peristiwa yang selesai
sebagai metrik kejayaan. Pengeksport pengeluaran sepatutnya merekodkan label hasil yang terhad secara jelas
dan korelasi permintaan dalam satu peristiwa/rentang.

Alat laporan juga menulis bilangan baris yang telah dibersihkan (`sales_summary row_count=N`)
ke stderr melalui pengelogan operator yang sama. Alat ini tidak menghantar pemberitahuan log protokol,
kerana keupayaan pengelogan MCP telah ditamatkan pada 2026-07-28.
Permintaan yang membekalkan `io.modelcontextprotocol/logLevel` kunci metadata
tetap tidak menerima apa-apa, dan tiada apa-apa yang mengubah pengelogan operator atau mewujudkan
keadaan pengelogan berterusan.

Jalankan ujian wire untuk melihat tingkah laku tersebut. Ujian ini menangkap stderr pelayan
dan menyemak bahawa stdout hanya membawa JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Ini ialah isyarat operasi, bukannya stor peristiwa tahan lama bertaraf audit atau
bukti bebas tentang kebenaran. Jangan sekali-kali masukkan nilai SQL, prompt mentah,
vektor, token, DSN, data pelanggan atau hasil alat yang sensitif dalam telemetri.

## Tambahkan Application Insights sebagai latihan pilihan yang jelas

Sebuah **pengeksport** menghantar telemetri daripada aplikasi kepada perkhidmatan kebolehcerapan.
Application Insights ialah perkhidmatan Azure yang digunakan untuk latihan pilihan ini.
Sebuah **histogram** mengumpulkan ukuran mengikut julat, sekali gus membantu menunjukkan taburannya.

Bagi persekitaran Azure yang diluluskan, ikuti panduan semasa
[Azure Monitor OpenTelemetry Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Pilih dan tetapkan versi pengedaran Azure Monitor yang serasi dalam perubahan kebergantungan berasingan yang telah disemak,
kemudian konfigurasikannya sekali semasa permulaan proses. Aplikasi setempat ini
tidak memasang pengeksport awan atau berpura-pura telah menghantar telemetri.

1. Kenal pasti sumber Application Insights yang diluluskan dan dasar/akses
   pengekalan. Berikan konfigurasi pengeksport melalui tetapan proses yang dilindungi.
1. Instrumentasikan kemasukan alat/dan keluar, pemerolehan pool, pelaksanaan SQL serta
   panggilan penyedia dengan rentang induk/dan anak. Jangan rekodkan pernyataan pangkalan data atau isi
   permintaan yang mengandungi nilai sensitif.
1. Petakan peristiwa hasil/dan tempoh setempat kepada pembilang dan histogram dengan label
   alat/dan status yang terhad. Jauhkan ID kedai/pelanggan/dan produk daripada label metrik.
1. Sahkan penyebaran konteks merentas permintaan serentak dan pembatalan; tiada konteks pengguna
   atau penyewa patut kekal terikat pada sambungan yang digunakan semula/atau tugas.
1. Jana kejayaan sintetik, kedai yang dinafikan, tamat masa dan kegagalan penyedia.
   Sahkan penerimaan, penyamaran, pensampelan dan tingkah laku/penutupan flush.

Latihan ini memerlukan anda memasang dan mengkonfigurasikan pengeksport serta mengesahkan
bahawa Application Insights menerima peristiwa tersebut. Ikuti API semasa pengeksport
SDK/yang dipasang, bukannya menyalin instrumentasi yang bersifat spekulatif.

## Pilih metrik yang menjawab soalan operasi

| Soalan | Isyarat | Semakan sebelum memberikan amaran |
| --- | --- | --- |
| Adakah pengguna menerima laporan? | Panggilan mengikut alat/hasil dan nisbah ralat | Bilangan minimum permintaan dan telemetri yang tiada |
| Adakah pangkalan data mengalami kesesakan? | Masa menunggu pool dan tempoh arahan | Bilangan replika, had maksimum pool dan had sambungan DB |
| Adakah carian semakin perlahan? | Kependaman penyedia/429s dan tempoh pertanyaan | Kuota, saiz korpus vektor dan pelan indeks |
| Adakah sempadan sedang diuji? | Kedai yang dinafikan/token/dan peristiwa asal | Korelasi dan positif palsu tanpa mendedahkan rahsia |
| Adakah keluaran baharu menyebabkan kemerosotan? | Kependaman/dan perbandingan ralat mengikut semakan | Campuran permintaan, tempoh dan saiz sampel yang serupa |

Papan pemuka sepatutnya memaparkan volum permintaan, ralat, persentil kependaman,
masa menunggu pangkalan data, pendikitan penyedia dan semakan penempatan. Bezakan aktiviti sifar
daripada telemetri yang tiada. Gunakan garis dasar yang diukur dan objektif tahap perkhidmatan,
bukannya ambang peratusan/kependaman rekaan yang disalin daripada contoh.

## Bina panduan operasi yang boleh diambil tindakan

Bagi setiap amaran, catatkan perkhidmatan yang terjejas, keterukan, pemilik, pertanyaan triage,
mitigasi yang selamat, laluan eskalasi dan pengesahan pemulihan.

Bagi ralat alat yang meningkat, bandingkan hasil alat dengan kegagalan pool/dan penyedia.
Bagi respons perlahan, asingkan pemerolehan pool, masa pangkalan data, masa pembenaman
dan masa get laluan/hos. Bagi kebimbangan pengasingan, hadkan akses melalui proses yang
diluluskan dan simpan bukti yang telah dibersihkan; jangan sekali-kali nyahdayakan RLS untuk memulihkan
ketersediaan.

Kegagalan pengeksport tidak boleh secara senyap kelihatan seperti tiada aktiviti yang sihat. Pantau
eksport/kegagalan flush secara berasingan dan tetapkan dasar penimbal yang terhad untuk/menggugurkan data.
Kelayakan audit dan pemantauan mesti mempunyai keistimewaan minimum dan tempoh pengekalan terhad.

## Latihan

Tangkap laporan setempat yang berjaya, kedai yang dinafikan dan kegagalan kebergantungan
tanpa merekodkan argumen peribadi. Rangka papan pemuka dan peraturan amaran berdasarkan
medan peristiwa tersebut. Untuk latihan awan, perhatikan kes sintetik yang sama
dalam sumber yang dimaksudkan.

Semak pemahaman anda: `tool_finished` merangkumi kedua-dua operasi yang berjaya dan gagal
operasi. Dengan sendirinya, ia tidak boleh berfungsi sebagai pembilang kejayaan.

## Perkara yang dipelajari

Telemetri berguna apabila mengekalkan sempadan permintaan, privasi dan makna
hasil. [Sebelumnya: penempatan](../10-Deployment/README.md) |
[Seterusnya: amalan terbaik](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->