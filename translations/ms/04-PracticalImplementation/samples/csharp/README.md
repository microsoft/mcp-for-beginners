# C# kalkulator melalui HTTP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C# SDK rasmi 2.4.1.

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) serta klon repositori penuh. SDK ialah satu set alat dan
pustaka untuk membina perisian. Ujian automatik berkongsi pembantu dengan
Modul 03, jadi menyalin direktori ini sahaja tidak mencukupi.

Ini ialah satu pilihan dalam [pelajaran pelaksanaan praktikal](../../README.md),
dianggarkan mengambil masa 60–120 minit, tidak termasuk persediaan dan muat turun. Mula-mula lengkapkan
[pelayan pertama](../../../03-GettingStarted/01-first-server/README.md) pelajaran
dan pelajari cara menjalankan projek .NET.
Anda akan menjalankan kalkulator melalui HTTP, memanggil alatnya dan mengenal pasti
kawalan tambahan yang diperlukan untuk akses jauh.

Tidak seperti pelayan yang dilancarkan melalui input standard/output (`stdio`), contoh ini
mendengar secara setempat melalui HTTP. Pengangkutan rangkaian tidak dengan sendirinya menjadikan pelayan
selamat untuk didedahkan dari jauh.

Projek `src/Calculator` menggunakan semula alat aritmetik daripada contoh terdahulu
serta menambahkan `next_five_prime_numbers`. Ia menggunakan `ModelContextProtocol.AspNetCore`
untuk mengendalikan permintaan HTTP. Fungsi pembantu semakan primanya bersifat peribadi dan bukannya
didedahkan sebagai alat. Alat semakan nombor perdana menerima nombor permulaan sehingga 1,000,000;
nilai yang lebih besar akan menghasilkan ralat alat. Input negatif memulakan carian dari 2.
Setiap permintaan menyemak paling banyak 1,000 calon dan menyokong pembatalan, jadi
input ekstrem tidak boleh menyebabkan carian tanpa had.

