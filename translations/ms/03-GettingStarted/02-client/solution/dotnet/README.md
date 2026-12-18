# Klien kalkulator .NET

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C# SDK 2.4.1.

Jalankan klien yang memulakan pelayan kalkulator .NET setempat.

## Perkara yang akan anda pelajari

Temui pelayan dan panggil alat tambahannya melalui stdio.

## Prasyarat

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Gunakan klon repositori penuh dan jalankan arahan dari direktori ini.
Rujuk [pelajaran klien pertama](../../README.md).

Klien menetapkan `McpClientOptions.ProtocolVersion` kepada `2026-07-28`, yang menghalang penggunaan sandaran kepada jabat tangan legasi. SDK menemui pelayan dan menghantar metadata versi serta keupayaan bersama setiap permintaan.

## -1- Bina pelayan

Klien memulakan pelayan yang telah dikompil daripada
[server](../server/README.md) projek bersebelahan, jadi bina projek itu dahulu:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Pasang kebergantungan

```bash
dotnet restore
```

## -3- Jalankan sampel

```bash
dotnet run
```

Klien menyenaraikan `add` alat dan melaporkan `Result: Sum 4`. Mesej log pelayan
juga mungkin muncul pada stderr.

## Ujian automatik

Daripada klon repositori penuh, ikuti [arahan ujian .NET](../../../tests/dotnet/README.md). Suite ini menjalankan klien ini dan menyemak `Result: Sum 4` selain respons protokol pelayan.

## Penyelesaian masalah

Jika klien tidak dapat memulakan pelayan, bina `server` projek bersebelahan seperti yang
ditunjukkan di atas dan semak versi SDK. Kemudian jalankan klien dari direktori ini.

## Uji pemahaman anda

Mengapa pelayan perlu dibina dahulu? Klien ini memulakan himpunan pelayan yang telah dikompil.

## Ringkasan

Klien melancarkan pelayan, menemui alatnya dan memanggilnya.

## Langkah seterusnya

Teruskan dengan [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->