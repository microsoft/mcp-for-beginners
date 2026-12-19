# C# kalkulator melalui HTTP

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C resmi# SDK 2.4.1.

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15) dan klona repositori lengkap. SDK adalah sekumpulan alat dan
pustaka untuk membangun perangkat lunak. Pengujian otomatis menggunakan helper yang sama dengan
Modul 03, jadi menyalin hanya direktori ini tidak cukup.

Ini adalah salah satu opsi dalam [pelajaran implementasi praktis](../../README.md),
diperkirakan memerlukan 60–120 menit, tidak termasuk penyiapan dan unduhan. Selesaikan terlebih dahulu
[server pertama](../../../03-GettingStarted/01-first-server/README.md) pelajaran
dan pelajari cara menjalankan proyek .NET.
Anda akan menjalankan kalkulator melalui HTTP, memanggil alat-alatnya, dan mengidentifikasi
kontrol tambahan yang diperlukan untuk akses jarak jauh.

Tidak seperti server yang diluncurkan melalui masukan standar/keluaran (`stdio`), contoh ini
mendengarkan secara lokal melalui HTTP. Transport jaringan tidak dengan sendirinya membuat server
aman untuk diekspos dari jarak jauh.

Proyek `src/Calculator` menggunakan kembali alat aritmetika dari contoh sebelumnya
dan menambahkan `next_five_prime_numbers`. Ini menggunakan `ModelContextProtocol.AspNetCore`
untuk menangani permintaan HTTP. Helper pemeriksa bilangan prima bersifat privat, bukan
diekspos sebagai alat. Alat prima menerima angka awal hingga 1,000,000;
nilai yang lebih besar menghasilkan error alat. Input negatif memulai pencarian dari 2.
Setiap permintaan memeriksa paling banyak 1,000 kandidat dan mendukung pembatalan, sehingga
input ekstrem tidak dapat menyebabkan pencarian tanpa batas.

