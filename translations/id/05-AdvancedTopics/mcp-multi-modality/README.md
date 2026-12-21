# Mengembalikan konten MCP multimodal

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0**, yang dipatok di
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md),
lalu siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Konten multimodal menggabungkan format seperti teks, gambar, dan audio.
Jenis MIME mengidentifikasi format konten, seperti `image/png`.
Pemalsuan permintaan sisi server (SSRF) menyebabkan server mengambil
tujuan jaringan yang tidak dimaksudkan.
Modulasi kode pulsa (PCM) merepresentasikan suara sebagai rangkaian sampel digital.

## Tujuan pembelajaran

- Membedakan transportasi gambar/dan audio dari analisis atau pembuatan oleh model.
- Mengembalikan beberapa blok konten bertipe dari satu alat.
- Mempertahankan jenis MIME serta memvalidasi ukuran dan asal payload.
- Merancang alternatif teks yang aksesibel untuk keluaran nonteks.

## Menjalankan contoh

Alat `media_preview` di [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
mengembalikan sebuah `CallToolResult` yang berisi teks, PNG yang dikodekan base64, dan
WAV PCM singkat. SDK menserialisasi `mimeType` dan kolom wajib
`resultType: "complete"` .

Media ini secara eksplisit bersifat **sintetis**: gambar satu piksel dan 0,1 detik
keheningan. Ini bukan klaim tentang pemahaman gambar, pengenalan suara, atau pembuatan langsung oleh
penyedia. Teks yang menyertainya menjelaskan dengan tepat apa yang dikembalikan.

Dari `05-AdvancedTopics`, jalankan:

```powershell
python -m pytest tests\test_advanced.py -q
```

Klien SDK resmi memanggil alat tersebut; pengujian mendekode gambar
dan WAV yang dikembalikan, memeriksa tanda tangan PNG, serta membaca jumlah bingkai audio. Untuk menjelajahi
server secara interaktif, konfigurasi host MCP Anda untuk menjalankan
`samples\advanced_server.py` dengan lingkungan Python yang sama.
Perhatikan ringkasan lulus/gagal pytest; pengujian yang lulus mengonfirmasi payload fixture ini,
bukan bahwa model memahaminya. Jika `mcp` tidak dapat diimpor,
aktifkan lingkungan di [penyiapan modul](../README.md#run-and-validate).

## Batasan analisis dan pembuatan

Blok konten MCP mengangkut data bertipe. Penyedia tetap harus melakukan analisis
gambar, transkripsi, atau sintesis. Gunakan deployment terkonfigurasi yang
mendukung modalitas tersebut dan API yang terdokumentasi. Jangan berasumsi bahwa model chat atau
Responses mana pun mendukung pembuatan audio atau gambar.

Pelajaran [penyedia langsung](../mcp-sampling/README.md) mendemonstrasikan isolasi kredensial
dan injeksi penyedia dengan alat pembuatan teks yang telah diuji. Terapkan
batasan tersebut saat menambahkan penyedia media: uji bentuk permintaan yang tepat,
model/kemampuan deployment, konversi respons, dan jalur kesalahan. Contoh lokal
tidak menguji analisis dan pembuatan gambar atau audio secara langsung; hal-hal tersebut
memerlukan penyedia yang terkonfigurasi.

## Keamanan dan kegunaan

Izinkan hanya jenis MIME yang didukung dan dekode/serta validasi payload sebelum pemrosesan.
Tetapkan batas untuk ukuran terenkode, dimensi hasil dekode, durasi audio, dan biaya
penyedia. Jangan memuat jalur sembarang atau mengikuti URL media yang diberikan model tanpa
otorisasi dan perlindungan SSRF. Pindai atau isolasi codec yang tidak tepercaya sesuai kebutuhan
deployment Anda.

Perlakukan teks yang disematkan dan ucapan yang ditranskripsikan sebagai input yang tidak tepercaya. Keduanya dapat memuat
instruksi, tetapi instruksi tersebut tidak mengesampingkan kebijakan aplikasi.
Jauhkan media sensitif dari log dan dapatkan persetujuan sebelum mengirimkannya ke
penyedia eksternal. Kembalikan alternatif teks yang bermakna dan pertahankan atribusi sumber
serta cap waktu jika berlaku.

## Latihan

Ganti gambar sintetis dengan fixture lokal yang diizinkan. Tambahkan batas ukuran
serta pengujian untuk payload dan jenis MIME yang tidak valid. Kemudian rancang alat
transkripsi yang didukung penyedia dengan persyaratan retensi data dan persetujuan yang eksplisit;
jangan menyebutnya terverifikasi sebelum Anda menguji API langsung.

## Periksa dan rangkum

Apakah menerima blok konten PNG berarti model telah menafsirkan gambar? Tidak.
MCP mengangkut konten bertipe; model atau penyedia terpisah yang melakukan
analisis. Fixture ini berisi satu piksel sintetis, keheningan, dan alternatif teks
yang menjelaskannya.

## Selanjutnya

**Sebelumnya:** [integrasi](../mcp-integration/README.md) ·
**Berikutnya:** [konteks eksplisit](../mcp-root-contexts/README.md).
Untuk menyegarkan pemahaman tentang otorisasi, tinjau kembali [pelajaran OAuth Tahap 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->