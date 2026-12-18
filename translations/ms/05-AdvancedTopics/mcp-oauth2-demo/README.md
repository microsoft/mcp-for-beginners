# Ucapan MCP yang dilindungi OAuth

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
dan MCP Java SDK 2.2.0. Cari versi Spring Boot dalam [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Peringkat 3 · Pertengahan · Anggaran 60–120 minit**, tidak termasuk persediaan,
muat turun dan peruntukan awan. Selesaikan dahulu [Modul 02 keselamatan](../../02-Security/README.md)
dan [pengesahan ringkas](../../03-GettingStarted/11-simple-auth/README.md).

OAuth membolehkan klien mendapatkan token akses untuk sumber yang dilindungi. Di sini
sumber itu ialah titik akhir MCP, dan khalayak token mengenal pasti titik
akhir tersebut. Contoh ini menggunakan geran kelayakan klien untuk program yang bertindak
bagi pihaknya sendiri; ia tidak menunjukkan pengguna mendaftar masuk.
Token akses ialah Token Web JSON (JWT): satu set tuntutan yang ditandatangani, termasuk
penerbit, khalayak yang dimaksudkan dan keizinannya. Skop menamakan keizinan
yang diminta oleh klien.

Pelayan **penerbit** ialah pelayan kebenaran yang mengeluarkan token. Token
**pembawa** dikemukakan oleh klien untuk mengakses sumber yang ditujunya,
jadi rahsiakannya. Metadata sumber terlindung memberitahu klien sumber yang
dilindungi dan tempat untuk mencari pelayan kebenarannya.

> [!WARNING]
> Ini ialah sampel pembelajaran mesin-ke-mesin setempat, bukannya penyedia identiti
> untuk produksi. Klien dan token disimpan dalam ingatan, dan kunci tandatangan berubah
> semasa permulaan. Jangan sekali-kali menggunakan rahsia klien kongsi atau yang dikawal versi sumber.

## Perkara yang akan dipelajari

- Keluarkan token akses dengan geran kelayakan klien OAuth.
- Temui metadata sumber terlindung menggunakan RFC 9728.
- Minta token untuk sumber MCP menggunakan `resource` parameter RFC 8707.
- Sahkan penerbit, khalayak dan skop JWT `mcp.access` pada permintaan MCP.
- Panggil alat MCP sebenar menggunakan SDK rasmi dan pengesahan pembawa.

Alat `hello` MCP tersedia di `/mcp`. Tiada sesi atau jabat tangan permulaan
berlaku. SDK membekalkan metadata dan pengepala HTTP bagi setiap permintaan.

## Persediaan

Buka PowerShell dalam `05-AdvancedTopics\mcp-oauth2-demo`. Tetapkan
`OAUTH_CLIENT_SECRET` kepada nilai setempat yang unik, dan jangan masukkannya dalam fail sumber
atau sejarah shell. Masukkan nilai itu apabila diminta:

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` menyenaraikan tetapan;
Spring Boot tidak memuatkan secara automatik `.env` fail.

```powershell
mvn clean verify
```

Ujian membekalkan rahsia setempat sementara, memulakan port setempat rawak, mendapatkan
token, dan menggunakan SDK rasmi untuk menemui serta memanggil alat ucapan.
Tiada kelayakan Azure atau penyedia kebenaran luaran digunakan.
Binaan sepatutnya berakhir dengan `BUILD SUCCESS`. Jika Maven atau Java tidak ditemui,
pasang versi yang disenaraikan di atas dan buka semula terminal; jika binaan gagal,
baca ralat Maven yang pertama dan jangan teruskan ke arahan pelayan.

## Jalankan secara setempat

Dari direktori ini, dengan `OAUTH_CLIENT_SECRET` ditetapkan:

```powershell
mvn spring-boot:run
```

Perkhidmatan mengikat pada `127.0.0.1:8081`. Pengangkutan MCP hanya membenarkan pengepala Host dan Origin
loopback. Token pembawa yang tiada akan menghasilkan 401 dengan cabaran
`WWW-Authenticate` yang memaut ke metadata sumber terlindung:

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Dalam terminal PowerShell yang lain, tetapkan rahsia setempat yang sama `OAUTH_CLIENT_SECRET`,
kemudian minta token tanpa menulisnya ke fail:

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Pelayan kebenaran menolak penunjuk sumber yang tiada atau berbeza.
Pelayan sumber hanya menerima JWT yang ditandatangani dengan kunci demo ini, yang mempunyai
penerbit yang dikonfigurasi, sumber MCP sebagai khalayak dan skop yang diperlukan.

`OAuthMcpProtocolTest.java` menunjukkan cara melampirkan token pada setiap permintaan
SDK rasmi:

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Panggil `client.discover()`, `client.tools().list()`, kemudian
`client.tool("hello").arguments(Map.of()).call()`. Ucapannya ialah
`Hello from MCP OAuth2 Demo!`; hasil alat mempunyai `resultType: "complete"`.
Sumber dan gesaan adalah kosong.

Dengan nilai yang sama dalam ingatan `$token`, semak ucapan melalui Inspector:
Langkah pilihan ini memerlukan Node.js **26.14.0** dan akses rangkaian untuk mendapatkan
pakej Inspector yang dinyatakan.

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Nyatakan era protokol secara eksplisit dan jangan simpan token dalam fail atau kawalan
sumber. `--stored-auth-only` menghalang daftar masuk interaktif yang tidak dijangka; arahan ini
membekalkan token pembawanya secara langsung dan bukannya menggunakan OAuth pelayar.
Jangkakan `Hello from MCP OAuth2 Demo!` dalam hasil alat yang lengkap. Jika anda mendapat
401, semak bahawa pelayan sedang berjalan, kedua-dua terminal menggunakan rahsia yang sama,
dan token diminta untuk `http://127.0.0.1:8081/mcp`. Hentikan pelayan
dengan Ctrl+C apabila selesai.

## Uji pemahaman anda

Mengapakah token akses untuk API lain tidak mencukupi di sini? Pelayan
menyemak khalayak token berbanding sumber MCP miliknya sendiri. Sampel setempat
mengesahkan sempadan itu; ia tidak menyediakan perkhidmatan identiti produksi.

## Bekas

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Bekas ini menggunakan Java 25. Port hos yang diterbitkan kekal terhad kepada loopback.
Pelaksanaan bekas adalah berasingan daripada ujian Maven. Jalankannya dalam terminal
tempat `OAUTH_CLIENT_SECRET` masih ditetapkan, dan hentikannya dengan Ctrl+C.

Selepas latihan setempat atau bekas pilihan, kosongkan pemboleh ubah dan
tetapan persekitaran dalam setiap terminal PowerShell:

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Daftar masuk produksi dan interaktif

Gunakan pelayan kebenaran OAuth 2.1 luaran untuk klien interaktif, dengan
kod kebenaran bersama PKCE, semakan penerbit, kunci berterusan, token terikat sumber yang
berjangka hayat pendek dan kelayakan terurus. Geran kelayakan klien dalam sampel ini
tidak melaksanakan daftar masuk pelayar, PKCE, CIMD atau DCR.
Pendaftaran Klien Dinamik (DCR) mendaftarkan klien dengan pelayan
kebenaran. Demo ini tidak meneruskan token penyedia model kepada pelayan MCP.
PKCE mengikat kod kebenaran kepada klien yang memintanya; kaedah S256
menghasilkan cabaran menggunakan fungsi cincangan SHA-256. CIMD
(Dokumen Metadata ID Klien) menerangkan klien melalui metadata yang diterbitkan.
Pelajaran [Entra](../mcp-security-entra/README.md) menerangkan aliran interaktif
dengan lebih terperinci.

Jika menukar alamat setempat, konfigurasikan `DEMO_OAUTH_ISSUER` dan
`DEMO_OAUTH_RESOURCE` secara konsisten dengan permintaan token dan metadata, serta
semak senarai dibenarkan HTTP. Jangan dedahkan pelayan kebenaran dalam proses ini
sebagai perkhidmatan produksi. Aliran Entra ID langsung, penyedia luaran, penggunaan Azure
dan bekas kekal sebagai pengesahan berasingan yang bergantung pada kelayakan.

Lihat [keperluan kebenaran semasa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Langkah seterusnya

**Sebelumnya:** [pengesahan ringkas](../../03-GettingStarted/11-simple-auth/README.md) ·
**Seterusnya:** [Microsoft Entra ID dan kebenaran MCP](../mcp-security-entra/README.md).
Reka bentuk penggunaan [Azure](./apimoauth.md) ialah ulang kaji lanjutan pilihan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->