# Menjalankan sampel ini

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Klien ini menggunakan model bahasa besar (LLM) daripada pembekal: ia menyenaraikan
alat pelayan MCP, menghantarkannya kepada model dan memanggil alat yang dipilih oleh model.

## Perkara yang akan anda pelajari

Hantarkan takrif alat MCP kepada model dan jalankan alat yang dipilihnya.

## Prasyarat

Anda memerlukan [Node.js](https://nodejs.org/) 26.14.0 LTS dan penggunaan model dalam
Microsoft Foundry (Azure OpenAI). Gunakan keluaran LTS Node.js yang disokong.
Jalankan perintah di bawah dari direktori ini. Permintaan kepada penyedia mungkin dikenakan caj.

## -1- Pasang kebergantungan

```bash
npm ci
```

## -2- Konfigurasikan Microsoft Foundry

Untuk pemeriksaan luar talian, jalankan `npm test`. Perintah ini membina sampel, meniru titik akhir model
pada localhost, dan menguji kelulusan serta penolakan bukan interaktif. Ini
tidak mengesahkan penggunaan Microsoft Foundry secara langsung.

Gunakan model aktif seperti `gpt-5.1` dalam Microsoft Foundry, kemudian tetapkan:

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Dalam PowerShell, tetapkan nilai yang sama dengan:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Gantikan pemegang tempat dengan nilai anda sendiri. `AZURE_OPENAI_DEPLOYMENT` ialah
nama penggunaan, yang mungkin berbeza daripada nama model. Jangan serahkan kunci ke repositori.
Penyedia menerima gesaan dan perihalan alat. Gunakan contoh yang tidak sensitif
dan semak dasar pengendalian data penyedia anda.

## -3- Bina sampel

```bash
npm run build
```

## -4- Jalankan klien

```sh
npm run client
```

Klien memulakan pelayan (`build/index.js`) melalui input standard dan
output (stdio) dan keluar apabila selesai. Anda sepatutnya melihat hasil yang serupa dengan:
Jika model memilih alat, semak nama dan argumennya, kemudian masukkan `y` untuk
meluluskannya. Penolakan atau input bukan interaktif akan ditolak secara lalai. Model mungkin
memberikan respons tanpa memilih alat.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Sampel ini mencetak hasil alat; ia tidak menghantar hasil itu kembali kepada
model untuk mendapatkan jawapan akhir. Log mengandungi argumen dan hasil alat, jadi gunakan
input yang tidak sensitif dan semak log sebelum berkongsinya.

## Penyelesaian masalah

Jika klien melaporkan bahawa `AZURE_OPENAI_ENDPOINT` dan
`AZURE_OPENAI_API_KEY` diperlukan, tetapkan kedua-duanya dalam terminal tempat anda menjalankan
klien. Jika penggunaan tidak ditemui, semak titik akhir dan
`AZURE_OPENAI_DEPLOYMENT` dengan penggunaan Foundry anda.

## Uji pemahaman anda

Adakah ujian luar talian membuktikan penggunaan Foundry anda berfungsi? Tidak. Ujian itu meniru titik akhir
model dan tidak menyemak kebenaran awan.

## Ringkasan

Model memilih alat dan klien MCP melaksanakannya.

## Langkah seterusnya

Teruskan dengan [menggunakan pelayan dalam VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->