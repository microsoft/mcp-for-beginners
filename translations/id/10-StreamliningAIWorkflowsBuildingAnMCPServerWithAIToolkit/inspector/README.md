# Inspeksi server workshop

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

MCP Inspector adalah klien opsional untuk mencantumkan dan memanggil
kemampuan server. Gunakan bersama [Lab 2–4](../README.md#learning-path) setelah
memasang lingkungan Python modul. Anda memerlukan Inspector **2.18.0**,
Node.js **26.14.0 LTS**, Git, dan akses ke repositori sumber serta npm.
Pisahkan Inspector dari dependensi runtime server Python.
Prosedur ini menggunakan sumber resmi pada revisi yang tidak dapat diubah
`20660ba5501e9a2637f46301782fdb4c595cad7e`, diberi tag `2.18.0`.

Build dari sumber ini menghindari ketergantungan pada ketersediaan paket Inspector yang cocok di registry. Jika peninjauan dependensi atau instalasi gagal, selesaikan
masalah tersebut sebelum melanjutkan, alih-alih menggantinya dengan Inspector versi lebih lama.
masalah tersebut sebelum melanjutkan, alih-alih menggantinya dengan Inspector versi lebih lama.

## Bangun CLI resmi

Jalankan dari direktori Module 10 di PowerShell. Jika checkout Windows Anda
mendekati batas panjang jalur maksimum, gunakan jalur checkout yang lebih pendek:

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

Harapkan `2.18.0`. Revisi sumber tetap tidak berubah. Override dependensi lokal yang eksplisit
mempertahankan pin sumber resmi cross-spawn 7.1.1 yang tidak berubah untuk workshop
serta pin shell-quote, dan memperbarui minimatch. Pembaruan lock yang cakupannya sempit
mencatat integritas artefaknya sebelum `npm ci`; pertahankan
lockfile lokal yang dihasilkan. Instalasi menonaktifkan skrip lifecycle; build dilakukan sebagai
langkah eksplisit yang telah ditinjau. Jangan jalankan `npm audit fix` atau melonggarkan pemeriksaan integritas
agar penyiapan berhasil. Audit yang gagal atau tidak tersedia perlu ditinjau, bukan diklaim bersih.
Gunakan registry npm yang disetujui jika registry resmi tidak
dapat dijangkau.

## Jalankan ketiga lab melalui stdio

Atur `$python` ke [lingkungan validasi modul](../README.md#install-and-test-the-complete-module).
Jalankan dari Module 10, bukan dari `inspector` direktori dokumentasi ini:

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

Era modern menggunakan `server/discover`, bukan `initialize`. Hasil browser diharapkan
menyertakan `MCP browser lesson`, dan hasil cuaca mengidentifikasi
cuaca sintetis untuk Seattle. Inspector menormalisasi hasil CLI dan dapat menghilangkan amplop wire milik
`resultType: "complete"`; pengujian real-SDK memverifikasi field mentah tersebut. Contoh
Git/editor
sengaja hanya mencantumkan alat tanpa memberikan efek samping. Pengujian
[terisolasi](../lab4/code/github_mcp_server/README.md#debug-and-test)
menjalankan proses cloning aktual terhadap fixture sementara dan merekam peluncuran editor.

## Uji Streamable HTTP

Mulai satu server setiap kali menggunakan `http` perintah yang didokumentasikan. Di terminal lain,
kembali ke Module 10 dan atur `$inspector` serta `$modern` lagi, lalu
jalankan:

```powershell
$inspector = (Resolve-Path .\.inspector\clients\cli\build\index.js).Path
$modern = @("--protocol-era", "modern", "--connect-timeout", "15000")
node $inspector http://127.0.0.1:3001/mcp --transport http `
    --method tools/list @modern
```

Ulangi untuk server browser, cuaca, dan editor/Git. Hentikan setiap listener
sebelum menggunakan kembali portnya. Periksa header routing dan metadata pada
[pengujian HTTP real-SDK](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/tests/test_protocol.py); respons HTTP 200 saja
tidak membuktikan kesesuaian protokol.

## UI web opsional dan debugging visual

Build yang hanya CLI di atas tidak menyertakan UI web atau launcher. Untuk membangunnya
dari sumber terverifikasi yang sama, instal subproyeknya dan jalankan skrip build
upstream:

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

Buka URL lokal lengkap yang dicetak Inspector, termasuk token apa pun. Jaga agar
token dan proxy tetap privat, sambungkan ke endpoint loopback
, cantumkan kemampuan, dan panggil tool fixture. Jangan menonaktifkan
autentikasi Inspector atau mengekspos proxy ke publik.

Override web terpisah dari override root karena npm memperlakukan
direktori itu sebagai proyek terpisah. Jika UI opsional tidak tersedia,
gunakan perintah CLI di atas. Hentikan launcher dan server setelah selesai.

## Pemecahan masalah

- Jika revisi sumber berbeda, berhenti dan periksa tag serta sumber jaringan.
- Jika instalasi atau audit gagal, tinjau dependensi atau kesalahan registry yang
  dilaporkan; jangan melewati pemeriksaan.
- Jika klien tidak dapat tersambung melalui HTTP, pastikan server berjalan di
  URL yang ditampilkan dan tidak ada proses lain yang menggunakan port tersebut.

Kembali ke [Lab 2](../lab2/README.md), [Lab 3](../lab3/README.md), atau
[Lab 4](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->