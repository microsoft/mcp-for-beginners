# Periksa pelayan bengkel

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector ialah klien pilihan untuk menyenaraikan dan memanggil
keupayaan pelayan. Gunakannya dengan [Makmal 2–4](../README.md#learning-path) selepas
memasang persekitaran Python modul. Anda memerlukan Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, dan akses kepada repositori sumber serta npm.
Pastikan Inspector berasingan daripada kebergantungan masa jalan pelayan Python.
Prosedur ini menggunakan sumber rasmi pada revisi kekal
`20660ba5501e9a2637f46301782fdb4c595cad7e`, berteg `2.18.0`.

Binaan sumber ini mengelakkan kebergantungan pada ketersediaan pakej Inspector yang sepadan dalam pendaftaran. Jika semakan atau pemasangan kebergantungan gagal, selesaikan
masalah itu sebelum meneruskan dan bukannya menggantikannya dengan Inspector versi lebih lama.
Jalankan daripada direktori Module 10 dalam PowerShell. Jika daftar keluar Windows anda

## Bina CLI rasmi

menghampiri had panjang laluan maksimum, gunakan laluan daftar keluar yang lebih pendek:
Jangkakan

```powershell
node --version
git clone --branch 2.18.0 --depth 1 `
    https://github.com/modelcontextprotocol/inspector.git .inspector
$revision = git -C .inspector rev-parse HEAD
if ($revision -ne "20660ba5501e9a2637f46301782fdb4c595cad7e") {
    throw "Unexpected Inspector source revision"
}
Push-Location .inspector
$crossSpawn = "https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$crossSpawn" `
    overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
if ($LASTEXITCODE -ne 0) { throw "Inspector overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector root install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector dependency review required" }
Push-Location .\clients\cli
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI install failed" }
npm run build
if ($LASTEXITCODE -ne 0) { throw "Inspector CLI build failed" }
Pop-Location
Pop-Location
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
node $inspector --version
```

. Revisi sumber kekal tetap. Penggantian kebergantungan setempat yang dinyatakan dengan jelas mengekalkan pin sumber rasmi cross-spawn 7.1.1 yang tidak berubah bagi bengkel `2.18.0`serta pin shell-quote, dan mengemas kini minimatch. Kemas kini kunci yang skopnya terhad itu merekodkan integriti artifaknya sebelum
; kekalkan
fail kunci setempat yang terhasil. Pemasangan menyekat skrip kitar hayat; binaan ialah
langkah eksplisit yang telah disemak. Jangan jalankan `npm ci`atau longgarkan semakan integriti
untuk menjayakan persediaan. Audit yang gagal atau tidak tersedia memerlukan semakan, bukannya dakwaan bahawa semuanya bersih. Gunakan pendaftaran npm yang diluluskan jika pendaftaran rasmi tidak dapat
dicapai. `npm audit fix` Jalankan ketiga-tiga makmal melalui stdio
Tetapkan
kepada
persekitaran pengesahan modul

## Jalankan dari Module 10, bukan direktori

dokumentasi ini: `$python` Era moden menggunakan [, bukan](../README.md#install-and-test-the-complete-module).
. Jangkakan hasil pelayar `inspector` merangkumi

```powershell
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
$browser = ".\lab2\code\browser_server.py"
$weather = ".\lab3\code\weather_mcp\src\__init__.py"
$github = ".\lab4\code\github_mcp_server\src\__init__.py"
node $inspector $python $browser stdio --method tools/list @modern
node $inspector $python $browser stdio --method tools/call `
    --tool-name inspect_lesson_page @modern
node $inspector $python $weather stdio --method tools/call `
    --tool-name get_weather --tool-arg location=Seattle @modern
node $inspector $python $weather stdio --method resources/list @modern
node $inspector $python $weather stdio --method resources/read `
    --uri weather://guide @modern
node $inspector $python $weather stdio --method prompts/list @modern
node $inspector $python $weather stdio --method prompts/get `
    --prompt-name weather_report --prompt-args location=Seattle @modern
node $inspector $python $github stdio --method tools/list @modern
```

, dan hasil cuaca mengenal pasti cuaca sintetik untuk Seattle. Inspector menormalkan hasil CLI dan mungkin menggugurkan `server/discover`; ujian SDK sebenar mengesahkan medan mentah itu. Contoh editor `initialize`Git
sengaja menyenaraikan alat tanpa memberikan kesan sampingan. Ujian `MCP browser lesson`terpencil
menguji pengklonan sebenar bagi lekapan sementara dan merekodkan pelancaran editor.
`resultType: "complete"`Mulakan satu pelayan pada satu masa menggunakan perintahnya yang didokumenkan. Dalam terminal lain, kembali ke Module 10 dan tetapkan
serta/sekali lagi, kemudian
jalankan:
[Ulang untuk pelayan pelayar, cuaca dan editor Git. Hentikan setiap pendengar](../lab4/code/github_mcp_server/README.md#debug-and-test)
sebelum menggunakan semula portnya. Periksa pengepala penghalaan dan metadata dalam ujian HTTP

## SDK sebenar

; respons HTTP 200 sahaja `http` tidak membuktikan pematuhan protokol.
UI web pilihan dan penyahpepijatan visual `$inspector` Binaan CLI sahaja di atas tidak merangkumi UI web atau pelancar. Untuk membinanya `$modern` daripada sumber disahkan yang sama, pasang subprojeknya dan jalankan skrip binaan huluan:
Buka URL setempat penuh yang dicetak oleh Inspector, termasuk sebarang token. Pastikan token dan proksi kekal peribadi, sambungkan ke titik akhir

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

gelung balik, senaraikan keupayaan dan panggil alat lekapan. Jangan nyahdayakan pengesahan Inspector atau dedahkan proksi kepada umum./Penggantian web berasingan daripada penggantian akar kerana npm menganggap direktori itu sebagai projek berasingan. Jika UI pilihan tidak tersedia, gunakan perintah CLI di atas. Hentikan pelancar dan pelayan apabila selesai.
Penyelesaian masalah
[Jika revisi sumber berbeza, berhenti dan semak teg serta sumber rangkaian.](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py)Jika pemasangan atau audit gagal, semak kebergantungan atau ralat pendaftaran yang dilaporkan; jangan pintas semakan.
Jika klien tidak dapat bersambung melalui HTTP, sahkan bahawa pelayan sedang berjalan pada URL yang dipaparkan dan tiada proses lain menggunakan port tersebut.

## Kembali ke

Makmal 2
Makmal 3
, atau

```powershell
Push-Location .inspector
Push-Location .\clients\web
npm pkg set "overrides.cross-spawn=$crossSpawn" overrides.minimatch=11.0.10 `
    overrides.glob=14.0.7 overrides.ws=8.23.0
if ($LASTEXITCODE -ne 0) { throw "Inspector web overrides failed" }
npm install --package-lock-only --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web lock update failed" }
npm ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector web install failed" }
npm audit --audit-level=low
if ($LASTEXITCODE -ne 0) { throw "Inspector web dependency review required" }
Pop-Location
npm --prefix .\clients\launcher ci --ignore-scripts
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher install failed" }
npm run build:web
if ($LASTEXITCODE -ne 0) { throw "Inspector web build failed" }
npm run build:launcher
if ($LASTEXITCODE -ne 0) { throw "Inspector launcher build failed" }
node .\clients\launcher\build\index.js --web --protocol-era modern `
    --transport http --server-url http://127.0.0.1:3001/mcp
Pop-Location
```

Makmal 4
Semakan
Jika revisi sumber berbeza, berhenti dan semak teg serta sumber rangkaian.
Jika pemasangan atau audit gagal, semak kebergantungan atau ralat pendaftaran yang dilaporkan; jangan pintas semakan.

Jika klien tidak dapat bersambung melalui HTTP, sahkan bahawa pelayan sedang berjalan pada URL yang dipaparkan dan tiada proses lain menggunakan port tersebut.
Kembali ke
Makmal 2

## Makmal 3

- , atau
- Makmal 4
  Semakan
- Jika revisi sumber berbeza, berhenti dan semak teg serta sumber rangkaian.
  Jika pemasangan atau audit gagal, semak kebergantungan atau ralat pendaftaran yang dilaporkan; jangan pintas semakan.

Jika klien tidak dapat bersambung melalui HTTP, sahkan bahawa pelayan sedang berjalan pada URL yang dipaparkan dan tiada proses lain menggunakan port tersebut. [Kembali ke](../lab2/README.md), [Makmal 2](../lab3/README.md)Makmal 3
[Makmal 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->