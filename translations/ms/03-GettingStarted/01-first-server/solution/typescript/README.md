# Menjalankan sampel ini

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Perkara yang akan dipelajari

Mulakan pelayan dan periksa alat, sumber dan gesaannya.

## Prasyarat

Anda memerlukan [Node.js](https://nodejs.org/) 26.14.0 LTS, yang menyertakan `npm` dan `npx`. Gunakan keluaran LTS yang disokong.
Sampel ini mengiringi [pelayan pertama anda](../../README.md). Sampel ini menyediakan
alat penambahan, sumber sapaan dan gesaan semakan kod. Jalankan arahan
di bawah dari direktori ini.

## Konsep

Alat menjalankan tindakan, sumber menyediakan data dan gesaan memberikan mesej
yang boleh digunakan semula. Stdio mengangkut mesej MCP melalui input dan output
standard sesuatu proses.

## -1- Pasang kebergantungan

```bash
npm ci
```

## -2- Bina sampel

```bash
npm run build
```

Ini menyusun `src/index.ts` menjadi `build/index.js`.

## -3- Jalankan sampel

```bash
npm start
```

Pelayan menggunakan pengangkutan stdio, jadi ia tidak memaparkan apa-apa dan menunggu klien pada stdin. Tekan `Ctrl+C` untuk menghentikannya.

## -4- Uji sampel

Anda tidak perlu membiarkan pelayan daripada langkah 3 terus berjalan: inspector akan memulakan salinan pelayannya sendiri. Jalankan arahan berikut:

```bash
npm run inspector
```

Arahan ini sepatutnya memulakan pelayan web dengan antara muka visual yang membolehkan anda menguji sampel.

Setelah pelayan disambungkan:

- cuba senaraikan alat dan jalankan `add`, dengan argumen 2 dan 4, anda sepatutnya melihat 6 dalam hasilnya.
- pergi ke sumber dan templat sumber, kemudian pilih `greeting`, taipkan nama dan anda sepatutnya melihat sapaan dengan nama yang anda berikan.
- pergi ke gesaan dan pilih `review-code`, taipkan sedikit kod dan anda sepatutnya melihat gesaan yang meminta anda menyemaknya.

### Pengujian dalam mod CLI

Inspector yang anda jalankan ialah aplikasi Node.js. Anda juga boleh melancarkannya dalam mod CLI dengan menjalankan arahan berikut:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Ini menyenaraikan alat pelayan. Outputnya termasuk `add` alat dengan
`a` dan `b` input berangka, seperti yang berikut; metadata tambahan mungkin dipaparkan:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Untuk memanggil alat, taip:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Teks yang dipulangkan termasuk `3`, seperti yang berikut; metadata tambahan
mungkin dipaparkan:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Untuk membaca sumber sapaan, taip:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Kandungan yang dipulangkan termasuk sapaan, seperti yang berikut; metadata tambahan
mungkin dipaparkan:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Baca lebih lanjut tentang [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Penyelesaian masalah

Jika pendaftaran npm anda tidak menemui Inspector 2.18.0, gunakan
[arahan binaan daripada sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
untuk membina CLI-nya. CLI yang dibina daripada sumber berasingan daripada UI web.

## Uji pemahaman anda

Adakah Inspector memerlukan pelayan daripada langkah 3 untuk terus berjalan? Tidak. Inspector
memulakan pelayannya sendiri.

## Ringkasan

Pelayan mendedahkan alat, templat sumber dan gesaan melalui stdio.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->