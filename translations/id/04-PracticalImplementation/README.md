# Implementasi praktis

[![Bangun, uji, dan deploy aplikasi MCP](../../../translated_images/id/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Gunakan sumber berversi di bawah ini saat video menampilkan sintaks SDK yang lebih lama.

Bab ini mengubah konsep MCP menjadi tool, resource, prompt, dan
klien yang berfungsi. Mulailah dengan contoh lokal, uji perilaku protokolnya, lalu
pertimbangkan kontrol tambahan yang diperlukan untuk deployment jarak jauh.

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu latihan:** 60–120 menit,
tidak termasuk penyiapan, pengunduhan, dan penyediaan cloud.

## Sebelum memulai

Selesaikan pelajaran [pengujian](../03-GettingStarted/08-testing/README.md) dan
[deployment](../03-GettingStarted/09-deployment/README.md) terlebih dahulu.
Anda seharusnya dapat menjalankan server lokal, menggunakan klien untuk memanggil tool, dan
menjelaskan alasan akses jarak jauh memerlukan autentikasi dan otorisasi. Pilih
satu bahasa yang dapat Anda baca; Anda tidak perlu memasang setiap runtime.

SDK **SDK** (kit pengembangan perangkat lunak) adalah seperangkat pustaka untuk membangun
perangkat lunak. **stdio** (masukan standar/keluaran) memungkinkan klien bertukar pesan
dengan proses yang dijalankannya. Sebuah **cache** menyimpan hasil agar dapat digunakan kembali;
metadata cache memberi tahu klien apakah dan berapa lama hasil tersebut dapat digunakan kembali. Sebuah
**gateway** berada di antara klien dan server serta dapat memeriksa atau merutekan
permintaan jaringan.

## Tujuan pembelajaran

Di akhir pelajaran ini, Anda akan dapat:

- Mengimplementasikan fitur MCP dengan SDK resmi.
- Men-debug dan menguji interaksi klien-server yang sebenarnya.
- Membangun tool, resource, dan prompt yang dapat digunakan kembali.
- Merancang alur kerja yang menggabungkan beberapa tool.
- Menjelaskan paginasi, penanganan kegagalan, dan batas deployment jarak jauh.

## Latihan: pilih satu contoh

1. Pilih satu baris dan ikuti petunjuk penyiapan serta pengujiannya. Python adalah
   awal yang berguna jika Anda ingin melihat server dan klien secara bersamaan.
2. Temukan satu tool yang terdaftar dan ikuti masukannya melalui pemanggilan klien
   dan hasilnya. Lalu temukan resource atau prompt, jika contoh tersebut menyediakannya.
3. Jalankan pemeriksaan masukan tidak valid dalam pengujian contoh. Tentukan apakah
   kegagalan tersebut merupakan kesalahan validasi, kesalahan tool, atau masalah koneksi.
4. Kembali ke sini untuk mengerjakan latihan dan pemeriksaan pemahaman di bawah.

README contoh menggunakan perintah PowerShell; jalankan dari
direktori yang disebutkan. Penyiapan dan dependensi berbeda-beda menurut bahasa.

| Contoh | Target SDK | Target runtime | Fokus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | Server HTTP dan orkestrasi Aspire lokal |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integrasi Spring dan batas penyedia |
| [JavaScript](samples/javascript/README.md) | Server modular/klien `2.4.0` | Node.js `26.14.0` | Tool penyelesaian, templat resource, peristiwa |
| [TypeScript](samples/typescript/README.md) | Server modular/klien `2.4.0` | Node.js `26.14.0` | Padanan bertipe dan pengujian protokol bersama |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Tool, resource, prompt, klien lengkap |
| [Paginasi](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Halaman katalog terbatas dan kursor tervalidasi |
| [Caching](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` dan `cacheScope` petunjuk, mode cache, penyimpanan bersama |

Ini adalah target validasi, bukan jaminan bahwa setiap host atau
layanan eksternal mendukung revisi ini. Rilis SDK dan revisi protokol memiliki
nomor versi yang berbeda. Ikuti penyiapan dan bukti masing-masing contoh.

Tool penyelesaian Node dan Python menggunakan `demo-model` dan respons simulasi.
Tool tersebut tidak memanggil penyedia atau membuktikan kualitas, latensi, atau penggunaan token
model yang sebenarnya. Pengujian menyuntikkan batas penyedia jika berlaku; pemanggilan cloud langsung
merupakan pemeriksaan terpisah.

Referensi resmi:

- [Ikhtisar SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk)
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [Spesifikasi saat ini](https://modelcontextprotocol.io/specification/2026-07-28/)

## Implementasikan primitif server

**Resource** menyediakan konteks melalui URI. Buat daftar resource atau templat resource,
lalu baca URI tertentu. Contoh Python menyediakan `models://` dan sebuah
`greeting://{name}` templat. Akses resource tetap memerlukan otorisasi jika
datanya tidak bersifat publik.

**Prompt** menyediakan pesan yang dapat digunakan kembali dan ditampilkan aplikasi kepada
model. Prompt Python `review_code` menyisipkan kode yang diberikan ke dalam permintaan
peninjauan; prompt tersebut tidak menjalankan kode atau melakukan peninjauan itu sendiri.

**Tool** menyediakan operasi yang dapat dipanggil dengan skema masukan. Model dapat mengusulkan
pemanggilan, tetapi host mengendalikan eksekusi, persetujuan pengguna, dan akses. Validasi
argumen, otorisasi operasi yang diminta, dan kembalikan kesalahan yang jelas saat terjadi
kegagalan. Validasi skema saja tidak memberikan otorisasi untuk suatu tindakan.

Baca sumber tertaut alih-alih menyalin `.tool(...)`yang lama, inisialisasi,
atau fragmen callback dari server ke klien. Contoh Node menggunakan pendaftaran SDK modular
dan titik masuk modern `serveStdio` . Klien Python menetapkan
revisi dan secara eksplisit mengirim penemuan, sehingga menghindari cache penemuan tersemat milik SDK.
yang dipatok.

## Uji perilaku protokol

Protokol modern tidak menggunakan `initialize`,
`notifications/initialized`, atau `Mcp-Session-Id`. Setiap permintaan menyertakan
versi dan metadata klien. Server mengimplementasikan `server/discover`, mengembalikan
metadata server, dan menolak revisi yang tidak didukung.

Pengujian menjalankan klien dan server sungguhan. Beberapa bertukar pesan antar
proses melalui stdio; yang lain mengirim permintaan HTTP ke alamat loopback yang
tetap berada di komputer Anda sendiri. Beberapa pengujian juga memeriksa pesan
asli, termasuk jenis hasil dan metadata cache, bukan hanya tampilan yang diformat oleh Inspector.
saja.

Suite bersama Node memasang kedua varian bahasa, membangun TypeScript,
dan menjalankan pengujian sekali dari JavaScript. Suite Python juga menjalankan program paginasi
dan caching. Ikuti README untuk perintah yang tepat.

Jauhkan log dari stdout untuk server stdio. Diagnosis kegagalan sebelum mencoba ulang;
mencoba ulang operasi tulis tanpa kunci operasi aplikasi dan rekonsiliasi dapat
mengulangi efek sampingnya. Kunci operasi adalah pengenal yang digunakan aplikasi
untuk mengenali percobaan ulang dari operasi tulis yang sama; server harus memeriksa dan mencatatnya
agar perlindungan tersebut berfungsi. Rekonsiliasi berarti memeriksa apakah operasi tulis
sudah berlaku sebelum memutuskan langkah selanjutnya. Untuk daftar yang lebih besar,
ikuti latihan [paginasi](pagination/README.md).

## Penyiapan CLI Inspector

Inspector adalah tool opsional untuk mengirim permintaan ke server MCP;
pengujian contoh tidak memerlukannya. Ikuti petunjuk [pembuatan dari sumber](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
untuk membangun Inspector `2.18.0`, lalu tetapkan jalur CLI di PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Kembali ke direktori contoh yang dipilih dan jalankan perintah CLI yang didokumentasikan.
Selalu tentukan `--protocol-era modern`: perintah ad hoc jika tidak ditentukan akan menggunakan
legacy sebagai nilai default. `--connect-timeout 15000` memerlukan milidetik. Gunakan satu opsi variadik
`--tool-arg` untuk beberapa `key=value` argumen.

Ini membangun CLI, bukan aplikasi web interaktif. Gunakan hanya
data contoh yang tidak sensitif, dan tinjau dependensi sebelum menggunakan data privat.

## Amankan deployment jarak jauh

Contoh stdio lokal mengandalkan peluncuran proses tepercaya. Menempatkannya di balik
listener jaringan tidak otomatis menambahkan autentikasi atau otorisasi.
Untuk Streamable HTTP, setiap permintaan harus memiliki `Mcp-Method` yang cocok dan, jika
diwajibkan, `Mcp-Name` header. Gateway harus mempertahankan isi permintaan dan
metadata yang diwajibkan, memvalidasi atau meneruskan tantangan autentikasi yang sesuai, dan
tidak memperkenalkan kembali ID sesi atau alur `/sse` legacy yang telah dihapus.

Azure API Management adalah salah satu contoh gateway. Layanan ini dapat menerapkan kebijakan dan
membatasi laju permintaan, tetapi server tetap harus memeriksa apakah token diterbitkan
untuk server tersebut dan apakah pemanggil boleh melakukan operasi yang diminta. Jangan teruskan
token yang ditujukan untuk resource lain langsung ke layanan hilir.
Hapus kredensial dan isi permintaan sensitif dari log.

Lakukan latihan deployment ini setelah contoh lokal berhasil:

1. Pilih contoh HTTP dan dokumentasikan port, endpoint, serta runtime yang sebenarnya.
2. Kemas sumber saat ini, bukan templat eksternal legacy yang diasumsikan
   kompatibel dengan protokol. Simpan rahasia di penyimpanan rahasia platform.
3. Konfigurasikan HTTPS dan otorisasi sebelum membuka akses publik. Pastikan
   token ditujukan untuk server ini dan hanya memberikan izin yang
   dibutuhkan pemanggil.
4. Konfigurasikan penanganan header permintaan/gateway dan batas ukuran permintaan,
   waktu eksekusi, dan laju permintaan.
5. Dari klien SDK sungguhan, verifikasi penemuan dan operasi yang diizinkan melalui
   gateway. Verifikasi juga bahwa token yang tidak ada, audiens yang salah, izin yang tidak memadai,
   dan header nama metode yang bertentangan/menyebabkan kegagalan.
6. Uji pembersihan, rotasi kredensial, dan observabilitas tanpa mencatat
   token atau konten privat mentah.

Contoh lokal tidak mengonfigurasi deployment jarak jauh, penyedia identitas,
atau kebijakan gateway. Verifikasi masing-masing secara terpisah sebelum mengekspos layanan.
Penyediaan resource dapat menimbulkan biaya; gunakan langganan pengujian dan bersihkan
resource.

Lihat [spesifikasi otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [pelajaran keamanan](../02-Security/README.md) sebelum melakukan deployment.

## Latihan

Rancang alur kerja untuk masalah di bidang Anda:

1. Identifikasi tiga atau empat operasi yang berguna beserta izin yang diperlukan.
2. Gambarkan interaksi antara host, penyedia model, klien MCP, dan server.
3. Implementasikan satu operasi menggunakan pola SDK sebenarnya dari contoh yang dapat dijalankan.
4. Tambahkan prompt yang menjelaskan cara menggunakannya tanpa memberikan kewenangan tambahan.
5. Uji eksekusi yang berhasil, masukan tidak valid, penolakan, dan permintaan berulang.
6. Tentukan status mana yang memerlukan handle eksplisit, kedaluwarsa, atau kunci operasi.

## Uji pemahaman Anda

1. Apa perbedaan antara tool, resource, dan prompt?
2. Mengapa validasi skema saja tidak memberikan otorisasi untuk pemanggilan tool?
3. Apa yang harus dilakukan klien terhadap kursor paginasi?

**Periksa:** Tool melakukan operasi, resource menyediakan konteks, dan
prompt menyediakan pesan yang dapat digunakan kembali. Otorisasi secara terpisah menentukan apakah
pemanggil boleh melakukan operasi tersebut. Kirim kembali kursor tanpa perubahan sampai
server tidak mengembalikan kursor berikutnya.

## Ringkasan dan langkah selanjutnya

Anda telah menelusuri operasi MCP lokal dan mempertimbangkan perubahan yang terjadi pada batas jaringan.
Lanjutkan dengan [paginasi](pagination/README.md) dan
[caching](caching/README.md) untuk latihan opsional yang lebih terfokus, lalu terapkan hal yang
telah Anda pelajari dalam
[praktik terbaik](../08-BestPractices/README.md) dan
[studi kasus](../09-CaseStudy/README.md). Untuk cabang opsional yang lebih mendalam, lihat
[topik lanjutan](../05-AdvancedTopics/README.md).

**Pelajaran sebelumnya:** [Men-deploy server MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->