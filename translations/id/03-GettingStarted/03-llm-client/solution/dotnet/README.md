# Jalankan contoh ini

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C resmi# SDK 2.4.1.

Jalankan klien .NET yang menghubungkan model ke server kalkulator lokal.

## Yang akan dipelajari

Ubah alat MCP menjadi definisi alat model dan jalankan alat yang dipilih.

## Prasyarat

> [!NOTE]
> Deploy model aktif seperti `gpt-5.1` di Microsoft Foundry dan konfigurasi
> endpoint, kunci API, dan nama deployment-nya.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Gunakan klon repositori lengkap dan jalankan perintah dari direktori ini. Permintaan provider
mungkin dikenai biaya. Prompt aritmetika tetap dan definisi alat
dikirim ke provider model; gunakan contoh yang tidak sensitif jika Anda mengubahnya.
Argumen pemanggilan alat dicetak, jadi tinjau output sebelum membagikannya.

Klien MCP menetapkan versi protokol `2026-07-28` sehingga penemuan dan metadata per permintaan tidak diam-diam beralih ke handshake lama. Klien OpenAI memanggil model secara langsung; contoh ini tidak menggunakan sampling MCP yang dimulai oleh server.

## Bangun server

Klien memulai server .NET yang telah dikompilasi dari `02-client/solution/server`, jadi bangun terlebih dahulu:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Instal pustaka

```sh
dotnet restore
```

Ini menginstal klien OpenAI .NET dan SDK Model Context Protocol.

## Jalankan

```sh
dotnet run
```

Dengan model yang memilih alat `add` , tinjau nama dan argumennya lalu
tekan Enter `y` untuk menyetujui. Penolakan atau input noninteraktif akan gagal dengan aman. Output
dapat menyerupai berikut ini; pilihan dan respons model dapat bervariasi.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klien mencantumkan alat server, memberikan definisinya kepada model,
dan mencetak hasil saat model memilih sebuah alat. Contoh ini tidak mengirim
hasil alat kembali ke model untuk respons lainnya.

## Uji tanpa kredensial cloud

Dari klon repositori lengkap, ikuti [petunjuk pengujian .NET](../../../tests/dotnet/README.md). Rangkaian pengujian menjalankan endpoint model tiruan lokal, memeriksa definisi alat yang dihasilkan, dan memverifikasi bahwa pemanggilan alat noninteraktif ditolak. Tidak ada panggilan cloud dan tidak memerlukan kredensial.

Eksekusi Microsoft Foundry langsung memerlukan kredensial dan deployment aktif.
Mock tidak memvalidasi otorisasi cloud atau ketersediaan model.

## Pemecahan masalah

Jika klien tidak dapat memulai servernya, periksa apakah `dotnet build` telah selesai di
direktori server. Untuk kesalahan provider, periksa endpoint, nama deployment,
dan kunci API di terminal yang sama; jangan bagikan kunci tersebut.

## Periksa pemahaman Anda

Apakah mock offline memverifikasi akses ke deployment cloud Anda? Tidak. Mock ini menguji
klien dan server MCP tanpa membuat permintaan cloud.

## Ringkasan

Klien memberikan definisi alat MCP kepada model dan memanggil server.

## Langkah berikutnya

Lanjutkan dengan [menggunakan server di VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->