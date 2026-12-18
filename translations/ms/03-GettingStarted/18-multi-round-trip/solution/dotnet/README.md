# Input berbilang pusingan dengan .NET

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari `InputRequiredException`, keadaan terlindung yang terhad tempohnya dan SDK
pengendali elisitasi yang meminta pengguna membuat keputusan sebenar. Baca
[sempadan identiti dan main semula](../../README.md#protect-continuation-state).

## Prasyarat dan persediaan

Gunakan .NET SDK 10.0.404 dan Python 3.13.17 untuk pelancar ujian pustaka standard.
Dalam direktori ini:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` dan `ModelContextProtocol.AspNetCore` dikunci pada
2.4.1, menyasarkan `net10.0`. Versi minimum sokongan SDK ialah 2.0.0; sampel ini menggunakan
sasaran repositori yang lebih baharu. Penyusunan menganggap amaran sebagai ralat.

## Jalankan

```powershell
dotnet run --no-build -- --client
```

Jangkakan `input_required: original request has ended`. Taipkan `brief` apabila
apabila diminta, kemudian jangkakan `complete: brief note about MCP`. Ulangi dengan `decline`
atau `cancel`; jangkakan tiada nota. SDK menggemakan keadaan dan mencuba semula hanya selepas
pengendali memulangkan keputusan pengguna.

Untuk HTTP, biarkan pelayan ini terus berjalan:

```powershell
dotnet run --no-build -- --http
```

Dalam terminal lain:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Interaksinya sama. Hentikan pelayan dengan Ctrl+C.

## Sahkan

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Jangkakan lima ujian lulus dan alat `preview_note` Ujian memulakan dan menghentikan
pelayan mereka sendiri. Inspector menyemak penemuan; ujian klien SDK menguji
perjalanan pergi balik penuh. Lihat [sumber API dan bukti](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->