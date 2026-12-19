# Server kalkulator untuk klien .NET

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C# SDK 2.4.1 resmi.

Bangun server kalkulator yang digunakan oleh klien .NET.

## Yang akan Anda pelajari

Jalankan server stdio dan hubungkan ke klien pendamping.

## Prasyarat

Gunakan [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) serta klona repositori lengkap.
Tinjau [pelajaran pertama tentang klien](../../README.md).

## Bangun dan jalankan

Dari direktori ini:

```shell
dotnet build
dotnet run --no-build
```

Server menunggu permintaan stdio dan mencatat log ke stderr. SDK menangani penemuan, metadata protokol per permintaan, dan amplop hasil. Fungsi `add` alat menerima argumen bilangan bulat `a` dan `b`; `a=2, b=4` mengembalikan `Sum 6`.

Klien [dasar](../dotnet/README.md) secara otomatis memulai server yang telah dibangun. Jangan biarkan proses server terpisah tetap berjalan saat menggunakannya.

## Pengujian

Dari direktori akar repositori, ikuti [petunjuk pengujian .NET](../../../tests/dotnet/README.md). Rangkaian pengujian menggunakan klien `2026-07-28` yang ketat untuk menemukan server, mencantumkan dan memanggil `add`, serta memverifikasi kesalahan versi yang tidak didukung tanpa jabat tangan inisialisasi.

## Pemecahan masalah

Jika klien tidak dapat memulai server, jalankan `dotnet build` di direktori ini
dan periksa apakah SDK .NET 10 yang dipilih.

## Periksa pemahaman Anda

Apakah Anda memerlukan proses server terpisah untuk klien .NET? Tidak. Klien
secara otomatis memulai server yang telah dikompilasi.

## Ringkasan

Klien pendamping meluncurkan server yang telah dikompilasi ini sebagai subproses.

## Langkah berikutnya

Jalankan [klien .NET dasar](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->