# Teras tanpa keadaan dengan .NET

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari penemuan sebenar, metadata bagi setiap permintaan, pemegang eksplisit dan kebenaran merentas replika. Baca
pengesahan. Baca [pelajaran dan amaran identiti setempat sahaja](../../README.md)
sebelum menjalankan mod HTTP.

## Prasyarat dan persediaan

Gunakan .NET SDK 10.0.404 dan Python 3.13.17 untuk pelari ujian pustaka standard.
Dalam direktori ini:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` dan `ModelContextProtocol.AspNetCore` dipinkan pada
2.4.1, menyasarkan `net10.0`. Paras minimum sokongan SDK ialah 2.0.0; sampel ini menggunakan
sasaran repositori yang lebih baharu. Kompilasi menganggap amaran sebagai ralat.

## Jalankan

```powershell
dotnet run --no-build -- --client
```

Jangkakan `Discovered 2026-07-28`, kedua-dua nama alat dan hasil yang mengandungi `guide`.
Klien meminkan semakan dan melakukan penemuan sebenar tanpa sandaran legasi.

Untuk HTTP, biarkan pelayan ini terus berjalan:

```powershell
dotnet run --no-build -- --http
```

Dalam terminal lain:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Jangkakan hasil JSON yang mengandungi `guide`. Ujian mengesahkan bahawa penciptaan dan
kesinambungan menggunakan replika yang berbeza. Hentikan pelayan dengan Ctrl+C.

## Sahkan

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Jangkakan lima ujian lulus dan dua alat disenaraikan. Ujian melancarkan dan menghentikan pelayan mereka
sendiri. Asal-usul API dan had bukti terdapat dalam [pelajaran](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->