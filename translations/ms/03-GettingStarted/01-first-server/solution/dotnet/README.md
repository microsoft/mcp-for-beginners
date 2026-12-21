# Pelayan .NET pertama

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C rasmi# SDK 2.4.1.

Jalankan pelayan .NET setempat yang menyediakan alat tambah.

## Perkara yang akan dipelajari

Mulakan pelayan melalui stdio dan periksa alatnya.

## Prasyarat

Gunakan [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Untuk Inspector 2.18.0, pasang [Node.js 26.14.0 LTS](https://nodejs.org/).
Jalankan arahan di bawah dari direktori ini.
Rujuk [pelajaran pelayan pertama](../../README.md).

SDK mengendalikan `server/discover`, metadata versi dan keupayaan bagi setiap permintaan, serta `resultType` medan. Ujian automatik menetapkan versi protokol supaya ia tidak boleh beralih secara senyap kepada jabat tangan yang lebih lama.

## -1- Pasang kebergantungan

```bash
dotnet restore
```

## -2- Jalankan contoh

```bash
dotnet run
```

Pelayan menggunakan pengangkutan stdio: ia menunggu klien pada stdin dan menulis mesej lognya ke stderr. Tekan `Ctrl+C` untuk menghentikannya.

## -3- Uji contoh

Inspector memulakan salinan pelayannya sendiri, jadi anda tidak perlu membiarkan pelayan daripada langkah 2 terus berjalan. Jalankan arahan berikut:

Bina dahulu, kemudian lancarkan pelayan yang telah dikompil supaya pemulihan pakej atau output binaan tidak mengganggu protokol:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Ini sepatutnya memulakan pelayan web dengan antara muka visual yang membolehkan anda menguji contoh.

Setelah pelayan disambungkan, cuba senaraikan alat dan jalankan `add`, dengan argumen 2 dan 4, anda sepatutnya melihat `Sum 6` dalam hasilnya.

### Pengujian dalam mod CLI

Anda boleh melancarkannya terus dalam mod CLI dengan menjalankan arahan berikut:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

Senarai itu sepatutnya merangkumi `add` dan argumen integernya `a` dan `b`. Respons penuh merangkumi medan protokol seperti
, dan `resultType`, `ttlMs`, serta
`cacheScope`. Log pelayan juga mungkin muncul pada stderr.

> [!NOTE]
> Kaedah C# dipanggil `Add`, tetapi SDK C MCP menerbitkan nama alat dalam# , jadi alat itu dipanggil snake_casedalam snake_case `add`.

Untuk memanggil alat, taip:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Hasil alat sepatutnya mengandungi `Sum 3`.

> [!TIP]
> Baca lebih lanjut tentang [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Ujian protokol automatik

Daripada klon repositori penuh, ikuti [arahan ujian .NET](../../../tests/dotnet/README.md). Arahan itu membina pelayan ini dan memeriksa penemuan, penyenaraian alat, `add`, serta penolakan versi protokol yang tidak disokong.

Jika pendaftaran npm anda tidak mengandungi keluaran Inspector yang ditetapkan,
arahan ujian yang dipautkan menerangkan cara membinanya daripada kod sumber. Kekalkan
`--protocol-era modern` untuk mengelakkan tetapan lalai legasi CLI.

## Penyelesaian masalah

Jika Inspector tidak dapat memulakan pelayan, semak bahawa `dotnet build` telah selesai dan
DLL yang dikompil wujud pada laluan yang ditunjukkan di atas.

## Semak pemahaman anda

Mengapa perlu membina sebelum memulakan Inspector? Melancarkan pelayan yang telah dikompil mengelakkan
output binaan daripada dimasukkan ke dalam strim protokol stdio.

## Ringkasan

Inspector memulakan pelayan dan memanggil alat tambahnya melalui stdio.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->