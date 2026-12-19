# Contoh konfigurasi VS Code

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfigurasikan server lokal untuk Copilot di VS Code, lalu bandingkan format konfigurasi lama yang dikelola editor
tersebut.

## Yang akan Anda pelajari

Tambahkan server stdio dan periksa hasil panggilan alat.

## Prasyarat

Gunakan VS Code dengan Copilot dan [server TypeScript pertama](../../01-first-server/solution/typescript/README.md)
yang dibuat dalam klona repositori lengkap.

## Penyiapan Copilot saat ini

Buat [server TypeScript pertama](../../01-first-server/solution/typescript/README.md).
Dalam sesi Copilot, jalankan **MCP: Add Server**, pilih **Command (stdio)**,
dan masukkan `node` diikuti jalur absolut ke `build/index.js`.
Beri nama `hello-mcp` dan pilih **Global** > **Copilot Global**. Minta Copilot
untuk menggunakan `add` alatnya dan periksa hasil alat tersebut. Lihat [pelajaran](../README.md)
untuk langkah-langkah lengkapnya.

## Contoh konfigurasi lama

Konfigurasi di bawah ini adalah contoh lama yang dikelola editor untuk
Local harness yang sudah tidak digunakan lagi. Entri yang memenuhi syarat dapat diteruskan ke Copilot, tetapi
perintah input khusus Local dalam contoh .NET tidak dapat diteruskan. Lihat
[referensi konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
sebelum menggunakannya kembali.

### mcp.json lama yang dikelola editor

Berikut file yang dapat Anda jadikan referensi, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Salin ke `.vscode` folder di ruang kerja yang Anda buka di VS Code.

Ubah entri server sesuai kebutuhan agar mengarah ke server Anda, termasuk perintah lengkap untuk menjalankannya. Gunakan jalur absolut atau `${workspaceFolder}`: jalur relatif seperti `build/index.js` hanya berfungsi jika ruang kerja yang Anda buka adalah folder server itu sendiri.

Dalam file contoh yang disebutkan di atas, entri server terlihat seperti ini. Diasumsikan bahwa Anda membuka repositori ini sebagai ruang kerja dan memulai server TypeScript dari [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), jadi buat server tersebut terlebih dahulu:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Anda mungkin perlu memasukkan akar repositori GitHub, yang dapat diambil dari perintah, `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

Entri node.js setara dengan menjalankan `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Entri .NET juga dapat menggunakan `${workspaceFolder}` sebagai pengganti `${input:repository-root}` saat Anda membuka repositori sebagai ruang kerja.

- Sesuaikan entri server ini dengan lokasi file server Anda atau dengan kebutuhan untuk memulai server, bergantung pada runtime dan lokasi server yang Anda pilih.

## Gunakan fitur di server lama

- Klik ikon `play` setelah Anda menambahkan *mcp.json* ke folder *.vscode* ,

    Perhatikan ikon alat berubah untuk menunjukkan bertambahnya jumlah alat yang tersedia. Ikon alat terletak tepat di atas kolom obrolan di GitHub Copilot.

## Jalankan alat di antarmuka lama

- Ketik perintah di jendela obrolan yang sesuai dengan deskripsi alat Anda. Misalnya, untuk menjalankan alat `add` ketik sesuatu seperti "tambahkan 3 ke 20".

    Anda akan melihat alat ditampilkan di atas kotak teks obrolan, yang menunjukkan bahwa Anda dapat memilihnya untuk dijalankan, seperti pada gambar ini:

    ![Antarmuka obrolan sebelumnya yang meminta persetujuan untuk menjalankan alat penjumlahan.](../../../../../translated_images/id/vscode-agent.d5a0e0b897331060.webp)

    Memilih alat tersebut akan menghasilkan nilai numerik "23" jika perintah Anda seperti yang disebutkan sebelumnya.

## Pemecahan masalah

Jika Copilot tidak dapat memulai server, periksa apakah server sudah dibuat dan apakah
jalur absolut yang dikonfigurasi mengarah ke `build/index.js`.

## Uji pemahaman Anda

Apa yang dimaksud dengan `${workspaceFolder}` dalam contoh yang dikelola editor? Ini adalah
folder yang Anda buka di VS Code, jadi jalur server harus relatif terhadap folder tersebut. Konfigurasi Copilot native menggunakan format yang berbeda.
folder

## Ringkasan

Penyiapan Copilot saat ini dan konfigurasi lama yang dikelola editor menggunakan
format yang berbeda untuk mendaftarkan server.

## Selanjutnya

Lanjutkan dengan [transport stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->