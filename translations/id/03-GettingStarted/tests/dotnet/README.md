# Uji sampel .NET secara lokal

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pelajaran ini menggunakan C# SDK 2.4.1 resmi.

## Yang akan Anda pelajari

Gunakan referensi opsional tingkat menengah ini bersama
[Pengujian dan debugging](../../08-testing/README.md).
Materi ini termasuk dalam estimasi 45–90 menit untuk pelajaran tersebut, di luar waktu penyiapan.
Anda akan membangun sampel, menjalankan satu pemeriksaan lokal pada lima server, dan membedakan
hasil alat dari pengujian terhadap model aktif.

## Prasyarat

Selesaikan [Server pertama .NET](../../01-first-server/solution/dotnet/README.md).
Untuk menyegarkan kembali pengetahuan tentang klien, alat, dan transport, lihat
[Konsep inti](../../../01-CoreConcepts/README.md).
Gunakan klona repositori lengkap, PowerShell 7, dan
[SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Runtime saja tidak cukup untuk membangun sampel.

Jika SDK tidak berada di `PATH`atur `DOTNET_HOST_PATH` ke `dotnet`
yang dapat dieksekusi dan `DOTNET_ROOT` ke direktori instalasinya.

## Cara kerja pemeriksaan

Sebuah *uji cepat* memeriksa beberapa operasi penting dari awal hingga akhir. Uji ini menjalankan
assembly Debug yang telah dikompilasi (DLL), menemukan fitur setiap server, lalu
memanggil alatnya. Pengganti lokal menjawab permintaan model; tidak diperlukan kredensial
cloud.

## Bangun dan jalankan

### Langkah 1: Bangun sampel

Dari root repositori, jalankan blok PowerShell ini:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Langkah 2: Jalankan uji cepat

Di terminal yang sama, jalankan:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Dua baris terakhir dari proses yang berhasil adalah:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Jika PowerShell tidak dapat menemukan SDK, jalankan `& $dotnet --list-sdks` dan cari
`10.0.404`. Jika DLL tidak ditemukan, ulangi langkah 1 dari root repositori:
runner mencari `bin/Debug/net10.0`, bukan build Release.

## Cakupan pengujian

Klien meminta `2026-07-28` tanpa beralih ke versi yang lebih lama.
Klien menggunakan `server/discover` untuk mengetahui dukungan setiap server, `tools/list`
untuk mencantumkan alatnya, dan `tools/call` untuk memanggil masing-masing alat. Pengujian juga memeriksa
jenis hasil, informasi cache, urutan yang konsisten, serta kesalahan versi
yang tidak didukung (`-32022`). Permintaan HTTP membawa informasi peruteannya sendiri;
permintaan tersebut tidak memerlukan jabat tangan inisialisasi lama atau header sesi.

Pengujian unit aritmetika memeriksa kalkulator secara langsung, termasuk bilangan prima
dan pembagian dengan nol. Klien dasar harus mencetak `Result: Sum 4`. Untuk
klien model, pengganti meminta untuk memanggil `add`; tanpa persetujuan interaktif
klien menolak pemanggilan tersebut sebelum mengirimkannya ke server MCP.

Runner juga mengompilasi `02-client/client_example_csharp.cs`
yang sebenarnya dalam proyek sementara dan menjalankannya terhadap server stdio sungguhan.

Tiga pemeriksaan kontrak menetapkan perilaku SDK yang dapat berubah akibat peningkatan versi.
Masing-masing menjalankan server dan klien dalam proses yang sama, lalu membaca JSON yang dikirimkan:

- **Penetapan protokol.** Klien dengan `McpClientOptions.ProtocolVersion` yang diatur ke
  `2026-07-28` mengirimkan versi tersebut dalam setiap permintaan `_meta`nya. Jika berhadapan dengan server
  yang hanya mendukung `2025-11-25`, klien gagal alih-alih beralih ke
  `initialize`.
- **Output terstruktur nullable.** Sebuah `null` anggota yang diwajibkan oleh skema output alat
  ditulis sebagai `null`, dan hasil skalar `null` diterima. Skema yang tidak mengizinkan
  akan `null` menolaknya.
- **Konten beranotasi.** Konten `annotations` (audiens dan prioritas) serta
  tautan sumber daya `icons` berhasil melalui round-trip. Peran audiens yang tidak dikenal ditolak.

Pemeriksaan nullable dan beranotasi gagal pada C# SDK 2.4.0, yang menghapus anggota
yang diwajibkan `null` dan mengembalikan `-32603` untuk konten beranotasi. Versi
2.4.1 memperbaiki keduanya.

Server-server ini mengiklankan alat, bukan sumber daya atau prompt. Rangkaian pengujian ini tidak
memeriksa pemanggilan cloud langsung, Docker, deployment, editor interaktif, atau publikasi
ahead-of-time native (pembangunan executable mandiri).
Kredensial dan layanan berbayar tidak diperlukan.

## Pemeriksaan CLI Inspector

Untuk memeriksa sendiri hasil tertentu, gunakan Node.js 26.14.0 LTS dan
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Langkah opsional ini terpisah dari pengujian SDK.

Teruskan `--protocol-era modern` untuk menguji protokol pelajaran ini. Jalankan
DLL yang telah dikompilasi, bukan `dotnet run` agar output build tidak muncul
pada koneksi. Jika registri Anda tidak menyediakan versi Inspector yang ditetapkan,
gunakan rilis sumber yang cocok, bukan versi yang lebih lama.

Ikuti [panduan build dari sumber Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
hingga pemeriksaan versi. Dalam sesi PowerShell tersebut, `$inspector` menyimpan
jalur absolut ke file CLI yang telah dibangun. Kembali ke root repositori ini,
lalu cantumkan alat server pertama dan panggil `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

Daftar tersebut memuat `add`; pemanggilan mengembalikan teks `Sum 6`. Untuk HTTP, jalankan sampel
HTTP terlebih dahulu dan ganti argumen executable dan DLL dengan
`http://127.0.0.1:3001/mcp --transport http`. Gunakan nama alat `add_numbers`;
teks hasilnya adalah `6`. Output JSON CLI membungkus data alat di dalam `result`.
Perintah-perintah ini tidak memeriksa UI Inspector interaktif.

## Pemindaian dependensi native

Untuk memeriksa proyek dan paket yang menjadi dependensinya, gunakan sesi
PowerShell yang sama seperti pada langkah 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Baca output pemindai serta kode keluarnya. Perintah yang berhasil tetap dapat
melaporkan paket yang rentan; sumber advisori yang tidak tersedia bukan berarti pemindaian
bersih.

## Periksa pemahaman Anda

Mengapa pemanggilan model tiruan tidak menjalankan alat? Pengujian dijalankan tanpa
persetujuan interaktif, sehingga klien menolak pemanggilan yang diusulkan.

## Ringkasan dan langkah berikutnya

Pemeriksaan lokal menghubungkan klien sungguhan ke sampel tanpa memanggil model
aktif. Kembali ke [Pengujian dan debugging](../../08-testing/README.md) untuk
memilih pemeriksaan bagi server Anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->