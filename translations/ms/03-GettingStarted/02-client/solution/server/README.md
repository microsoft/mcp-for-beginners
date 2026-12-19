# Pelayan kalkulator untuk klien .NET

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C# rasmi# SDK 2.4.1.

Bina pelayan kalkulator yang digunakan oleh klien .NET.

## Perkara yang akan dipelajari

Mulakan pelayan stdio dan sambungkannya kepada klien pendamping.

## Prasyarat

Gunakan [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) serta klon repositori penuh.
Semak [pelajaran klien pertama](../../README.md).

## Bina dan jalankan

Daripada direktori ini:

```shell
dotnet build
dotnet run --no-build
```

Pelayan menunggu permintaan stdio dan mencatat log ke stderr. SDK mengendalikan penemuan, metadata protokol bagi setiap permintaan dan sampul hasil. Alatnya `add` menerima argumen integer `a` dan `b`; `a=2, b=4` memulangkan `Sum 6`.

Klien [asas](../dotnet/README.md) memulakan pelayan yang telah dibina secara automatik. Jangan biarkan proses pelayan yang berasingan terus berjalan untuknya.

## Uji

Dari punca repositori, ikuti [arahan ujian .NET](../../../tests/dotnet/README.md). Suit ini menggunakan klien yang ketat untuk menemui pelayan, menyenaraikan dan memanggil `2026-07-28` serta mengesahkan ralat versi yang tidak disokong tanpa jabat tangan pemulaan. `add`dan mengesahkan ralat versi yang tidak disokong tanpa jabat tangan pemulaan.

## Penyelesaian masalah

Jika klien tidak dapat memulakan pelayan, jalankan `dotnet build` dalam direktori ini
dan pastikan SDK .NET 10 dipilih.

## Uji pemahaman anda

Adakah anda memerlukan proses pelayan yang berasingan untuk klien .NET? Tidak. Klien
memulakan pelayan yang telah dikompil secara automatik.

## Ringkasan

Klien pendamping melancarkan pelayan yang telah dikompil ini sebagai subproses.

## Langkah seterusnya

Jalankan [klien .NET asas](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->