Berbagai [Aspire](https://aspire.dev/get-started/what-is-aspire/) proyek
mengatur server lokal dan menyediakan dasbor. Aspire tidak diwajibkan
untuk menjalankan kalkulator secara langsung.

Discovery memungkinkan klien mengetahui apa yang didukung server. SDK menangani
proses discovery dan permintaan independen: setiap permintaan membawa detail protokol dan
HTTP yang diperlukan `Mcp-Method`/`Mcp-Name` header. Header adalah informasi
yang dilampirkan pada permintaan HTTP. Protokol saat ini tidak membentuk suatu
sesi pada tingkat koneksi.

## Bangun dan uji tanpa Azure

Dari direktori root repositori:

```powershell
dotnet build 04-PracticalImplementation/samples/csharp/Calculator.sln --configuration Debug
if ($LASTEXITCODE -ne 0) { throw "Build failed" }
dotnet run --project 04-PracticalImplementation/samples/csharp/tests/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

Pengujian memeriksa aritmetika dan menggunakan klien SDK resmi melalui HTTP loopback,
yang tetap berjalan di komputer Anda. Pengujian menemukan server, mencantumkan dan memanggil setiap
tool, serta memeriksa kesalahan dan header HTTP. Pengujian juga memeriksa kolom cache, yang
menjelaskan apakah klien boleh menggunakan kembali hasil. Server tidak menyediakan
resource atau prompt.

Rangkaian pengujian dijalankan `Calculator` secara langsung, lalu memulai Aspire AppHost dan
mengulangi pemeriksaan melalui alamat HTTP yang ditetapkan untuknya.

Jika Anda menggunakan SDK portabel, atur `DOTNET_HOST_PATH` ke file executable-nya, `DOTNET_ROOT` ke direktori instalasinya, lalu tambahkan direktori tersebut di awal `PATH`. Proses anak Aspire memanggil `dotnet`; `DOTNET_ROOT` saja tidak menentukan executable SDK. Jangan ubah konfigurasi yang berlaku di seluruh mesin `PATH`.

Ringkasan yang diharapkan:

```text
PASS Aspire-managed calculator: dynamic endpoint and complete MCP HTTP checks.
PASS Module 04: calculator units, standalone and Aspire HTTP MCP tools, protocol 2026-07-28.
```

Untuk menjalankan kalkulator saja tanpa Aspire, gunakan perintah ini dari direktori ini:

```shell
dotnet run --project src/Calculator --launch-profile http
```

Alamat default-nya adalah `http://127.0.0.1:5058/mcp`. Server hanya menerima
nama Host dan alamat lokal yang dikonfigurasi. Sebuah `Origin` header mengidentifikasi
skema, host, dan port halaman yang memulai permintaan browser. Sebuah permintaan
dapat tidak menyertakan `Origin`; jika menyertakannya, nilainya harus cocok dengan skema dan
alamat permintaan. Ini adalah demo lokal tanpa autentikasi. Sebelum menerapkannya secara jarak jauh, tambahkan
otorisasi dan
kebijakan origin yang sesuai. Atur `AllowedHosts` ke nama host penerapan Anda
alih-alih `*`.

Biarkan terminal tetap terbuka saat pengujian dan tekan Ctrl+C untuk menghentikan server. Jika
port sedang digunakan, hentikan proses lain atau konfigurasi
port loopback yang berbeda, lalu gunakan port yang sama di klien Anda. Jika build melaporkan
kesalahan SDK, periksa `dotnet --list-sdks` untuk mengetahui SDK yang diperlukan.

## Mulai server secara lokal

1. Di terminal, buka `04-PracticalImplementation/samples/csharp` direktorinya.
1. Jalankan perintah berikut untuk memulai server:

   ```bash
   dotnet watch run --project ./src/AppHost --launch-profile http
   ```

   Profil `http` tidak memerlukan sertifikat HTTPS. Untuk menggunakan profil default `https` sebagai gantinya, percayai terlebih dahulu sertifikat pengembangan .NET dengan `dotnet dev-certs https --trust`.

1. Buka dasbor Aspire menggunakan tautan masuk yang dicetak di terminal.
   Dalam **Sumber daya** daftar, catat URL endpoint untuk `calc-mcp`. Port
   dapat berbeda dari port server mandiri.

   ![Tangkapan layar dasbor Aspire yang menampilkan kalkulator yang sedang berjalan dan endpoint-nya.](../../../../../translated_images/id/dotnet-aspire-dashboard.0a7095710e9301e9.webp)

## Uji Streamable HTTP dengan MCP Inspector

Gunakan [Node.js 26.14.0](https://nodejs.org/) serta
[CLI Inspector yang dibangun dari kode sumber](../../README.md#inspector-cli-setup). Dengan
kalkulator mandiri sedang berjalan, buka terminal PowerShell kedua, atur
`INSPECTOR_CLI` seperti dijelaskan dalam penyiapan tersebut, lalu jalankan:

```powershell
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/list --protocol-era modern --connect-timeout 15000 --format json
node $env:INSPECTOR_CLI "http://127.0.0.1:5058/mcp" --transport http --method tools/call --tool-name next_five_prime_numbers --tool-arg startNumber=10 --protocol-era modern --connect-timeout 15000 --format json
```

Daftar tersebut memuat lima alat; panggilan utama menghasilkan `[11,13,17,19,23]`.
Gunakan endpoint dasbor yang sebenarnya dan tambahkan `/mcp` jika menguji Aspire
sebagai gantinya. Jika koneksi gagal, pastikan server berjalan dan
port-nya cocok.

## Uji dengan GitHub Copilot Chat di VS Code

Saat server mandiri berjalan, pilih harness Copilot di VS Code.
Jalankan **Chat: Open Customizations**, pilih **MCP Servers**, lalu **Add Server**.
Pilih server HTTP dan masukkan `http://127.0.0.1:5058/mcp`. Pilih
workspace-root `.mcp.json` sebagai tujuan jika ditawarkan, atau **Global** >
**Copilot Global** untuk konfigurasi pribadi Anda.

Sebagai alternatif, tambahkan entri ini ke `mcpServers` objek di root ruang kerja
`.mcp.json` atau konfigurasi pengguna Copilot Anda. Pertahankan entri yang sudah ada;
lihat [referensi konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk lokasi file dan penyiapan:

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

Versi yang lebih lama `.vscode/mcp.json` menggunakan yang dikelola editor `servers` format untuk
Kompatibilitas lokal; definisi yang memenuhi syarat dapat diteruskan ke Copilot, tetapi
harness Copilot tidak membaca file tersebut secara langsung.

Di chat, minta “3 bilangan prima setelah 6780” dan setujui pemanggilan tool jika
diminta. Periksa nilai yang dikembalikan: tool mengembalikan lima bilangan prima, jadi
asisten harus memilih tiga yang pertama. Jika tool tidak tersedia, pastikan
server sedang berjalan dan periksa status server di **MCP Servers**.
Menambahkan konfigurasi saja tidak memastikan bahwa pemanggilan tool berfungsi.
Anda juga dapat meminta tujuh bilangan prima setelah 111, atau bertanya bagaimana membagi 24 permen
secara merata di antara tiga anak, lalu periksa tool mana yang digunakan asisten.

## Pertimbangkan deployment Azure

Pengujian lokal tidak melakukan deployment ke Azure atau menjalankan panggilan cloud langsung. Deployment
dapat menimbulkan biaya. Konfigurasikan otorisasi sebelum demo ini dapat diakses publik
dan verifikasi perilaku cloud secara terpisah.

Contoh yang disertakan `azure.yaml` menjelaskan deployment Azure Container Apps, tetapi
contoh lokal tidak menyediakan autentikasi atau otorisasi jarak jauh.
Jangan publikasikan begitu saja atau gunakan URL deployment contoh sebagai milik Anda. Ikuti
panduan [daftar periksa deployment jarak jauh](../../README.md#secure-a-remote-deployment),
konfigurasikan dan verifikasikan kontrol akses, serta atur pembersihan resource sebelum
melakukan provisioning.

## Apa berikutnya?

**Periksa:** Apakah alamat HTTP mengizinkan pemanggil menggunakan alat-alat ini? Tidak.
HTTP membawa permintaan; server yang dapat diakses dari jarak jauh juga perlu
mengautentikasi pemanggil dan mengotorisasi operasi mereka.

Server HTTP mengekspos alat aritmetika secara lokal; HTTP saja tidak mengamankannya
untuk pengguna jarak jauh. Kembali ke [latihan pelajaran](../../README.md#exercise)
atau lanjutkan ke [praktik terbaik](../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->