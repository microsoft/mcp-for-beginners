# Penyiapan lingkungan

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Dokumen [penyiapan solusi](../solution/README.md) adalah panduan operasional resmi.
Sediakan waktu 45–90 menit untuk lab, di luar waktu pengunduhan dan penyediaan sumber daya cloud.
Baca [keamanan](../02-Security/README.md) terlebih dahulu, dan siapkan Python, Git, serta
editor. Database dan Azure bersifat opsional untuk latihan luring.

## Tujuan pembelajaran

- Instal dan konfigurasikan alat pengembangan.
- Sediakan sumber daya Azure yang diperlukan untuk latihan penyedia opsional.
- Siapkan PostgreSQL dan kontainer opsional.
- Validasi konektivitas sebelum menggunakan MCP.
- Atasi masalah konfigurasi dan kegagalan dependensi.
- Pahami struktur file dan alur kerja pengembangan.

## Mulai secara luring

Instal rilis CPython yang didukung dari
[unduhan Python](https://www.python.org/downloads/release/python-31317/).
Gunakan Git dan editor. Dari direktori root repositori di PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Pastikan interpreter melaporkan `3.13.17`. Rangkaian pengujian luring menggunakan dependensi eksternal
yang hanya diperlukan untuk pengujian, bersama SDK MCP yang sebenarnya. Rangkaian ini tidak memerlukan/cloud
kredensial. Tanpa
`TEST_DATABASE_URL`, pengujian RLS langsung akan dilewati secara eksplisit; pengujian ini bukan bukti bahwa RLS berfungsi.

Di macOS/dan Linux, gunakan perintah yang sama dengan `.venv/bin/python` sebagai pengganti
jalur executable Windows dan/sintaks lingkungan direktori milik shell Anda.
Jangan nonaktifkan verifikasi sertifikat untuk memperbaiki kegagalan pengunduhan paket.

## Konfigurasikan database sungguhan

Gunakan database PostgreSQL **khusus dan sementara** yang telah memasang pgvector.
Ketersediaan versi PostgreSQL dan pgvector berbeda-beda menurut penyedia dan
instalasi. Gunakan
[lab database](../04-Database/README.md) untuk membuat skema, mengisinya dengan data, dan
membuat login dengan hak terbatas. Transport Layer Security (TLS) melindungi lalu lintas jaringan
antara aplikasi dan layanan database.

Salin `.env.example` ke `.env` sebagai referensi konfigurasi Anda sendiri. Python
tidak memuat file ini secara otomatis. Berikan nilai melalui shell atau melalui
mekanisme rahasia lingkungan/host Anda. `.env` diabaikan oleh Git dan dikecualikan dari
konteks build kontainer. Variabel lingkungan adalah nilai bernama yang diberikan
ke suatu proses; nama sumber data (DSN) adalah string koneksi yang mengidentifikasi
database dan login.

Atur `DATABASE_URL` ke DSN login runtime dengan hak terbatas, dan atur
`ALLOWED_STORES=seattle` dalam konfigurasi proses tepercaya. Jangan menaruh kata sandi
di riwayat perintah atau file yang dilacak. Di VS Code, gunakan konfigurasi berbasis prompt di
konfigurasi [lab 09](../09-VS-Code/README.md).

## Tambahkan Microsoft Foundry hanya jika diperlukan

Skema/penjualan/beserta alat kesehatan tidak memerlukan deployment embedding. Pencarian dan
ingesti memerlukannya. Gunakan proses penyediaan yang disetujui organisasi Anda:

1. Pilih langganan Azure, wilayah, grup sumber daya, dan anggaran yang diinginkan.
1. Sediakan sumber daya Azure OpenAI di Microsoft Foundry dan deploy
   model embedding yang mendukung dimensi 1536 yang diminta oleh sampel.
1. Berikan kepada/identitas ingesti runtime hak istimewa minimum yang diperlukan, seperti
   `Cognitive Services OpenAI User`, yang cakupannya dibatasi pada sumber daya tersebut.
1. Atur `AZURE_OPENAI_ENDPOINT` ke endpoint sumber daya dan
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` ke **nama deployment Anda**.
1. Masuk secara lokal dengan identitas Azure CLI yang disetujui, atau gunakan identitas terkelola di lingkungan Azure yang disetujui.
   identitas terkelola di lingkungan Azure yang disetujui.

Endpoint sumber daya bukan URL proyek Foundry. Jangan menebak nama
deployment model, ketersediaannya, batas token, atau biayanya berdasarkan contoh.
Ikuti [panduan embedding terkini](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Penyediaan cloud dan panggilan berbayar adalah latihan opsional, bukan bagian dari
perintah pengujian default.

## Alur kerja kontainer opsional

Gunakan [Dockerfile yang disediakan](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) sebagai latihan pengemasan stdio lokal. Baca
batasan deployment [sebelum menjalankannya. Menginstal Docker, mengaktifkan virtualisasi, atau men-deploy](../10-Deployment/README.md)
infrastruktur cloud tidak diperlukan untuk jalur luring.
infrastruktur cloud tidak diperlukan untuk jalur luring.

## Atasi masalah satu lapisan pada satu waktu

| Gejala | Periksa |
| --- | --- |
| Kesalahan impor SDK | Pastikan interpreter yang dipilih dan `mcp==2.3.0` lingkungan tersebut. |
| Variabel lingkungan tidak ada | Berikan `DATABASE_URL` tepercaya serta `ALLOWED_STORES`; jangan tambahkan nilai default yang permisif. |
| Akses database gagal | Periksa kata sandi, TLS, rute jaringan, keanggotaan peran, skema, dan instalasi pgvector secara terpisah. |
| Laporan kosong | Periksa data sintetis, tanggal, dan toko yang diizinkan. Jangan nonaktifkan RLS. |
| Penyedia 401/403 | Periksa audiens token penyedia dan peran identitas yang cakupannya terbatas pada sumber daya. |
| Penyedia 404 | Periksa endpoint sumber daya dan nama deployment yang sebenarnya. |
| Kesalahan dimensi vektor | Sesuaikan skema, ingesti, vektor kueri, dan konfigurasi deployment. Lakukan ingest ulang setelah mengganti model. |
| Host menggunakan protokol lama | Perbarui host atau gunakan klien resmi; jangan mengembalikan sampel ini ke penggunaan jabat tangan. |

## Latihan

Jalankan jalur luring di lingkungan virtual baru. Catat interpreter,
versi SDK, hasil perintah, dan pengujian yang dilewati secara eksplisit. Lalu tentukan apakah akan
menyediakan layanan eksternal; pisahkan hasilnya dari bukti pengujian luring.

Periksa hasil Anda: pytest seharusnya selesai tanpa kegagalan. Tanpa
`TEST_DATABASE_URL`, pengujian database langsung dilewati; status dilewati ini bukan bukti
bahwa isolasi PostgreSQL berfungsi.

## Yang Anda pelajari

Penyiapan yang baik dimulai dengan pemeriksaan lokal yang dapat direproduksi, bukan deployment cloud.
[Sebelumnya: keamanan](../02-Security/README.md) |
[Berikutnya: desain database](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->