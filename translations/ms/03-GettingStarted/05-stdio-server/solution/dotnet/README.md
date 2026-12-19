# Pelayan MCP stdio - penyelesaian .NET

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C rasmi# SDK 2.4.1.

## Gambaran keseluruhan

Penyelesaian ini berkomunikasi melalui input dan output standard dan bukannya membuka pendengar HTTP. SDK ini melaksanakan penemuan, metadata versi dan keupayaan bagi setiap permintaan, serta `resultType` medan.

## Perkara yang akan dipelajari

Mulakan pelayan stdio dan periksa empat alatnya.

## Prasyarat

- [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (masa jalan 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) untuk Inspector 2.18.0
- Pemahaman asas tentang suntikan kebergantungan .NET
- Semak [pelajaran stdio](../../README.md).

## Arahan persediaan

Jalankan arahan ini dari direktori ini.

### Langkah 1: Pulihkan kebergantungan

```bash
dotnet restore
```

### Langkah 2: Bina projek

```bash
dotnet build
```

## Menjalankan pelayan

Pelayan stdio berjalan secara berbeza daripada pelayan lama yang berasaskan HTTP. Daripada memulakan pelayan web, pelayan ini berkomunikasi melalui stdin/stdout:

```bash
dotnet run
```

**Penting**: Pelayan akan kelihatan seperti tergantung - ini perkara biasa! Pelayan sedang menunggu mesej JSON-RPC daripada stdin.
Pelayan merekodkan nama dan nombor yang diberikan ke stderr. Gunakan
contoh yang tidak sensitif dan semak log sebelum berkongsinya.

## Menguji pelayan

Untuk pemeriksaan automatik, ikuti [arahan ujian .NET](../../../tests/dotnet/README.md) daripada klon repositori penuh. Arahan itu menetapkan versi protokol `2026-07-28` serta menguji penemuan dan keempat-empat alat.

### Kaedah 1: Menggunakan MCP Inspector (Disyorkan)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Tindakan ini akan:
1. Melancarkan pelayan anda sebagai subproses
2. Membuka antara muka web untuk pengujian
3. Membolehkan anda menguji semua alat pelayan secara interaktif

### Kaedah 2: Pengujian terus melalui baris perintah

Senaraikan alat tanpa membuka UI interaktif:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Jika registri npm anda tidak mengandungi keluaran Inspector yang dipinkan,
[arahan ujian .NET](../../../tests/dotnet/README.md) menerangkan cara
membinanya daripada kod sumber. Kekalkan `--protocol-era modern` untuk mengelakkan nilai lalai legasi
CLI.

### Alat yang tersedia

Pelayan ini menyediakan alat berikut:

- **add_numbers(a, b)**: Tambah dua nombor
- **multiply_numbers(a, b)**: Darabkan dua nombor
- **get_greeting(name)**: Jana ucapan yang diperibadikan
- **get_server_info()**: Dapatkan maklumat tentang pelayan

C# Kaedah dipanggil `AddNumbers`, `MultiplyNumbers`, dan sebagainya; MCP C# SDK menerbitkannya dalam snake_case, jadi gunakan nama ini apabila anda memanggil alat.

### Menguji dengan Claude Desktop

Untuk menggunakan pelayan ini dengan Claude Desktop, tambahkan konfigurasi ini pada `claude_desktop_config.json`:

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

Bina dahulu dan gunakan laluan mutlak ke DLL yang dikompil, kerana Claude
Desktop tidak memulakan pelayan dari folder ini. Ini juga memastikan output binaan
tidak masuk ke dalam strim protokol stdio.

## Struktur projek

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Pilihan pengangkutan

Aplikasi konsol ini menggunakan `Host.CreateApplicationBuilder()` dan `WithStdioServerTransport()`. Untuk perkhidmatan rangkaian, gunakan contoh [Streamable HTTP yang berasingan](../../../06-http-streaming/solution/dotnet/README.md), yang menggunakan ASP.NET Core dan `app.MapMcp()`.

**Nota legasi:** HTTP+SSE tidak lagi disyorkan. Streamable HTTP masih disokong; ia bukan pengangkutan yang sama seperti pendekatan HTTP+SSE yang tidak lagi disyorkan.

## Ciri pembangunan

- **Suntikan Kebergantungan**: Sokongan DI penuh untuk perkhidmatan dan pengelogan
- **Pengelogan Berstruktur**: Pengelogan yang betul ke stderr menggunakan `ILogger<T>`
- **Atribut Alat**: Takrifan alat yang kemas menggunakan `[McpServerTool]` atribut
- **Sokongan Asinkron**: Semua alat menyokong operasi asinkron
- **Pengendalian Ralat**: Pengendalian ralat dan pengelogan yang lancar

## Petua pembangunan

- Gunakan `ILogger` untuk pengelogan (jangan sekali-kali menulis terus ke stdout)
- Bina dengan `dotnet build` sebelum menguji
- Uji dengan Inspector untuk penyahpepijatan visual
- Semua pengelogan dihantar ke stderr: `Program.cs` menetapkan `LogToStandardErrorThreshold = LogLevel.Trace` pada pengelog konsol, yang sasaran lalainya ialah stdout
- Pelayan mengendalikan isyarat penutupan secara lancar

Penyelesaian ini menunjukkan pengangkutan stdio menggunakan .NET dan spesifikasi MCP
semasa.

## Penyelesaian masalah

Jika Inspector tidak dapat memulakan pelayan, pastikan `dotnet build` telah selesai dan
DLL yang dikompil wujud pada laluan yang ditunjukkan di atas.

## Uji pemahaman anda

Mengapakah log pelayan perlu dihantar ke stderr? Stdout membawa mesej MCP kepada klien.

## Ringkasan

Pelayan mengendalikan panggilan alat melalui stdio tanpa membuka port HTTP.

## Langkah seterusnya

Teruskan dengan [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->