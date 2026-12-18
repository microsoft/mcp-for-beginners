# Contoh konfigurasi VS Code

Pelajaran ini merujuk kepada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Konfigurasikan pelayan setempat untuk Copilot dalam VS Code, kemudian bandingkan format konfigurasi lama yang diurus editor
.

## Perkara yang akan dipelajari

Tambah pelayan stdio dan semak hasil panggilan alat.

## Prasyarat

Gunakan VS Code dengan Copilot dan [Pelayan pertama TypeScript](../../01-first-server/solution/typescript/README.md)
yang dibina dalam klon repositori penuh.

## Persediaan Copilot semasa

Bina [Pelayan pertama TypeScript](../../01-first-server/solution/typescript/README.md).
Dalam sesi Copilot, jalankan **MCP: Add Server**, pilih **Command (stdio)**,
dan masukkan `node` diikuti laluan mutlak ke `build/index.js`.
Namakan pelayan `hello-mcp` dan pilih **Global** > **Copilot Global**. Minta Copilot
menggunakan `add` alatnya dan semak hasil alat tersebut. Lihat [pelajaran](../README.md)
untuk langkah-langkah lengkap.

## Contoh konfigurasi lama

Konfigurasi di bawah ialah contoh lama yang diurus editor untuk yang telah ditamatkan penggunaannya
Local harness. Entri yang layak boleh dikemukakan kepada Copilot, tetapi
gesaan input khusus Local dalam contoh .NET tidak boleh dikemukakan. Lihat
[rujukan konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
sebelum menggunakannya semula.

### mcp.json lama yang diurus editor

Berikut ialah fail untuk rujukan anda, [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Salinkannya ke dalam `.vscode` folder dalam ruang kerja yang anda buka dalam VS Code.

Ubah entri pelayan mengikut keperluan supaya menunjuk kepada pelayan anda, termasuk arahan penuh untuk menjalankannya. Gunakan laluan mutlak atau `${workspaceFolder}`: laluan relatif seperti `build/index.js` hanya berfungsi apabila ruang kerja yang anda buka ialah folder pelayan itu sendiri.

Dalam fail contoh yang dirujuk di atas, entri pelayan kelihatan seperti berikut. Contoh ini mengandaikan anda membuka repositori ini sebagai ruang kerja dan memulakan pelayan TypeScript dari [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), jadi bina pelayan itu dahulu:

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

Anda mungkin perlu memasukkan akar repositori GitHub, yang boleh diperoleh daripada arahan `git rev-parse --show-toplevel`.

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

Entri node.js sepadan dengan menjalankan `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`. Entri .NET juga berfungsi dengan `${workspaceFolder}` sebagai ganti `${input:repository-root}` apabila anda membuka repositori itu sebagai ruang kerja.

- Ubah entri pelayan ini mengikut lokasi fail pelayan anda atau mengikut perkara yang diperlukan untuk memulakan pelayan, bergantung pada masa jalan yang dipilih dan lokasi pelayan.

## Gunakan ciri dalam pelayan lama

- Klik ikon `play` setelah anda menambah *mcp.json* ke dalam folder *.vscode* ,

    Perhatikan perubahan ikon alat yang menunjukkan pertambahan bilangan alat yang tersedia. Ikon alat terletak betul-betul di atas medan sembang dalam GitHub Copilot.

## Jalankan alat dalam antara muka lama

- Taip gesaan dalam tetingkap sembang anda yang sepadan dengan perihalan alat tersebut. Contohnya, untuk mencetuskan alat `add` taip sesuatu seperti "tambah 3 kepada 20".

    Anda sepatutnya melihat alat dipaparkan di atas kotak teks sembang, yang menunjukkan bahawa anda boleh memilihnya untuk dijalankan seperti dalam paparan ini:

    ![Antara muka sembang terdahulu yang meminta kelulusan untuk menjalankan alat tambah.](../../../../../translated_images/ms/vscode-agent.d5a0e0b897331060.webp)

    Memilih alat itu sepatutnya menghasilkan jawapan berangka "23" jika gesaan anda seperti yang dinyatakan sebelum ini.

## Penyelesaian masalah

Jika Copilot tidak dapat memulakan pelayan, pastikan pelayan telah dibina dan bahawa
laluan mutlak yang dikonfigurasikan menunjuk ke `build/index.js`.

## Semak pemahaman anda

Apakah yang dimaksudkan dengan `${workspaceFolder}` dalam contoh yang diurus editor? Ia ialah
folder yang anda buka dalam VS Code, jadi laluan pelayan mestilah relatif kepada folder itu. Konfigurasi asli Copilot menggunakan format yang berbeza.
folder. Konfigurasi asli Copilot menggunakan format yang berbeza.

## Ringkasan

Persediaan Copilot semasa dan konfigurasi lama yang diurus editor menggunakan format yang berbeza untuk mendaftarkan
pelayan.

## Seterusnya

Teruskan dengan pengangkutan [stdio](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->