Semua [Aspire](https://aspire.dev/get-started/what-is-aspire/) projek-projek
mengatur pelayan setempat dan menyediakan papan pemuka. Aspire tidak diperlukan
untuk menjalankan kalkulator secara langsung.

Penemuan membolehkan klien mengetahui perkara yang disokong oleh pelayan. SDK mengendalikan
penemuan dan permintaan bebas: setiap permintaan membawa butiran protokol dan
HTTP yang diperlukan `Mcp-Method`/`Mcp-Name` pengepala. Pengepala ialah maklumat
yang dilampirkan pada permintaan HTTP. Protokol semasa tidak mewujudkan
sesi pada peringkat sambungan.

## Bina dan uji tanpa Azure

Dari direktori akar repositori:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Ujian menguji aritmetik dan menggunakan klien SDK rasmi melalui HTTP gelung balik,
yang kekal pada mesin anda. Ujian menemui pelayan, menyenaraikan dan memanggil setiap
alat, serta menyemak ralat dan pengepala HTTP. Ujian juga menyemak medan cache, yang
menerangkan sama ada klien boleh menggunakan semula hasil. Pelayan tidak mendedahkan
sumber atau prompt.

Suite ini melancarkan `Calculator` secara langsung, kemudian memulakan Aspire AppHost dan
mengulangi pemeriksaan melalui alamat HTTP yang ditetapkan kepadanya.

Jika anda menggunakan SDK mudah alih, tetapkan `DOTNET_HOST_PATH` kepada fail boleh lakunya, `DOTNET_ROOT` kepada direktori pemasangannya, dan tambah direktori itu pada permulaan `PATH`. Proses anak Aspire memanggil `dotnet`; `DOTNET_ROOT` sahaja tidak memilih fail boleh laku SDK. Jangan ubah tetapan seluruh mesin `PATH`.

Ringkasan yang dijangka:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Untuk menjalankan kalkulator sahaja tanpa Aspire, gunakan perintah ini dari direktori ini:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Alamat lalai ialah `http://127.0.0.1:5058/mcp`. Pelayan hanya menerima
nama Hos dan alamat setempat yang dikonfigurasikan. Pengepala `Origin` mengenal pasti
skema, hos dan port halaman yang memulakan permintaan penyemak imbas. Permintaan
boleh tidak menyertakan `Origin`; jika menyertakannya, nilai itu mesti sepadan dengan skema permintaan dan
alamat. Ini ialah demo setempat tanpa pengesahan. Sebelum penggunaan pada pelayan jauh, tambahkan
kebenaran dan
dasar asal yang sesuai. Tetapkan `AllowedHosts` kepada nama hos penempatan anda
dan bukannya `*`.

Biarkan terminal terbuka semasa menguji dan tekan Ctrl+C untuk menghentikan pelayan. Jika
port sedang digunakan, hentikan proses lain atau konfigurasikan port lain untuk
gelung balik, kemudian gunakan port yang sama dalam klien anda. Jika binaan melaporkan
ralat SDK, semak `dotnet --list-sdks` untuk SDK yang diperlukan.

## Mulakan pelayan secara tempatan

1. Dalam terminal, pergi ke `04-PracticalImplementation/samples/csharp` direktori.
1. Jalankan perintah berikut untuk memulakan pelayan:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` tidak memerlukan sijil HTTPS. Untuk menggunakan profil lalai `https` sebaliknya, percayai sijil pembangunan .NET terlebih dahulu dengan `dotnet dev-certs https --trust`.

1. Buka papan pemuka Aspire menggunakan pautan log masuk yang dicetak dalam terminal.
   Dalam senarai **Sumber** , perhatikan URL titik akhir bagi `calc-mcp`. Port
   boleh berbeza daripada port pelayan kendiri.

   ![Tangkapan skrin papan pemuka Aspire yang menunjukkan kalkulator sedang berjalan dan titik akhirnya.](../../../../../translated_images/ms/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Uji HTTP Streamable dengan MCP Inspector

Gunakan [Node.js 26.14.0](https://nodejs.org/) dan
[CLI Inspector yang dibina daripada sumber](../../README.md#inspector-cli-setup). Dengan
kalkulator kendiri sedang berjalan, buka terminal PowerShell kedua, tetapkan
`INSPECTOR_CLI` seperti yang diterangkan dalam persediaan itu, dan jalankan:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Senarai tersebut mengandungi lima alat; panggilan utama memulangkan `[11,13,17,19,23]`.
Gunakan titik akhir papan pemuka sebenar dan tambahkan `/mcp` jika menguji Aspire
sebaliknya. Jika sambungan gagal, pastikan pelayan sedang berjalan dan
port sepadan.

## Uji dengan GitHub Copilot Chat dalam VS Code

Dengan pelayan kendiri sedang berjalan, pilih harness Copilot dalam VS Code.
Jalankan **Chat: Buka Penyesuaian**, pilih **Pelayan MCP**, kemudian **Tambah Pelayan**.
Pilih pelayan HTTP dan masukkan `http://127.0.0.1:5058/mcp`. Pilih
workspace-root `.mcp.json` sebagai destinasi apabila ditawarkan, atau **Global** >
**Copilot Global** untuk konfigurasi peribadi anda.

Sebagai alternatif, tambahkan entri ini pada `mcpServers` objek dalam akar ruang kerja
`.mcp.json` atau konfigurasi pengguna Copilot anda. Kekalkan sebarang entri sedia ada;
lihat [rujukan konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk lokasi fail dan persediaan:

```json
{
  "mcpServers": {
    "calc-mcp": {
      "type": "http",
      "url": "http://127.0.0.1:5058/mcp",
      "tools": ["*"]
    }
  }
}
```

Yang lebih lama `.vscode/mcp.json` menggunakan yang diuruskan oleh editor `servers` format untuk
Keserasian setempat; definisi yang layak boleh dimajukan kepada Copilot, tetapi
rangka kerja Copilot tidak membaca fail itu secara langsung.

Dalam chat, minta “3 nombor perdana selepas 6780” dan luluskan panggilan alat jika
diminta. Semak nilai yang dipulangkan: alat itu mengembalikan lima nombor perdana, jadi
pembantu mesti memilih tiga yang pertama. Jika alat itu tidak tersedia, pastikan
pelayan sedang berjalan dan periksa status pelayan dalam **MCP Servers**.
Menambah konfigurasi sahaja tidak mengesahkan bahawa panggilan alat berfungsi.
Anda juga boleh meminta tujuh nombor perdana selepas 111, atau bertanya cara membahagikan 24 gula-gula
sama rata antara tiga orang kanak-kanak, dan periksa alat yang digunakan oleh pembantu.

## Pertimbangkan pelaksanaan Azure

Ujian setempat tidak melakukan deployment ke Azure atau menguji panggilan awan secara langsung. Deployment
boleh dikenakan caj. Konfigurasikan kebenaran sebelum demo ini boleh diakses secara umum
dan sahkan tingkah laku awan secara berasingan.

Yang disertakan `azure.yaml` menerangkan pelaksanaan Azure Container Apps, tetapi
sampel setempat tidak menyediakan pengesahan atau kebenaran jauh.
Jangan terbitkannya seadanya atau gunakan URL pelaksanaan contoh sebagai milik anda. Ikuti
senarai semak [pelaksanaan jauh](../../README.md#secure-a-remote-deployment),
konfigurasikan dan sahkan kawalan akses, serta aturkan pembersihan sumber sebelum
peruntukan.

## Apa seterusnya?

**Semak:** Adakah alamat HTTP membenarkan pemanggil menggunakan alat ini? Tidak.
HTTP membawa permintaan; pelayan yang boleh diakses dari jauh juga perlu
mengesahkan pemanggil dan membenarkan operasi mereka.

Pelayan HTTP mendedahkan alat aritmetik secara setempat; HTTP sahaja tidak menjamin keselamatan
alat tersebut untuk pengguna jarak jauh. Kembali ke [latihan pelajaran](../../README.md#exercise)
atau teruskan ke [amalan terbaik](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->