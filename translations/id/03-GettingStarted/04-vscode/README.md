# Menggunakan server dari GitHub Copilot Agent mode

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula. **Perkiraan waktu:** 45–90 menit, tidak termasuk penyiapan.
**Prasyarat:** [Buat klien](../02-client/README.md), server MCP lokal
Visual Studio Code, dan ekstensi GitHub Copilot.
Latihan ini menggunakan Node.js 26.14.0 LTS dan klona repositori lengkap.

**Perjalanan:** [Sebelumnya: Klien dengan LLM](../03-llm-client/README.md) |
[Berikutnya: transport stdio](../05-stdio-server/README.md).

Visual Studio Code dengan GitHub Copilot adalah host MCP. Host membuat
klien MCP untuk setiap server, sehingga alat server tersebut tersedia di
editor Anda. Misalnya, server MCP GitHub memungkinkan Anda bekerja dengan GitHub melalui
prompt, alih-alih mengetik setiap perintah di terminal.

## Ringkasan

Pelajaran ini membahas cara menghubungkan server MCP ke sesi Copilot di
Visual Studio Code.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menggunakan server MCP melalui Visual Studio Code.
- Menjalankan kemampuan seperti alat melalui GitHub Copilot.
- Mengonfigurasi Visual Studio Code agar dapat menemukan dan mengelola server MCP Anda.

## Penggunaan

Gunakan antarmuka VS Code untuk menambahkan server ke sesi Copilot. Tinjau perintah dan izin
server sebelum memulainya.

### Contoh antarmuka sebelumnya

Tangkapan layar ini menampilkan antarmuka sebelumnya. Ikuti langkah-langkah saat ini
di bawah untuk sesi Copilot.

![Menu mode chat sebelumnya dengan Agent dipilih.](../../../../translated_images/id/chat-mode-agent.729a22473f822216.webp)
![Pemilih alat sebelumnya yang menampilkan alat server fetch dan memory.](../../../../translated_images/id/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Daftar server sebelumnya yang menampilkan server fetch dan memory yang dihentikan.](../../../../translated_images/id/mcp-list-servers.fce89eefe3f30032.webp)

Mari kita bahas lebih lanjut cara menggunakan antarmuka visual di bagian-bagian berikutnya.

## Pendekatan

Berikut pendekatan yang perlu kita lakukan secara umum:

- Konfigurasikan file untuk menemukan server MCP kita.
- Mulai/Sambungkan ke server tersebut agar server menampilkan kemampuannya.
- Gunakan kemampuan tersebut melalui antarmuka GitHub Copilot Chat.

Bagus, sekarang setelah kita memahami alurnya, mari kita coba menggunakan server MCP melalui Visual Studio Code dengan sebuah latihan.

## Latihan: Menggunakan server

Dalam latihan ini, kita akan mengonfigurasi Visual Studio Code agar dapat menemukan server MCP Anda sehingga bisa digunakan melalui antarmuka GitHub Copilot Chat.

### -1- Buat server

Contoh ini mengasumsikan Anda telah membuka repositori ini di VS Code dan memulai
[server TypeScript pertama](../01-first-server/solution/typescript/README.md).
Buat server itu terlebih dahulu, di folder proyeknya sendiri:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Tambahkan server ke Copilot

1. Dalam sesi chat VS Code, pilih **Copilot** sebagai target sesi.
1. Buka Command Palette, jalankan **MCP: Add Server**, dan pilih **Command
   (stdio)**.
1. Masukkan `node` diikuti jalur absolut ke
   `01-first-server/solution/typescript/build/index.js` file yang telah dibuat di salinan repositori Anda.
   Apit jalur dengan tanda kutip jika mengandung spasi.
1. Beri nama server `hello-mcp`, lalu pilih **Global** > **Copilot Global**.
   Tinjau perintah kepercayaan server sebelum menyetujuinya.

Penyiapan terpandu menggunakan konfigurasi asli Copilot. Format lama
`.vscode/mcp.json` `servers` dikelola oleh editor dan merupakan bagian dari
Local harness yang sudah tidak digunakan lagi; entri yang sudah ada dan memenuhi syarat dapat diteruskan, tetapi
sebaiknya tidak digunakan sebagai setelan bawaan untuk penyiapan Copilot baru. Lihat
[referensi konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk berbagi ruang kerja dan kompatibilitas.

### -3- Jalankan alat

1. Minta Copilot untuk menggunakan alat `hello-mcp` penjumlahan untuk menjumlahkan 22 dan 1.
1. Tinjau dan setujui pemanggilan alat jika diminta. Periksa detail pemanggilan alat
   untuk memastikan bahwa alat tersebut menggunakan `add` alat dan menghasilkan 23.

Jika server tidak dimulai, periksa jalur absolut, pastikan `node` ada di
PATH Anda, dan periksa keluaran server melalui **MCP: List Servers**. Untuk
bantuan lebih lanjut, lihat [Pemecahan masalah MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Tugas

Tambahkan server ke Copilot, panggil alat `add` miliknya, dan periksa hasilnya.
Lalu nonaktifkan server saat Anda tidak lagi membutuhkannya.

## Solusi

[Solusi](./solution/README.md)

## Poin Penting

Berikut poin-poin penting dari bab ini:

- Visual Studio Code dengan GitHub Copilot adalah host yang membuat klien untuk
  setiap server MCP yang disambungkannya.
- Antarmuka GitHub Copilot Chat adalah cara Anda berinteraksi dengan server.
- Konfigurasi asli Copilot berbeda dari format lama yang dikelola editor.
  Jangan masukkan kunci API ke dalam file konfigurasi bersama.

## Periksa pemahaman Anda

Mengapa perlu memeriksa pemanggilan alat selain respons chat? Detail pemanggilan alat
menunjukkan alat MCP mana yang dipanggil dan hasil yang dikembalikannya.

## Contoh

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../samples/csharp/README.md)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../samples/python/README.md)

## Sumber Daya Tambahan

- [Dokumentasi Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Berikutnya

- Berikutnya: [Membuat Server stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->