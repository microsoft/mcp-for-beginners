# Inti stateless dengan .NET

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari penemuan nyata, metadata per permintaan, handle eksplisit, dan lintas-replika untuk
otorisasi. Baca [pelajaran dan peringatan identitas khusus lokal](../../README.md)
sebelum menjalankan mode HTTP.

## Prasyarat dan penyiapan

Gunakan .NET SDK 10.0.404 dan Python 3.13.17 untuk runner pengujian pustaka standar.
Di direktori ini:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` dan `ModelContextProtocol.AspNetCore` ditetapkan pada
2.4.1, dengan target `net10.0`. Batas minimum dukungan SDK adalah 2.0.0; sampel ini menggunakan target repositori yang lebih baru. Kompilasi memperlakukan peringatan sebagai kesalahan.
Kompilasi memperlakukan peringatan sebagai kesalahan.

## Jalankan

```powershell
dotnet run --no-build -- --client
```

Harapkan `Discovered 2026-07-28`, kedua nama alat, dan hasil yang memuat `guide`.
Klien menetapkan revisi dan melakukan penemuan nyata tanpa fallback lama.

Untuk HTTP, biarkan server ini tetap berjalan:

```powershell
dotnet run --no-build -- --http
```

Di terminal lain:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Harapkan hasil JSON yang memuat `guide`. Pengujian memverifikasi bahwa pembuatan dan
kelanjutan menggunakan replika yang berbeda. Hentikan server dengan Ctrl+C.

## Verifikasi

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Harapkan lima pengujian lulus dan dua alat tercantum. Pengujian menjalankan dan menghentikan servernya sendiri.
Asal-usul API dan batasan bukti dijelaskan dalam [pelajaran](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->