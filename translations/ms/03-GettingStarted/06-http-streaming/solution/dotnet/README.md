# Pelayan Streamable HTTP .NET

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan SDK C# 2.4.1.

Jalankan pelayan kalkulator setempat melalui Streamable HTTP.

## Perkara yang akan dipelajari

Temukan dan panggil alat penambahan pada pelayan HTTP.

## Prasyarat

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) dan [Node.js 26.14.0 LTS](https://nodejs.org/) (untuk Inspector 2.18.0).
Jalankan arahan di bawah dari direktori ini.
Baca [pelajaran Streamable HTTP](../../README.md).

SDK menyediakan permintaan tanpa keadaan dengan `server/discover`, metadata versi dan keupayaan bagi setiap permintaan, serta medan `resultType` . Klien HTTP semasa menghantar `Mcp-Method` dan, untuk panggilan alat, `Mcp-Name`; tiada jabat tangan pemulaan atau sesi protokol.

## -1- Pasang kebergantungan

```bash
dotnet restore
```

## -2- Jalankan sampel

```bash
dotnet run
```

Pelayan diikat pada `127.0.0.1:3001` secara lalai dan menyediakan MCP melalui Streamable
HTTP di `/mcp`. Senarai benarkan Host lalai hanya membenarkan nama gelung balik dan alamat
. Permintaan tanpa pengepala `Origin` diterima; jika dibekalkan,
`Origin` mesti sepadan tepat dengan skema dan autoriti permintaan. Demo setempat ini
tidak mempunyai pengesahan. Tambahkan HTTPS dan kebenaran, serta konfigurasikan
`AllowedHosts` untuk nama hos penggunaan anda sebelum mendedahkannya dari jauh.

## -3- Uji sampel

Mulakan terminal berasingan sebelum menjalankan arahan di bawah ((pastikan pelayan masih berjalan)).

Apabila pelayan sedang berjalan dalam satu terminal, buka terminal lain dan jalankan arahan berikut:

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Ini sepatutnya memulakan pelayan web dengan antara muka visual yang membolehkan anda menguji sampel.

> Pilih **Streamable HTTP** sebagai jenis pengangkutan dan tetapkan URL kepada `http://127.0.0.1:3001/mcp`.

Setelah pelayan disambungkan: 

- cuba senaraikan alat dan jalankan `add_numbers`, dengan argumen 2 dan 4, anda sepatutnya melihat 6 dalam hasilnya.

> [!NOTE]
> Kaedah C# dipanggil `AddNumbers`; MCP C# SDK menerbitkannya dalam snake_case sebagai `add_numbers`.

### Pengujian dalam mod CLI

Anda boleh melancarkannya terus dalam mod CLI dengan menjalankan arahan berikut:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

Senarai itu sepatutnya merangkumi `add_numbers` dengan input integer `a` dan `b`. Penuh
respons juga merangkumi `resultType`, `ttlMs`, dan `cacheScope`.

Untuk memanggil alat, taip:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Hasil alat sepatutnya mengandungi `3`.

> [!TIP]
> Baca lebih lanjut tentang [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Ujian protokol automatik

Daripada klon repositori penuh, ikuti [arahan ujian .NET](../../../tests/dotnet/README.md). Suite ini menguji penemuan, penyenaraian, `add_numbers`ralat versi yang tidak disokong, pengepala metadata HTTP, ketiadaan sesi protokol, serta penolakan asal yang tidak dipercayai, hos yang tidak disenaraikan dan strim GET kendiri.

Jika pendaftaran npm anda tidak mengandungi keluaran Inspector yang dipinkan,
arahan ujian yang dipautkan menerangkan cara membinanya daripada kod sumber. Kekalkan
`--protocol-era modern` untuk mengelakkan tetapan lalai legasi CLI.

## Penyelesaian masalah

Jika Inspector tidak dapat bersambung, pastikan pelayan sedang berjalan pada port 3001 dan
anda telah memilih Streamable HTTP dengan titik akhir yang ditunjukkan di atas.

## Semak pemahaman anda

Adakah demo gelung balik ini mengesahkan pemanggil? Tidak. Tambahkan kebenaran yang sesuai
dan kawalan penggunaan sebelum menyediakannya dari jauh.

## Ringkasan

Pelayan setempat mengendalikan panggilan alat kalkulator melalui Streamable HTTP.

## Langkah seterusnya

Teruskan dengan [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->