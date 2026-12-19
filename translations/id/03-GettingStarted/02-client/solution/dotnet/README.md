# Klien kalkulator .NET

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C## SDK 2.4.1.

Jalankan klien yang memulai server kalkulator .NET lokal.

## Yang akan Anda pelajari

Temukan server dan panggil alat penjumlahannya melalui stdio.

## Prasyarat

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Gunakan klona repositori lengkap dan jalankan perintah dari direktori ini.
Tinjau [pelajaran klien pertama](../../README.md).

Klien menetapkan `McpClientOptions.ProtocolVersion` ke `2026-07-28`, yang mencegah fallback ke jabat tangan lama. SDK menemukan server dan mengirim metadata versi dan kapabilitas pada setiap permintaan.

## -1- Bangun server

Klien memulai server yang dikompilasi dari proyek
[server](../server/README.md) , jadi bangun terlebih dahulu:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Instal dependensi

```bash
dotnet restore
```

## -3- Jalankan contoh

```bash
dotnet run
```

Klien mencantumkan alat `add` dan melaporkan `Result: Sum 4`. Log server
juga dapat muncul di stderr.

## Pengujian otomatis

Dari klona repositori lengkap, ikuti [petunjuk pengujian .NET](../../../tests/dotnet/README.md). Rangkaian pengujian menjalankan klien ini dan memeriksa `Result: Sum 4` selain respons protokol server.

## Pemecahan masalah

Jika klien tidak dapat memulai server, bangun proyek `server` saudaranya seperti
yang ditunjukkan di atas dan periksa versi SDK. Lalu jalankan klien dari direktori ini.

## Uji pemahaman Anda

Mengapa server harus dibangun terlebih dahulu? Klien ini memulai assembly server yang telah dikompilasi.

## Ringkasan

Klien meluncurkan server, menemukan alatnya, lalu memanggilnya.

## Selanjutnya

Lanjutkan dengan [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->