# Uji sampel .NET secara setempat

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ia menggunakan C# SDK 2.4.1 rasmi.

## Perkara yang akan dipelajari

Gunakan rujukan peringkat pertengahan pilihan ini bersama
[Pengujian dan penyahpepijatan](../../08-testing/README.md).
Ia termasuk dalam anggaran 45–90 minit pelajaran itu, tidak termasuk persediaan.
Anda akan membina sampel, menjalankan satu pemeriksaan setempat merentas lima pelayan, dan membezakan
hasil alat daripada ujian model langsung.

## Prasyarat

Lengkapkan [Pelayan pertama .NET](../../01-first-server/solution/dotnet/README.md).
Untuk mengulang kaji klien, alat dan pengangkutan, lihat
[Konsep teras](../../../01-CoreConcepts/README.md).
Gunakan klon repositori penuh, PowerShell 7 dan
[SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Runtime sahaja tidak boleh membina sampel.

Jika SDK tiada dalam `PATH`tetapkan `DOTNET_HOST_PATH` kepada fail boleh laksananya dan `dotnet`
kepada `DOTNET_ROOT` direktori pemasangannya.

## Cara pemeriksaan ini berfungsi

Satu *ujian asas* memeriksa beberapa operasi penting dari hujung ke hujung. Ujian ini memulakan
pemasangan Debug yang telah dikompil (fail DLL), menemukan ciri setiap pelayan dan
memanggil alatnya. Pengganti setempat menjawab permintaan model; tiada kelayakan
awan diperlukan.

## Bina dan jalankan

### Langkah 1: Bina sampel

Dari akar repositori, jalankan blok PowerShell ini:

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

### Langkah 2: Jalankan ujian asas

Dalam terminal yang sama, jalankan:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Dua baris terakhir bagi larian yang berjaya ialah:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Jika PowerShell tidak dapat mencari SDK, jalankan `& $dotnet --list-sdks` dan cari
`10.0.404`. Jika fail DLL tiada, ulang langkah 1 dari akar repositori:
pelancar mencari `bin/Debug/net10.0`, bukannya binaan Release.

## Perkara yang diliputi oleh ujian

Klien meminta `2026-07-28` tanpa beralih kepada versi yang lebih lama.
Klien menggunakan `server/discover` untuk mengetahui perkara yang disokong oleh setiap pelayan, `tools/list`
untuk menyenaraikan alatnya dan `tools/call` untuk memanggil setiap alat. Ujian ini turut memeriksa
jenis hasil, maklumat cache, susunan yang konsisten dan ralat versi
yang tidak disokong (`-32022`). Permintaan HTTP membawa maklumat penghalaannya sendiri;
ia tidak memerlukan jabat tangan pemulaan legasi atau pengepala sesi.

Ujian unit aritmetik memeriksa kalkulator secara langsung, termasuk nombor perdana
dan pembahagian dengan sifar. Klien asas mesti mencetak `Result: Sum 4`. Bagi
klien model, pengganti meminta untuk memanggil `add`; tanpa kelulusan interaktif,
klien menolak panggilan itu sebelum menghantarnya kepada pelayan MCP.

Pelancar juga mengkompil `02-client/client_example_csharp.cs`
dalam projek sementara dan melaksanakannya terhadap pelayan stdio sebenar.

Tiga pemeriksaan kontrak menetapkan tingkah laku SDK yang mungkin berubah akibat peningkatan versi.
Setiap satunya menjalankan pelayan dan klien dalam proses yang sama, kemudian membaca JSON pada wayar:

- **Tetapan protokol.** Klien dengan `McpClientOptions.ProtocolVersion` ditetapkan kepada
  `2026-07-28` menghantar versi itu dalam setiap permintaan `_meta`. Berhadapan dengan pelayan
  yang hanya menyokong `2025-11-25`, ia gagal dan bukannya beralih kepada
  `initialize`.
- **Output berstruktur boleh nol.** Satu `null` ahli yang diwajibkan oleh skema output alat
  ditulis sebagai `null`, dan hasil skalar `null` diterima. Skema yang tidak membenarkan
  akan menolaknya. `null` Kandungan beranotasi
- **Kandungan.** audiens dan keutamaan `annotations` (serta) pautan sumber
  pergi-balik. Peranan audiens yang tidak diketahui akan ditolak. `icons` Pemeriksaan nullable dan beranotasi gagal pada C

SDK 2.4.0, yang menggugurkan ahli# required
dan memulangkan `null` untuk kandungan beranotasi. Versi `-32603` 2.4.1 membetulkan kedua-duanya.
Pelayan ini mengiklankan alat, bukannya sumber atau prom. Set ini tidak

memeriksa panggilan awan langsung, Docker, penggunaan, editor interaktif atau penerbitan
secara natif
membina boleh laksana kendiri (Tiada kelayakan atau perkhidmatan berbayar diperlukan.).
Pemeriksaan Inspector CLI

## Untuk memeriksa sendiri hasil individu, gunakan Node.js 26.14.0 LTS dan

Inspector 2.18.0
[Langkah pilihan ini berasingan daripada ujian SDK.](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Hantarkan

untuk menguji protokol pelajaran ini. Lancarkan DLL yang telah dikompil dan bukannya `--protocol-era modern` supaya output binaan tidak muncul
pada sambungan. Jika pendaftaran anda tidak mempunyai versi Inspector yang dipinkan, `dotnet run` gunakan keluaran sumber yang sepadan dan bukannya versi yang lebih lama.
Ikuti
panduan binaan sumber Inspector

hingga pemeriksaan versi. Dalam sesi PowerShell itu, [menyimpan](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
laluan mutlak bagi fail CLI yang dibina. Kembali ke akar repositori ini, `$inspector` kemudian senaraikan alat pelayan pertama dan panggil
Penyenaraian itu mengandungi
; panggilan itu memulangkan teks `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

. Bagi HTTP, mulakan sampel `add`HTTP terlebih dahulu dan gantikan argumen boleh laksana dan DLL dengan `Sum 6`. Gunakan nama alat
teks hasilnya ialah
`http://127.0.0.1:3001/mcp --transport http`. Output JSON CLI membungkus data alat dalam `add_numbers`;
Arahan ini tidak memeriksa UI Inspector interaktif. `6`Imbasan kebergantungan natif `result`.
Untuk memeriksa projek dan pakej yang menjadi kebergantungannya, gunakan sesi PowerShell yang sama seperti dalam langkah 1:

## Baca output pengimbas serta kod keluarnya. Arahan yang berjaya masih boleh

melaporkan pakej yang terdedah; sumber nasihat keselamatan yang tidak tersedia bukan bermakna
imbasan bersih.

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Semak pemahaman anda
Mengapa panggilan model olok-olok itu tidak menjalankan alat? Ujian dijalankan tanpa
kelulusan interaktif, jadi klien menolak panggilan yang dicadangkan itu.

## Ringkasan dan langkah seterusnya

Pemeriksaan setempat menghubungkan klien sebenar kepada sampel tanpa memanggil model
langsung. Kembali ke

## Pengujian dan penyahpepijatan

untuk
memilih pemeriksaan bagi pelayan anda sendiri. [??](../../08-testing/README.md) ??
??

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->