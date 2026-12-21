# Server stdio MCP - solusi .NET

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C resmi# SDK 2.4.1.

## Ikhtisar

Solusi ini berkomunikasi melalui input dan output standar, bukan membuka listener HTTP. SDK menangani penemuan, metadata versi dan kapabilitas per permintaan, serta `resultType` kolom.

## Yang akan dipelajari

Memulai server stdio dan memeriksa keempat tool-nya.

## Prasyarat

- [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) untuk Inspector 2.18.0
- Pemahaman dasar tentang injeksi dependensi .NET
- Tinjau [pelajaran stdio](../../README.md).

## Petunjuk penyiapan

Jalankan perintah ini dari direktori ini.

### Langkah 1: Pulihkan dependensi

```bash
dotnet restore
```

### Langkah 2: Bangun proyek

```bash
dotnet build
```

## Menjalankan server

Server stdio berjalan dengan cara yang berbeda dari server lama berbasis HTTP. Alih-alih memulai server web, server ini berkomunikasi melalui stdin/stdout:

```bash
dotnet run
```

**Penting**: Server akan tampak macet—ini normal! Server sedang menunggu pesan JSON-RPC dari stdin.
Server mencatat nama dan angka yang diberikan ke stderr. Gunakan contoh yang tidak sensitif
dan tinjau log sebelum membagikannya.

## Menguji server

Untuk pemeriksaan otomatis, ikuti [petunjuk pengujian .NET](../../../tests/dotnet/README.md) dari klon repositori lengkap. Petunjuk tersebut menetapkan versi protokol `2026-07-28` serta menguji penemuan dan keempat tool.

### Metode 1: Menggunakan MCP Inspector (Direkomendasikan)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Ini akan:
1. Meluncurkan server sebagai subproses
2. Membuka antarmuka web untuk pengujian
3. Memungkinkan Anda menguji semua tool server secara interaktif

### Metode 2: Pengujian langsung melalui baris perintah

Daftarkan tool tanpa membuka UI interaktif:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Jika registry npm Anda tidak memuat rilis Inspector yang dipatok versinya,
[petunjuk pengujian .NET](../../../tests/dotnet/README.md) menjelaskan cara
membangunnya dari kode sumber. Pertahankan `--protocol-era modern` agar tidak menggunakan
bawaan lama CLI.

### Tool yang tersedia

Server menyediakan tool berikut:

- **add_numbers(a, b)**: Menjumlahkan dua angka
- **multiply_numbers(a, b)**: Mengalikan dua angka
- **get_greeting(name)**: Membuat sapaan yang dipersonalisasi
- **get_server_info()**: Mendapatkan informasi tentang server

Metode C# disebut `AddNumbers`, `MultiplyNumbers`, dan seterusnya; SDK MCP C# mempublikasikannya dalam snake_case, jadi gunakan nama-nama ini saat memanggil tool.

### Menguji dengan Claude Desktop

Untuk menggunakan server ini dengan Claude Desktop, tambahkan konfigurasi ini ke `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Bangun proyek terlebih dahulu dan gunakan path absolut ke DLL hasil kompilasi, karena Claude
Desktop tidak memulai server dari folder ini. Ini juga memastikan keluaran build
tidak masuk ke aliran protokol stdio.

## Struktur proyek

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Pilihan transport

Aplikasi konsol ini menggunakan `Host.CreateApplicationBuilder()` dan `WithStdioServerTransport()`. Untuk layanan jaringan, gunakan contoh [Streamable HTTP](../../../06-http-streaming/solution/dotnet/README.md), yang menggunakan ASP.NET Core dan `app.MapMcp()`.

**Catatan tentang versi lama:** HTTP+SSE sudah tidak digunakan lagi. Streamable HTTP tetap didukung; transport ini tidak sama dengan pendekatan HTTP+SSE yang sudah tidak digunakan lagi.

## Fitur pengembangan

- **Injeksi dependensi**: Dukungan DI penuh untuk layanan dan pencatatan log
- **Pencatatan log terstruktur**: Pencatatan log yang tepat ke stderr menggunakan `ILogger<T>`
- **Atribut tool**: Definisi tool yang rapi menggunakan `[McpServerTool]` atribut
- **Dukungan asinkron**: Semua tool mendukung operasi asinkron
- **Penanganan kesalahan**: Penanganan kesalahan dan pencatatan log yang baik

## Tips pengembangan

- Gunakan `ILogger` untuk pencatatan log (jangan pernah menulis langsung ke stdout)
- Bangun dengan `dotnet build` sebelum menguji
- Uji dengan Inspector untuk debugging visual
- Semua pencatatan log diarahkan ke stderr: `Program.cs` mengatur `LogToStandardErrorThreshold = LogLevel.Trace` pada pencatat log konsol, yang target bawaannya adalah stdout
- Server menangani sinyal penghentian dengan baik

Solusi ini menunjukkan transport stdio menggunakan .NET dan spesifikasi MCP
terkini.

## Pemecahan masalah

Jika Inspector tidak dapat memulai server, periksa apakah `dotnet build` telah selesai dan
DLL hasil kompilasi tersedia di path yang ditampilkan di atas.

## Uji pemahaman Anda

Mengapa log server harus diarahkan ke stderr? Stdout membawa pesan MCP ke klien.

## Ringkasan

Server menangani pemanggilan tool melalui stdio tanpa membuka port HTTP.

## Berikutnya

Lanjutkan dengan [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->