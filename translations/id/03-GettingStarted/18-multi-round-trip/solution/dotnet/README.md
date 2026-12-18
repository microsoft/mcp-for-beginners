# Input multi-putaran dengan .NET

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari `InputRequiredException`, status terlindungi berbatas waktu, dan SDK
penangan elisitasi yang meminta keputusan nyata dari pengguna. Baca
[batas identitas dan pemutaran ulang](../../README.md#protect-continuation-state).

## Prasyarat dan penyiapan

Gunakan .NET SDK 10.0.404 dan Python 3.13.17 untuk runner pengujian pustaka standar.
Di direktori ini:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` dan `ModelContextProtocol.AspNetCore` ditetapkan ke
2.4.1, dengan target `net10.0`. Batas minimum dukungan SDK adalah 2.0.0; sampel ini menggunakan
target repositori yang lebih baru. Kompilasi memperlakukan peringatan sebagai kesalahan.

## Jalankan

```powershell
dotnet run --no-build -- --client
```

Harapkan `input_required: original request has ended`ketik `brief` saat
diminta, lalu harapkan `complete: brief note about MCP`Ulangi dengan `decline`
atau `cancel`; harapkan tidak ada catatan. SDK menggemakan status dan mencoba lagi hanya setelah
penangan mengembalikan keputusan pengguna.

Untuk HTTP, biarkan server ini tetap berjalan:

```powershell
dotnet run --no-build -- --http
```

Di terminal lain:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interaksinya sama. Hentikan server dengan Ctrl+C.

## Verifikasi

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Harapkan lima pengujian berhasil dan alat `preview_note` Pengujian menjalankan dan menghentikan
servernya sendiri. Inspector memeriksa penemuan; pengujian klien SDK menjalankan
seluruh proses bolak-balik. Lihat [sumber API dan bukti](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->