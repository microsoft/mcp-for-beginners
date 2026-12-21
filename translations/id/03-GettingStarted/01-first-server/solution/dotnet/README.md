# Server .NET pertama

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C# SDK 2.4.1.

Jalankan server .NET lokal yang menyediakan alat penjumlahan.

## Yang akan Anda pelajari

Mulai server melalui stdio dan periksa alatnya.

## Prasyarat

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Untuk Inspector 2.18.0, instal [Node.js 26.14.0 LTS](https://nodejs.org/).
Jalankan perintah di bawah ini dari direktori ini.
Tinjau [pelajaran server pertama](../../README.md).

SDK menangani `server/discover`, metadata versi dan kemampuan per permintaan, serta `resultType` kolom.

## -1- Instal dependensi

```bash
dotnet restore
```

## -2- Jalankan contoh

```bash
dotnet run
```

Server menggunakan transport stdio: server menunggu klien melalui stdin dan menulis pesan log ke stderr. Tekan `Ctrl+C` untuk menghentikannya.

## -3- Uji contoh

Inspector memulai salinan servernya sendiri, jadi Anda tidak perlu membiarkan server dari langkah 2 tetap berjalan. Jalankan perintah berikut:

Bangun terlebih dahulu, lalu luncurkan server yang telah dikompilasi agar pemulihan paket atau keluaran build tidak mengganggu protokol:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Ini seharusnya memulai server web dengan antarmuka visual yang memungkinkan Anda menguji contoh ini.

Setelah server terhubung, coba tampilkan daftar alat dan jalankan `add`, dengan argumen 2 dan 4, Anda seharusnya melihat `Sum 6` pada hasilnya.

### Pengujian dalam mode CLI

Anda dapat meluncurkannya langsung dalam mode CLI dengan menjalankan perintah berikut:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Daftar tersebut harus mencakup `add` dan argumen bilangan bulatnya `a` dan `b`. Respons lengkap
mencakup field protokol seperti `resultType`, `ttlMs`, dan
`cacheScope`. Log server juga mungkin muncul di stderr.

> [!NOTE]
> Metode C# dipanggil `Add`, tetapi MCP C# SDK memublikasikan nama alat dalam snake_case, sehingga alat tersebut bernama `add`.

Untuk memanggil alat, ketik:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Hasil alat seharusnya berisi `Sum 3`.

> [!TIP]
> Baca selengkapnya tentang [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Pengujian protokol otomatis

Dari kloning repositori lengkap, ikuti [instruksi pengujian .NET](../../../tests/dotnet/README.md). Instruksi tersebut membangun server ini dan memeriksa penemuan, daftar alat, `add`, serta penolakan terhadap versi protokol yang tidak didukung.

Jika registri npm Anda tidak memiliki rilis Inspector yang dipatok, tautan
instruksi pengujian menjelaskan cara membangunnya dari kode sumber. Pertahankan
`--protocol-era modern` agar tidak menggunakan nilai default CLI yang lama.

## Pemecahan masalah

Jika Inspector tidak dapat memulai server, periksa apakah `dotnet build` telah selesai dan
DLL yang dikompilasi tersedia di jalur yang ditunjukkan di atas.

## Periksa pemahaman Anda

Mengapa perlu membangun sebelum memulai Inspector? Meluncurkan server yang telah dikompilasi menghindari
dimasukkannya keluaran build ke dalam aliran protokol stdio.

## Ringkasan

Inspector memulai server dan memanggil alat penjumlahannya melalui stdio.

## Selanjutnya

Lanjutkan dengan [klien pertama Anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->