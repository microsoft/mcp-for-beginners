# Server HTTP Streamable .NET

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan SDK C resmi# 2.4.1.

Jalankan server kalkulator lokal melalui HTTP Streamable.

## Yang akan Anda pelajari

Menemukan dan memanggil alat penjumlahan pada server HTTP.

## Prasyarat

Gunakan [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) dan [Node.js 26.14.0 LTS](https://nodejs.org/) (untuk Inspector 2.18.0).
Jalankan perintah di bawah dari direktori ini.
Tinjau [pelajaran HTTP Streamable](../../README.md).

SDK melayani permintaan tanpa status menggunakan `server/discover`, metadata versi dan kapabilitas per permintaan, serta `resultType` field. Klien HTTP saat ini mengirim `Mcp-Method` dan, untuk pemanggilan alat, `Mcp-Name`; tidak ada jabat tangan inisialisasi atau sesi protokol.

## -1- Instal dependensi

```bash
dotnet restore
```

## -2- Jalankan contoh

```bash
dotnet run
```

Server secara default terikat pada `127.0.0.1:3001` dan melayani MCP melalui Streamable
HTTP di `/mcp`. Daftar izin Host default hanya mengizinkan nama loopback dan
alamat. Permintaan tanpa header `Origin` akan diterima; header yang diberikan
`Origin` harus sama persis dengan skema dan otoritas permintaan. Demo lokal ini
tidak memiliki autentikasi. Tambahkan HTTPS dan otorisasi, serta konfigurasikan
`AllowedHosts` untuk nama host penerapan Anda sebelum mengeksposnya dari jarak jauh.

## -3- Uji contoh

Mulai terminal terpisah sebelum menjalankan perintah di bawah untuk (memastikan server masih berjalan).

Saat server berjalan di satu terminal, buka terminal lain dan jalankan perintah berikut:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Perintah ini seharusnya memulai server web dengan antarmuka visual yang memungkinkan Anda menguji contoh.

> Pilih **HTTP Streamable** sebagai jenis transportasi dan tetapkan URL ke `http://127.0.0.1:3001/mcp`.

Setelah server terhubung: 

- coba tampilkan daftar alat dan jalankan `add_numbers`, dengan argumen 2 dan 4, Anda akan melihat hasil 6.

> [!NOTE]
> Metode C# dipanggil `AddNumbers`; SDK MCP C# menerbitkannya dalam snake_case sebagai `add_numbers`.

### Pengujian dalam mode CLI

Anda dapat meluncurkannya langsung dalam mode CLI dengan menjalankan perintah berikut:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Daftar tersebut seharusnya mencakup `add_numbers` dengan input bilangan bulat `a` dan `b`. Respons lengkap
juga menyertakan `resultType`, `ttlMs`, dan `cacheScope`.

Untuk memanggil alat, ketik:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Hasil alat seharusnya berisi `3`.

> [!TIP]
> Baca selengkapnya tentang [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Pengujian protokol otomatis

Dari klona repositori lengkap, ikuti [petunjuk pengujian .NET](../../../tests/dotnet/README.md). Rangkaian pengujian ini memeriksa penemuan, pencantuman, `add_numbers`, kesalahan versi yang tidak didukung, header metadata HTTP, ketiadaan sesi protokol, serta penolakan origin yang tidak tepercaya, host yang tidak tercantum, dan stream GET mandiri.

Jika registry npm Anda tidak memiliki rilis Inspector yang dipatok versinya,
petunjuk pengujian tertaut menjelaskan cara membangunnya dari kode sumber. Tetap gunakan
`--protocol-era modern` untuk menghindari nilai default lama CLI.

## Pemecahan masalah

Jika Inspector tidak dapat terhubung, pastikan server berjalan di port 3001 dan
Anda telah memilih HTTP Streamable dengan endpoint yang ditampilkan di atas.

## Periksa pemahaman Anda

Apakah demo loopback ini mengautentikasi pemanggil? Tidak. Tambahkan otorisasi yang sesuai
dan kontrol penerapan sebelum membuatnya tersedia dari jarak jauh.

## Ringkasan

Server lokal menangani pemanggilan alat kalkulator melalui HTTP Streamable.

## Selanjutnya

Lanjutkan dengan [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->