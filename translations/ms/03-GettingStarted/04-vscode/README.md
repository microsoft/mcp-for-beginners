# Menggunakan pelayan daripada GitHub Copilot Agent mode

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula. **Anggaran masa:** 45–90 minit, tidak termasuk persediaan.
**Prasyarat:** [Cipta klien](../02-client/README.md), pelayan MCP setempat
Visual Studio Code dan sambungan GitHub Copilot.
Latihan ini menggunakan Node.js 26.14.0 LTS dan klon repositori penuh.

**Perjalanan:** [Sebelumnya: Klien dengan LLM](../03-llm-client/README.md) |
[Seterusnya: pengangkutan stdio](../05-stdio-server/README.md).

Visual Studio Code dengan GitHub Copilot ialah hos MCP. Hos mencipta
klien MCP untuk setiap pelayan, menjadikan alat pelayan itu tersedia dalam
editor anda. Contohnya, pelayan GitHub MCP boleh membolehkan anda bekerja dengan GitHub melalui
prom, bukannya menaip setiap arahan di terminal.

## Gambaran Keseluruhan

Pelajaran ini merangkumi cara menyambungkan pelayan MCP kepada sesi Copilot dalam
Visual Studio Code.

## Objektif Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menggunakan pelayan MCP melalui Visual Studio Code.
- Menjalankan keupayaan seperti alat melalui GitHub Copilot.
- Mengkonfigurasi Visual Studio Code supaya dapat mencari dan mengurus pelayan MCP anda.

## Penggunaan

Gunakan antara muka VS Code untuk menambahkan pelayan kepada sesi Copilot. Semak arahan dan
kebenaran pelayan sebelum memulakannya.

### Contoh antara muka terdahulu

Tangkapan skrin ini menunjukkan antara muka terdahulu. Ikuti langkah semasa
di bawah untuk sesi Copilot.

![Menu mod sembang terdahulu dengan Agent dipilih.](../../../../translated_images/ms/chat-mode-agent.729a22473f822216.webp)
![Pemilih alat terdahulu yang menyenaraikan alat pelayan fetch dan memory.](../../../../translated_images/ms/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Senarai pelayan terdahulu yang menunjukkan pelayan fetch dan memory dihentikan.](../../../../translated_images/ms/mcp-list-servers.fce89eefe3f30032.webp)

Mari kita bincangkan dengan lebih lanjut cara menggunakan antara muka visual dalam bahagian seterusnya.

## Pendekatan

Begini pendekatan yang perlu kita ambil secara umum:

- Konfigurasikan fail untuk mencari pelayan MCP kita.
- Mulakan/Sambungkan kepada pelayan tersebut supaya ia menyenaraikan keupayaannya.
- Gunakan keupayaan tersebut melalui antara muka GitHub Copilot Chat.

Bagus, sekarang setelah kita memahami alirannya, mari cuba gunakan pelayan MCP melalui Visual Studio Code dalam satu latihan.

## Latihan: Menggunakan pelayan

Dalam latihan ini, kita akan mengkonfigurasikan Visual Studio Code untuk mencari pelayan MCP anda supaya ia boleh digunakan melalui antara muka GitHub Copilot Chat.

### -1- Bina pelayan

Contoh ini mengandaikan anda telah membuka repositori ini dalam VS Code dan memulakan
[Pelayan pertama TypeScript](../01-first-server/solution/typescript/README.md).
Bina pelayan itu terlebih dahulu dalam folder projeknya sendiri:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Tambahkan pelayan kepada Copilot

1. Dalam sesi sembang VS Code, pilih **Copilot** sebagai sasaran sesi.
1. Buka Palet Perintah, jalankan **MCP: Add Server**, dan pilih **Command
   (stdio)**.
1. Masukkan `node` diikuti laluan mutlak kepada
   `01-first-server/solution/typescript/build/index.js` fail binaan dalam salinan kerja anda.
   Letakkan laluan dalam tanda petikan jika ia mengandungi ruang.
1. Namakan pelayan `hello-mcp`, dan pilih **Global** > **Copilot Global**.
   Semak gesaan kepercayaan pelayan sebelum menerimanya.

Persediaan berpandu menggunakan konfigurasi natif Copilot. Format lama
`.vscode/mcp.json` `servers` diurus oleh editor dan tergolong dalam
harness Local yang tidak lagi disyorkan; entri sedia ada yang layak boleh dimajukan, tetapi
tidak sepatutnya digunakan sebagai lalai untuk persediaan Copilot yang baharu. Lihat
[rujukan konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk perkongsian ruang kerja dan keserasian.

### -3- Jalankan alat

1. Minta Copilot menggunakan alat `hello-mcp` addition untuk menambah 22 dan 1.
1. Semak dan luluskan panggilan alat jika diminta. Periksa butiran panggilan alat
   untuk mengesahkan bahawa alat itu menggunakan `add` dan memulangkan 23.

Jika pelayan tidak bermula, semak laluan mutlak, pastikan `node` berada dalam
PATH anda, dan periksa output pelayan melalui **MCP: List Servers**. Untuk
bantuan lanjut, lihat [Penyelesaian masalah MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Tugasan

Tambahkan pelayan kepada Copilot, panggil alat `add` nya, dan periksa hasilnya.
Kemudian nyahdayakan pelayan itu apabila anda tidak lagi memerlukannya.

## Penyelesaian

[Penyelesaian](./solution/README.md)

## Inti Pati

Inti pati bab ini adalah seperti berikut:

- Visual Studio Code dengan GitHub Copilot ialah hos yang mencipta klien untuk
  setiap pelayan MCP yang disambungkannya.
- Antara muka GitHub Copilot Chat ialah cara anda berinteraksi dengan pelayan.
- Konfigurasi natif Copilot berbeza daripada format lama yang diurus oleh editor.
  Jangan letakkan kunci API dalam fail konfigurasi yang dikongsi.

## Uji Pemahaman Anda

Mengapa perlu menyemak panggilan alat selain respons sembang? Butiran panggilan alat
menunjukkan alat MCP yang digunakan dan hasil yang dipulangkannya.

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../samples/csharp/README.md)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../samples/python/README.md)

## Sumber Tambahan

- [Dokumentasi Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Seterusnya

- Seterusnya: [Mencipta Pelayan stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->