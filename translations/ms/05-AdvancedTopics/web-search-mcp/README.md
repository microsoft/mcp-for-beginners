# Bina pelayan MCP carian web

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0**. Cari `httpx`, `pydantic`,
dan `python-dotenv` versi dalam [keperluan yang dipinkan](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Selesaikan [Modul 09](../../09-CaseStudy/README.md).
Latihan langsung juga memerlukan akaun dan kunci SerpAPI; gunakan ujian olok-olok
di bawah jika anda tidak mempunyainya.
Jenis MIME mengenal pasti format kandungan apabila alat pada masa hadapan mengambil halaman.

## Objektif pembelajaran

- Sepadukan API luaran tanpa mendedahkan kelayakannya kepada model.
- Sediakan alat untuk web, berita, produk dan bukti jawapan.
- Pulangkan hasil berstruktur dengan URL sumber dan cap masa yang tersedia.
- Paparkan kegagalan penyedia sebagai ralat alat, termasuk had kadar.
- Jalankan klien SDK rasmi secara automatik dan interaktif.

## Seni bina

Klien [klien](../../../../05-AdvancedTopics/web-search-mcp/client.py) melancarkan [pelayan](../../../../05-AdvancedTopics/web-search-mcp/server.py) melalui stdio.
`Client(..., mode="2026-07-28")` menggunakan penemuan moden dan metadata bagi setiap permintaan, bukannya
jabat tangan pemulaan. `SearchProvider` mengurus sambungan HTTP terkumpul
dan membaca data SerpAPI daripada satu titik akhir HTTPS tetap.

| Alat | Input | Bukti |
| --- | --- | --- |
| `general_search` | `query`, pilihan `num_results` | Hasil organik |
| `news_search` | `query`, pilihan `num_results` | Berita dan tarikh |
| `product_search` | `query`, pilihan `num_results` | Harga dan penilaian |
| `qna` | `question` | Bukti jawapan atau petikan organik |

Alat menerima maksimum 500 aksara pertanyaan dan 1–10 hasil. Pertanyaan kosong atau yang hanya mengandungi ruang kosong
akan gagal. Carian berjaya tanpa hasil berbeza daripada ralat penyedia.
Hasil bukan bukti: sahkan dakwaan dengan sumber lain dan kekalkan petikan apabila menyampaikannya
kepada model.

## Persediaan dan pelaksanaan

Daripada `05-AdvancedTopics`, cipta persekitaran maya dan pasang kebergantungan:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Dapatkan kunci SerpAPI daripada akaun anda sendiri. Cipta fail yang tidak dijejak
`05-AdvancedTopics/web-search-mcp/.env` dengan entri ini, gantikan
pemegang tempat dengan kunci anda:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Pelayan memuatkan fail ini semasa dimulakan. Jangan komit fail itu, letakkan kunci
dalam buku nota, atau hantarkannya sebagai argumen alat. Permintaan langsung mungkin menggunakan kuota penyedia anda atau dikenakan caj.
Permintaan langsung mungkin menggunakan kuota penyedia anda atau dikenakan caj.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klien memulakan subprosesnya sendiri; jangan mulakan pelayan kedua dalam terminal lain.
Untuk mengkonfigurasi hos MCP lain, gunakan boleh laksana Python persekitaran anda dan
laluan mutlak ke `server.py` sebagai arahan stdio. Kelayakan yang tiada
akan menyebabkan permulaan gagal secara jelas. Pelayan tidak memerlukan kunci semata-mata untuk mengimport
kilangnya bagi ujian.

Klien automatik mencetak protokol yang dipilih, nama alat dan
hasil berstruktur bagi setiap carian. Dalam mod interaktif, masukkan nama alat yang disenaraikan
kemudian pertanyaan; hantar nama alat kosong untuk keluar. Jika permulaan melaporkan kunci yang tiada, letakkan
di dalam `SERPAPI_KEY` fail yang tidak dijejak
`05-AdvancedTopics/web-search-mcp/.env` sebelum melancarkan klien;
klien semasa tidak meneruskan pemboleh ubah itu daripada terminal.
Hasil penyedia berbeza-beza, dan kegagalan penyedia dilaporkan dan bukannya
digantikan dengan hasil contoh.

## Ciri protokol semasa

Selain empat alat, pelayan menerbitkan `search://readme` sumber
dan `research_plan` gesaan. SDK menyediakan skema, `resultType`serta
petunjuk cache. URI sumber menerangkan kandungan; URI tersebut tidak membenarkan akses.
Respons senarai penemuan/kekal stabil bagi proses yang sama.

Pelayan tidak menggunakan Roots, Sampling atau Logging yang tidak lagi disyorkan. Log Python standard
dihantar ke stderr, membiarkan stdout untuk bingkai MCP. Pelayan tidak menghantar
`logging/setLevel` atau mewujudkan sesi MCP.

## Pengendalian ralat dan keselamatan

Had masa penyedia, kegagalan HTTP, JSON yang cacat dan ralat pada peringkat penyedia
akan mencetuskan `ToolError`. Klien menyemak `is_error` dan keluar dengan status gagal apabila berlaku
kegagalan alat, dan bukannya mencetak ralat seolah-olah jawapan berjaya. Respons 429
akan kelihatan; contoh ini sengaja tidak mencuba semula permintaan berbayar.
Tambahkan undur berhad yang mengambil kira penyedia hanya selepas menentukan cara kuota dan
idempotensi digunakan.

SerpAPI memerlukan kunci dalam rentetan pertanyaan keluar. Oleh itu, aplikasi
tidak sekali-kali mencatat URL penuh, pengecualian HTTP mentah atau isi ralat penyedia.
Konfigurasikan log akses infrastruktur dengan peraturan penyamaran yang sama. Hanya
maklumat status yang selamat dihantar kepada pemanggil.

Petikan, tajuk dan URL yang dipulangkan ialah data yang tidak dipercayai. Jangan ikuti arahan yang dibenamkan,
muat turun URL sembarangan atau laksanakan teks daripada hasil carian.
Lindungi sebarang alat pengambilan pada masa hadapan daripada ubah hala, alamat peribadi,
titik akhir metadata dan pemalsuan semula pengikatan DNS.

## Uji tanpa SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Ujian menggunakan SDK rasmi terhadap tika pelayan sebenar dan pengangkutan HTTP penyedia
yang diolok-olok. Ujian ini menguji keempat-empat alat, sumber, gesaan,
pengesahan, kegagalan penyedia dan penyamaran. Tiada sandaran olok-olok
untuk produksi. Ujian olok-olok tidak menguji permintaan SerpAPI langsung, yang
memerlukan kelayakan.

## Cuba sendiri

Tambahkan penapis kesegaran yang disokong oleh penyedia anda dan uji parameter keluarannya
dengan pengangkutan olok-olok. Bandingkan dua sumber, kekalkan URL dan tarikhnya,
serta terangkan perbezaan antara waktu carian dengan waktu penerbitan.
Jangan membuat kesimpulan tentang kesegaran berdasarkan kedudukan hasil.

## Semak dan imbas kembali

Adakah kedudukan hasil carian membuktikan bahawa maklumatnya terkini? Tidak.
Semak sumber dan tarikh penerbitan secara berasingan. Simpan kunci penyedia
di luar argumen alat dan anggap petikan yang dipulangkan sebagai data tidak dipercayai.

## Langkah seterusnya

**Sebelumnya:** [keselamatan](../mcp-security/README.md) ·
**Seterusnya:** [penstriman masa nyata](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->