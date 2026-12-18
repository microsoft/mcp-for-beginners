# Menjalankan sampel ini

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Klien ini menggunakan model bahasa besar (LLM) dari penyedia: klien mencantumkan alat
server MCP, meneruskannya ke model, dan memanggil alat yang dipilih model.

## Yang akan Anda pelajari

Meneruskan definisi alat MCP ke model dan menjalankan alat yang dipilihnya.

## Prasyarat

Anda memerlukan [Node.js](https://nodejs.org/) 26.14.0 LTS dan deployment model di
Microsoft Foundry (Azure OpenAI). Gunakan rilis LTS Node.js yang didukung.
Jalankan perintah di bawah ini dari direktori ini. Permintaan ke penyedia dapat menimbulkan biaya.

## -1- Instal dependensi

```bash
npm ci
```

## -2- Konfigurasikan Microsoft Foundry

Untuk pemeriksaan luring, jalankan `npm test`. Perintah ini membangun sampel, memalsukan endpoint model di localhost,
dan menguji persetujuan serta penolakan noninteraktif. Ini
tidak memverifikasi deployment Microsoft Foundry yang aktif.

Deploy model aktif seperti `gpt-5.1` di Microsoft Foundry, lalu tetapkan:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Di PowerShell, tetapkan nilai yang sama dengan:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Ganti placeholder dengan nilai Anda sendiri. `AZURE_OPENAI_DEPLOYMENT` adalah
nama deployment, yang mungkin berbeda dari nama model. Jangan commit kunci.
Penyedia menerima prompt dan deskripsi alat. Gunakan contoh yang tidak sensitif
dan tinjau kebijakan penanganan data penyedia Anda.

## -3- Bangun sampel

```bash
npm run build
```

## -4- Jalankan klien

```sh
npm run client
```

Klien memulai server (`build/index.js`) melalui input standar dan
output (stdio) dan keluar setelah selesai. Anda akan melihat hasil yang mirip dengan:
Jika model memilih alat, tinjau nama dan argumennya, lalu masukkan `y` untuk
menyetujui tindakan tersebut. Penolakan atau input noninteraktif akan gagal dengan aman. Model mungkin
merespons tanpa memilih alat.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Sampel ini mencetak hasil alat; sampel ini tidak mengirimkan hasil tersebut kembali ke
model untuk mendapatkan jawaban akhir. Log mencakup argumen dan hasil alat, jadi gunakan
input yang tidak sensitif dan tinjau log sebelum membagikannya.

## Pemecahan masalah

Jika klien melaporkan bahwa `AZURE_OPENAI_ENDPOINT` dan
`AZURE_OPENAI_API_KEY` diperlukan, tetapkan keduanya di terminal tempat Anda menjalankan
klien. Jika deployment tidak ditemukan, periksa endpoint dan
`AZURE_OPENAI_DEPLOYMENT` agar sesuai dengan deployment Foundry Anda.

## Periksa pemahaman Anda

Apakah pengujian luring membuktikan bahwa deployment Foundry Anda berfungsi? Tidak. Pengujian ini memalsukan endpoint
model dan tidak memeriksa otorisasi cloud.

## Ringkasan

Model memilih alat dan klien MCP menjalankannya.

## Langkah selanjutnya

Lanjutkan dengan [menggunakan server di VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->