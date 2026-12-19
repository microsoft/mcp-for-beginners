# Sapaan MCP yang dilindungi OAuth

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
dan MCP Java SDK 2.2.0. Temukan versi Spring Boot di [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Tahap 3 · Menengah · Perkiraan 60–120 menit**, di luar penyiapan,
pengunduhan, dan penyediaan cloud. Selesaikan terlebih dahulu [Keamanan Modul 02](../../02-Security/README.md)
dan [autentikasi sederhana](../../03-GettingStarted/11-simple-auth/README.md).

OAuth memungkinkan klien memperoleh token akses untuk sumber daya yang dilindungi. Di sini
sumber daya tersebut adalah endpoint MCP, dan audiens token mengidentifikasi
endpoint tersebut. Contoh ini menggunakan pemberian kredensial klien untuk program yang bertindak
atas namanya sendiri; contoh ini tidak menunjukkan pengguna yang masuk.
Token akses adalah JSON Web Token (JWT): sekumpulan klaim yang ditandatangani, termasuk
penerbit, audiens yang dituju, dan izin. Cakupan menyebutkan izin
yang diminta oleh klien.

Sang **penerbit** adalah server otorisasi yang menerbitkan token. Sebuah
**token bearer** disajikan oleh klien untuk mengakses sumber daya yang dituju,
jadi rahasiakan. Metadata sumber daya yang dilindungi memberi tahu klien sumber daya mana yang dilindungi
dan di mana menemukan server otorisasinya.

> [!WARNING]
> Ini adalah contoh pembelajaran mesin-ke-mesin lokal, bukan penyedia identitas
> produksi. Klien dan token disimpan di memori, dan kunci penandatanganan berubah
> saat startup. Jangan pernah menerapkan rahasia klien bersama atau yang dikontrol versi sumber.

## Yang akan dipelajari

- Menerbitkan token akses dengan pemberian kredensial klien OAuth.
- Menemukan metadata sumber daya yang dilindungi menggunakan RFC 9728.
- Meminta token untuk sumber daya MCP menggunakan `resource` parameter dari RFC 8707.
- Memvalidasi penerbit, audiens, dan cakupan JWT `mcp.access` pada permintaan MCP.
- Memanggil alat MCP sungguhan menggunakan SDK resmi dan autentikasi bearer.

Alat `hello` MCP tersedia di `/mcp`. Tidak ada sesi atau jabat tangan saat startup
. SDK menyediakan metadata per permintaan dan header HTTP.

## Penyiapan

Buka PowerShell di `05-AdvancedTopics\mcp-oauth2-demo`. Tetapkan
`OAUTH_CLIENT_SECRET` ke nilai lokal yang unik dan jangan masukkan ke berkas sumber
atau riwayat shell. Masukkan nilainya saat diminta:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` menampilkan pengaturan;
Spring Boot tidak otomatis memuat berkas `.env` .

```powershell
mvn clean verify
```

Pengujian menyediakan rahasia lokal sementara, memulai port lokal acak, memperoleh
token, lalu menggunakan SDK resmi untuk menemukan dan memanggil alat sapaan.
Tidak ada kredensial Azure atau penyedia otorisasi eksternal yang digunakan.
Build seharusnya diakhiri dengan `BUILD SUCCESS`. Jika Maven atau Java tidak ditemukan,
instal versi yang tercantum di atas lalu buka kembali terminal; jika build gagal,
baca kesalahan Maven pertama, jangan lanjutkan ke perintah server.

## Jalankan secara lokal

Dari direktori ini, dengan `OAUTH_CLIENT_SECRET` yang sudah ditetapkan:

```powershell
mvn spring-boot:run
```

Layanan terikat ke `127.0.0.1:8081`. Transport MCP hanya mengizinkan header Host dan Origin
loopback. Token bearer yang tidak ada menghasilkan 401 dengan
`WWW-Authenticate` tantangan yang tertaut ke metadata sumber daya yang dilindungi:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Di terminal PowerShell lain, tetapkan nilai lokal yang sama `OAUTH_CLIENT_SECRET`,
lalu minta token tanpa menuliskannya ke berkas:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Server otorisasi menolak indikator sumber daya yang tidak ada atau berbeda.
Server sumber daya hanya menerima JWT yang ditandatangani dengan kunci demo ini, dengan
penerbit yang dikonfigurasi, sumber daya MCP sebagai audiens, dan cakupan yang diwajibkan.

`OAuthMcpProtocolTest.java` menunjukkan cara melampirkan token ke setiap permintaan
SDK resmi:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Panggil `client.discover()`, `client.tools().list()`, lalu
`client.tool("hello").arguments(Map.of()).call()`. Sapaannya adalah
`Hello from MCP OAuth2 Demo!`; hasil alat memiliki `resultType: "complete"`.
Sumber daya dan prompt kosong.

Dengan nilai yang sama di memori `$token`, periksa sapaan melalui Inspector:
Langkah opsional ini memerlukan Node.js **26.14.0** dan akses jaringan untuk memperoleh
paket Inspector yang ditentukan.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Tentukan era protokol secara eksplisit dan jangan masukkan token ke berkas atau
kontrol versi. `--stored-auth-only` mencegah proses masuk interaktif yang tidak diharapkan; perintah ini
memberikan token bearer secara langsung, bukan menggunakan OAuth melalui browser.
Harapkan `Hello from MCP OAuth2 Demo!` dalam hasil alat yang selesai. Jika Anda mendapatkan
401, periksa apakah server sedang berjalan, kedua terminal menggunakan rahasia yang sama,
dan token diminta untuk `http://127.0.0.1:8081/mcp`. Hentikan server
dengan Ctrl+C setelah selesai.

## Uji pemahaman Anda

Mengapa token akses untuk API lain tidak memadai di sini? Server
memeriksa audiens token terhadap sumber daya MCP miliknya sendiri. Contoh lokal
ini memvalidasi batas tersebut; contoh ini tidak membangun layanan identitas produksi.

## Kontainer

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Kontainer menggunakan Java 25. Port host yang dipublikasikan tetap terbatas pada loopback.
Eksekusi kontainer terpisah dari pengujian Maven. Jalankan di terminal
tempat `OAUTH_CLIENT_SECRET` masih ditetapkan, lalu hentikan dengan Ctrl+C.

Setelah latihan lokal atau kontainer opsional, hapus variabel dan
pengaturan lingkungan di setiap terminal PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Masuk produksi dan interaktif

Gunakan server otorisasi OAuth 2.1 eksternal untuk klien interaktif, dengan
kode otorisasi ditambah PKCE, pemeriksaan penerbit, kunci persisten, token terikat
sumber daya berumur singkat, dan kredensial terkelola. Pemberian kredensial klien pada contoh ini
tidak menerapkan proses masuk browser, PKCE, CIMD, atau DCR.
Pendaftaran Klien Dinamis (DCR) mendaftarkan klien ke server
otorisasi. Demo ini tidak meneruskan token penyedia model ke server MCP.
PKCE mengikat kode otorisasi ke klien yang memintanya; metode S256
menghasilkan tantangan menggunakan fungsi hash SHA-256. CIMD
(Dokumen Metadata ID Klien) menjelaskan klien melalui metadata yang dipublikasikan.
Pelajaran [Entra](../mcp-security-entra/README.md) menjelaskan alur interaktif
secara lebih rinci.

Jika mengubah alamat lokal, konfigurasikan `DEMO_OAUTH_ISSUER` dan
`DEMO_OAUTH_RESOURCE` secara konsisten dengan permintaan token dan metadata, lalu
tinjau daftar izin HTTP. Jangan paparkan server otorisasi dalam proses ini
sebagai layanan produksi. Alur Entra ID langsung, penyedia eksternal, deployment Azure
dan kontainer tetap merupakan validasi terpisah yang bergantung pada kredensial.

Lihat [persyaratan otorisasi terkini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Langkah berikutnya

**Sebelumnya:** [autentikasi sederhana](../../03-GettingStarted/11-simple-auth/README.md) ·
**Berikutnya:** [Microsoft Entra ID dan otorisasi MCP](../mcp-security-entra/README.md).
Desain [deployment Azure](./apimoauth.md) adalah peninjauan lanjutan yang bersifat opsional.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->