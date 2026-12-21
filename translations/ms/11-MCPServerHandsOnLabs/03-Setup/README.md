# Persediaan persekitaran

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, serta Inspector pilihan **2.18.0**.
Panduan [persediaan penyelesaian](../solution/README.md) ialah runbook autoritatif.
Peruntukkan 45–90 minit untuk makmal, tidak termasuk muat turun dan penyediaan awan.
Baca [keselamatan](../02-Security/README.md) dahulu dan sediakan Python, Git serta
editor. Pangkalan data dan Azure adalah pilihan untuk latihan luar talian.

## Objektif pembelajaran

- Pasang dan konfigurasikan alat pembangunan.
- Sediakan sumber Azure yang diperlukan untuk latihan penyedia pilihan.
- Sediakan PostgreSQL dan kontena pilihan.
- Sahkan kesalinghubungan sebelum menggunakan MCP.
- Selesaikan masalah konfigurasi dan kegagalan kebergantungan.
- Fahami struktur fail dan aliran kerja pembangunan.

## Mulakan secara luar talian

Pasang keluaran CPython yang disokong daripada
[muat turun Python](https://www.python.org/downloads/release/python-31317/).
Gunakan Git dan editor. Dari akar repositori dalam PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Pastikan jurubahasa melaporkan `3.13.17`. Suit luar talian menggunakan
kebergantungan luaran khusus ujian dengan SDK MCP sebenar. Ia tidak memerlukan/awan
kelayakan. Ujian RLS langsung yang dilangkau secara jelas dijangka tanpa
`TEST_DATABASE_URL`; ini bukan bukti RLS berfungsi.

Pada macOS/dan Linux, gunakan arahan yang sama dengan `.venv/bin/python` sebagai ganti
laluan boleh laku Windows dan sintaks persekitaran direktori/shell anda.
Jangan nyahdayakan pengesahan sijil untuk membaiki muat turun pakej.

## Konfigurasikan pangkalan data sebenar

Gunakan pangkalan data PostgreSQL **khusus dan boleh dibuang** dengan pgvector dipasang.
Ketersediaan versi PostgreSQL dan pgvector berbeza mengikut penyedia dan
pemasangan. Gunakan
[makmal pangkalan data](../04-Database/README.md) untuk mencipta skema, mengisinya dengan data dan
mencipta log masuk terhad. Keselamatan Lapisan Pengangkutan (TLS) melindungi trafik rangkaian
antara aplikasi dengan perkhidmatan pangkalan data.

Salin `.env.example` kepada `.env` sebagai rujukan konfigurasi anda sendiri. Python
tidak memuatkan fail ini secara automatik. Berikan nilai melalui shell atau
mekanisme rahsia/hos anda. `.env` diabaikan oleh Git dan dikecualikan daripada
konteks binaan kontena. Pemboleh ubah persekitaran ialah nilai bernama yang diberikan
kepada proses; nama sumber data (DSN) ialah rentetan sambungan yang mengenal pasti
pangkalan data dan log masuk.

Tetapkan `DATABASE_URL` kepada DSN log masuk masa jalan yang terhad, dan tetapkan
`ALLOWED_STORES=seattle` dalam konfigurasi proses yang dipercayai. Jangan letakkan kata laluan
dalam sejarah arahan atau fail yang dijejak. Dalam VS Code, gunakan konfigurasi
berasaskan gesaan dalam [makmal 09](../09-VS-Code/README.md).

## Tambah Microsoft Foundry hanya apabila diperlukan

Skema jualan/dan/alat kesihatan tidak memerlukan penggunaan embedding. Carian dan
penyerapan data memerlukannya. Gunakan proses penyediaan yang diluluskan oleh organisasi anda:

1. Pilih langganan Azure, rantau, kumpulan sumber dan belanjawan yang dimaksudkan.
1. Sediakan sumber Azure OpenAI dalam Microsoft Foundry dan gunakan
   model embedding yang menyokong 1536 dimensi yang diminta oleh sampel.
1. Berikan/identiti penyerapan data masa jalan keistimewaan paling minimum yang diperlukan, seperti
   `Cognitive Services OpenAI User`, dengan skop pada sumber tersebut.
1. Tetapkan `AZURE_OPENAI_ENDPOINT` kepada titik akhir sumber dan
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` kepada **nama penggunaan anda**.
1. Log masuk secara setempat dengan identiti Azure CLI yang diluluskan, atau gunakan identiti
   terurus dalam persekitaran Azure yang diluluskan.

Titik akhir sumber bukan URL projek Foundry. Jangan meneka nama
penggunaan model, ketersediaan, had token atau kos berdasarkan contoh.
Ikuti [panduan embeddings terkini](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Penyediaan awan dan panggilan berbayar ialah latihan pilihan, bukan sebahagian daripada
arahan ujian lalai.

## Aliran kerja kontena pilihan

Gunakan [Dockerfile yang disediakan](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) sebagai latihan pembungkusan stdio setempat. Baca
kekangan pelaksanaan [sebelum menjalankannya. Memasang Docker, mendayakan pemvirtualan atau melaksanakan](../10-Deployment/README.md)
infrastruktur awan tidak diperlukan untuk laluan luar talian.
Selesaikan masalah satu lapisan pada satu masa

## Gejala

| Semakan | Ralat import SDK |
| --- | --- |
| Sahkan jurubahasa yang dipilih dan | dalam persekitaran itu. `mcp==2.3.0` Pemboleh ubah persekitaran tiada |
| Berikan | yang dipercayai serta `DATABASE_URL` ; jangan tambah nilai lalai yang permisif. `ALLOWED_STORES`Akses pangkalan data gagal |
| Sahkan kata laluan, TLS, laluan rangkaian, keahlian peranan, skema dan pemasangan pgvector secara berasingan. | Laporan kosong |
| Sahkan data benih sintetik, tarikh dan stor yang dibenarkan. Jangan nyahdayakan RLS. | Penyedia 401 |
| Semak khalayak token penyedia yang berasingan dan peranan identiti yang berskop pada sumber./403 | Penyedia 404 |
| Semak titik akhir sumber dan nama penggunaan sebenar. | Ralat dimensi vektor |
| Pastikan skema, penyerapan data, vektor pertanyaan dan konfigurasi penggunaan sepadan. Serap semula data selepas menukar model. | Hos menggunakan protokol lama |
| Kemas kini hos atau gunakan klien rasmi; jangan tukar sampel ini kembali kepada jabat tangan. | Latihan |

## Jalankan laluan luar talian dalam persekitaran maya yang baharu. Catat jurubahasa,

versi SDK, hasil arahan dan perkara yang dilangkau secara jelas. Kemudian tentukan sama ada hendak
menyediakan perkhidmatan luaran; asingkan hasil tersebut daripada bukti luar talian.
Semak hasil anda: pytest sepatutnya selesai tanpa kegagalan. Tanpa

, ujian pangkalan data langsung dilangkau; langkauan itu bukan bukti
`TEST_DATABASE_URL`bahawa pengasingan PostgreSQL berfungsi.
Perkara yang dipelajari

## Persediaan yang baik bermula dengan semakan setempat yang boleh diulang, bukan pelaksanaan awan.

Sebelumnya: keselamatan
[Seterusnya: reka bentuk pangkalan data](../02-Security/README.md) |
[Seterusnya: reka bentuk pangkalan data](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->