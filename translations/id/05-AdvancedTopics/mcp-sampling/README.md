# Panggil model secara langsung

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, dan
`azure-identity` **1.27.1**, yang dipatok di [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Penyedia model menyediakan layanan yang menghasilkan respons model.
Responses API adalah antarmuka penyedia yang digunakan di sini untuk meminta generasi.

## Tujuan pembelajaran

- Pilih parameter generasi untuk ekstraksi, penjelasan, dan curah pendapat.
- Batasi ukuran input, ukuran output, latensi, dan biaya.
- Integrasikan langsung dengan penyedia, bukan menggunakan MCP Sampling yang sudah tidak digunakan lagi.
- Pisahkan sasaran reproduksibilitas dari jaminan yang tidak diberikan oleh layanan model.
- Jauhkan persetujuan manusia dan kredensial penyedia dari input model yang tidak tepercaya.

## Arsitektur

Server [generasi](../../../../05-AdvancedTopics/samples/generation_server.py) menyediakan `generate`
alat melalui SDK MCP resmi. Server memanggil deployment model Microsoft Foundry yang dikonfigurasi
melalui Responses API yang kompatibel dengan OpenAI. MCP mengangkut
permintaan alat dan hasilnya; MCP tidak memilih atau menjalankan model.

| Tugas | Tingkat upaya penalaran | Token output maksimum |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Ini adalah preset aplikasi, bukan kolom MCP atau parameter model yang
didukung secara universal. Contoh ini menggunakan tingkat upaya penalaran GPT-5 melalui Responses API;
pilih deployment yang mendukung keduanya. Tingkat upaya yang lebih tinggi dapat meningkatkan latensi dan
penggunaan token penalaran. Batas `max_output_tokens` mencakup penalaran dan
output yang terlihat, sehingga respons bisa tidak lengkap jika anggarannya terlalu kecil.
Parameter yang tidak didukung harus gagal secara jelas; jangan mencoba ulang secara diam-diam dengan
model lain atau menghapus kontrol.

Tingkat upaya penalaran mengendalikan seberapa banyak model melakukan penalaran; ini bukan
kontrol keacakan dan **tidak menjamin output deterministik**. Perubahan versi penyedia,
infrastruktur, dan operasi nondeterministik dapat mengubah respons.
Tetapkan versi deployment jika didukung, catat input evaluasi dan pengenal
penyedia, serta bandingkan metrik kualitas alih-alih menjanjikan reproduksi
yang identik byte demi byte.

## Jalankan dengan deployment Anda

Memanggil model yang dikonfigurasi dapat dikenai biaya; gunakan deployment yang
diotorisasi dan anggaran yang sesuai.

Dari `05-AdvancedTopics`, instal persyaratan yang dipatok, masuk menggunakan
`az login`, lalu tetapkan endpoint dan **nama deployment Anda yang sebenarnya**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Endpoint harus menggunakan HTTPS dan diakhiri dengan `/openai/v1/`. `DefaultAzureCredential`
mendapatkan token untuk layanan Foundry; tidak ada kunci API atau token akses pengguna yang
dimasukkan ke dalam argumen alat. Berikan hanya peran pemanggilan model yang diperlukan.
Jalankan proses stdio ini dari host MCP, atau konfigurasikan host untuk meluncurkannya.
Jangan kirim prompt bebas yang berisi kredensial atau data pribadi.

Server memvalidasi panjang input dan enum tugas, meneruskan
deployment yang ditentukan secara eksplisit dan preset berbatas, serta menolak respons penyedia yang tidak lengkap
atau kosong. Kegagalan penyedia menjadi kegagalan alat MCP, bukan jawaban
yang direkayasa. Tinjau kebijakan kesalahan dan percobaan ulang sebelum menambahkan percobaan ulang otomatis pada
operasi berbayar.

## Uji tanpa akses cloud

```powershell
python -m pytest tests\test_providers.py -q
```

Pengujian menggunakan penyedia tiruan dan memeriksa parameter permintaan SDK yang sebenarnya,
penanganan respons tidak lengkap, dan propagasi kesalahan. Pengujian ini tidak mencakup generasi Foundry
langsung, yang memerlukan deployment dan kredensial yang telah dikonfigurasi.
Pengujian tiruan tidak membuktikan ketersediaan regional, dukungan model, atau
otorisasi langsung.

## Kontrol manusia

Pengaturan generasi bukanlah persetujuan, dan pemanggilan model tidak gratis. Pisahkan tiga
hal berikut:

| Hal | Tempat pembahasan |
| --- | --- |
| **Biaya**: batasi token, latensi, konkurensi, dan pengeluaran untuk penyedia | [Penskalaan: batas biaya penyedia](../mcp-scaling/README.md) dan preset di atas |
| **Persetujuan**: setujui sebelum alat mengirim pesan, membelanjakan uang, atau mengubah data | [Praktik keamanan: nilai permintaan alat](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Input tidak tersedia**: server membutuhkan nilai non-sensitif dari pengguna | [Permintaan bolak-balik ganda 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Gunakan 3.18 hanya untuk mengumpulkan input yang belum tersedia. Server mengembalikan
`resultType: "input_required"` dengan permintaan elisitasi, lalu klien
mengulangi panggilan awal dengan jawaban pengguna. Jawaban itu adalah input, bukan
persetujuan untuk membelanjakan uang, dan bukan MCP Sampling: pelajaran ini memanggil
penyedia model secara langsung.
Gunakan stderr atau OpenTelemetry untuk log operasional; jika mengelola pencatatan
protokol, patuhi
`io.modelcontextprotocol/logLevel` pemanggil per permintaan dan jangan keluarkan log protokol tanpanya.

## Latihan

Tambahkan preset peringkasan yang telah diuji dengan anggaran output lebih kecil. Evaluasi
preset tersebut dengan input yang sama seperti `explain`, ukur latensi dan kualitas jawaban, lalu
catat versi deployment. Jelaskan mengapa mengubah tingkat upaya penalaran bukanlah
jaminan kebenaran atau determinisme.

## Catatan lama

MCP Sampling tidak digunakan lagi pada `2026-07-28`; implementasi baru sebaiknya memanggil
API penyedia secara langsung. Untuk pemeliharaan kompatibilitas, permintaan sampling
menggunakan MRTR, bukan panggilan `sampling/createMessage` yang tidak diminta. Jangan tambahkan kemampuan
sampling ke contoh ini.

## Periksa dan rangkum

Apakah menetapkan tingkat upaya penalaran ke `none` menjamin jawaban yang sama setiap saat?
Tidak. Deployment dan penyedia tetap dapat menghasilkan variasi. MCP membawa
permintaan alat; penyedia yang dikonfigurasi melakukan generasi dan harus menegakkan
kontrol akses dan biayanya sendiri.

## Referensi

- [Fitur yang tidak digunakan lagi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint Foundry yang kompatibel dengan OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Selanjutnya

**Sebelumnya:** [perutean](../mcp-routing/README.md) ·
**Berikutnya:** [penskalaan](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->