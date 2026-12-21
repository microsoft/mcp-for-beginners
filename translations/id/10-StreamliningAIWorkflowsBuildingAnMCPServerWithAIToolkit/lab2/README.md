# Lab 2: Hubungkan agen browser ke tool MCP modern

Bangun agen otomatisasi browser yang menemukan tool, menavigasi halaman dengan
Playwright, dan secara opsional mengirim hasil tool ke model Microsoft Foundry.
Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tingkat:** Menengah. **Waktu:** 45–90 menit, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud.

## Tujuan pembelajaran

- Bedakan host agen, klien MCP, server, dan API penyedia model.
- Temukan kapabilitas server tanpa jabat tangan inisialisasi lama.
- Navigasikan halaman dan ekstrak konten yang terlihat menggunakan browser headless sungguhan.
- Ubah skema dan hasil tool MCP bertipe menjadi pesan penyedia model.
- Batasi izin, biaya, dan loop pemanggilan tool.

## Prasyarat

Selesaikan [Lab 1](../lab1/README.md), lalu instal CPython **3.13.17**.
Contoh ini mengunci versi MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
dan debugpy opsional **1.8.22**. Perintah instalasi, kedua transport, dan pengujian
tersedia di [contoh yang dapat dijalankan](code/README.md).

## Cara kerja tool browser

Server [browser](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) menggunakan Python SDK dan membungkus
API Chromium Playwright. Playwright mengendalikan browser dari Python. Satu-satunya tool
milik server, `inspect_lesson_page`, memuat halaman yang disertakan
melalui intersepsi permintaan Playwright; semua permintaan browser lainnya
dibatalkan. Tidak diperlukan akun, pengikisan situs web, pengunggahan file, atau perubahan pada situs
sungguhan. Ini adalah adaptor browser dengan batasan yang disengaja, bukan pengganti
untuk setiap tool dalam proyek Playwright MCP eksternal.

## Jalankan dan periksa agen

1. Ikuti [penyiapan contoh](code/README.md#install-and-run) dan jalankan `agent.py`
   tanpa `--model`.
2. Temukan `MCP 2026-07-28` dan `"resultType": "complete"` dalam keluaran.
   Hasil terstruktur memiliki judul `MCP browser lesson` dan tiga
   judul: `Browser automation with MCP`, `Discover`, dan `Inspect`.
3. Bandingkan teks yang dikembalikan dengan [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Ubah
   teks dalam salinan lokal Anda, jalankan ulang agen, dan amati keluaran yang berubah.
   Pulihkan teks asli setelahnya.

Buka [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Koneksi mengunci
`mode="2026-07-28"` dan mengirim `client.session.send_discover("2026-07-28")`
secara eksplisit, lalu memvalidasi dan menggunakan respons tersebut. Hasil penemuan yang di-cache atau sintetis
bukan bukti yang memadai atas respons server.
SDK memberi cap pada setiap permintaan dengan versi protokol dan kapabilitas klien;
tidak ada jabat tangan inisialisasi atau sesi protokol implisit.

Integrasi model mencantumkan tool, meneruskan setiap tool `input_schema` kepada penyedia,
mencatat ID pemanggilan tool asisten, memanggil tool yang dipilih, lalu mengembalikan
hasil terstruktur lengkap dalam pesan tool yang cocok. Tool yang tidak dikenal dan
argumen yang cacat gagal secara eksplisit. Delapan putaran model membatasi loop.

## Hubungkan model atau host visual

Jalur model [opsional](code/README.md#optional-microsoft-foundry-inference)
menggunakan Azure OpenAI di Microsoft Foundry Models' `/openai/v1/` API. Berikan
nama deployment Anda sendiri melalui `AZURE_OPENAI_DEPLOYMENT`. Menjalankannya dengan `--model`
akan menggunakan biaya inferensi; secara default, proses tidak menggunakannya.

Untuk host visual desktop, mulai `browser_server.py http` dan tambahkan server khusus
Streamable HTTP di `http://127.0.0.1:3001/mcp`. Gunakan
[Inspector 2.18.0](../inspector/README.md) atau versi Toolkit yang mendukung
protokol saat ini. Jangan memilih setiap tool dari katalog eksternal hanya
agar koneksi berfungsi. Verifikasi penemuan dan aktifkan hanya tool yang diperlukan
untuk latihan ini.

Jika host masih mengirim `initialize`, itu tidak membuktikan jalur protokol terbaru lab ini.
Gunakan klien Python yang versinya dikunci, bukan menurunkan versi secara diam-diam.
Agen yang di-host di Foundry jarak jauh tidak dapat mengakses endpoint loopback ini.

## Uji dan renungkan

Dari direktori modul, gunakan [perintah pengujian lengkap](../README.md#install-and-test-the-complete-module).
Pengujian browser menjalankan Chromium sungguhan pada fixture yang disertakan; pengujian penyedia
menggunakan OpenAI SDK yang sebenarnya dengan respons HTTP bertipe dan perutean tool MCP sungguhan.
Kredensial cloud tidak digunakan.

Jelaskan batas mana yang mencegah konten halaman menjadi instruksi,
mengapa tool ini tidak memiliki parameter URL arbitrer, dan bagaimana
`resultType`/`structuredContent` perbedaannya dengan pesan chat penyedia.

**Pemeriksaan:** Model menerima teks halaman sebagai data tool yang tidak tepercaya, sementara
server membatasi navigasi ke halaman yang disertakan. Hasil MCP menjelaskan
pemanggilan tool; pesan penyedia membawa percakapan dan respons tool.
Instruksi model saja bukan batas penegakan.

Jika Chromium tidak ada, jalankan ulang perintah instalasi browser di lingkungan
contoh. Untuk kesalahan koneksi atau penyedia, lihat
[pemecahan masalah contoh](code/README.md#troubleshooting).

Anda menemukan server dan memeriksa halaman dengan batasan. Kembali ke bagian
pelajaran [sebelumnya: Lab 1](../lab1/README.md), atau lanjutkan ke
[Lab 3: Bangun dan debug server cuaca](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->