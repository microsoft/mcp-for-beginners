# Menjalankan contoh ini

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Yang akan Anda pelajari

Jalankan server dan periksa alat, sumber daya, serta prompt-nya.

## Prasyarat

Anda memerlukan [Node.js](https://nodejs.org/) 26.14.0 LTS, yang menyertakan `npm` dan `npx`. Gunakan rilis LTS yang didukung.
Contoh ini menyertai [server pertama Anda](../../README.md). Contoh ini menyediakan
alat penjumlahan, sumber daya sapaan, dan prompt tinjauan kode. Jalankan perintah
di bawah ini dari direktori ini.

## Konsep

Alat melakukan tindakan, sumber daya menyediakan data, dan prompt menyediakan pesan yang dapat digunakan kembali. Transport
stdio membawa pesan MCP melalui input dan output standar suatu proses.
input dan output.

## -1- Instal dependensi

```bash
npm ci
```

## -2- Build contoh

```bash
npm run build
```

Ini mengompilasi `src/index.ts` menjadi `build/index.js`.

## -3- Jalankan contoh

```bash
npm start
```

Server menggunakan transport stdio, jadi server tidak mencetak apa pun dan menunggu klien pada stdin. Tekan `Ctrl+C` untuk menghentikannya.

## -4- Uji contoh

Anda tidak perlu membiarkan server dari langkah 3 tetap berjalan: inspector memulai salinan servernya sendiri. Jalankan perintah berikut:

```bash
npm run inspector
```

Ini akan memulai server web dengan antarmuka visual yang memungkinkan Anda menguji contoh ini.

Setelah server terhubung:

- coba tampilkan daftar alat dan jalankan `add`, dengan argumen 2 dan 4, Anda akan melihat hasil 6.
- buka sumber daya dan templat sumber daya, lalu pilih `greeting`, masukkan nama dan Anda akan melihat sapaan dengan nama yang Anda berikan.
- buka prompt dan pilih `review-code`, masukkan beberapa kode dan Anda akan melihat prompt yang meminta peninjauannya.

### Pengujian dalam mode CLI

Inspector yang Anda jalankan adalah aplikasi Node.js. Anda juga dapat meluncurkannya dalam mode CLI dengan menjalankan perintah berikut:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Ini menampilkan alat server. Output-nya mencakup sebuah `add` alat dengan input numerik
`a` dan `b` input, seperti berikut; metadata tambahan mungkin muncul:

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

Untuk memanggil alat, ketik:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Teks yang dikembalikan mencakup `3`, seperti berikut; metadata tambahan
mungkin muncul:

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

Untuk membaca sumber daya sapaan, ketik:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Konten yang dikembalikan mencakup sapaan, seperti berikut; metadata tambahan
mungkin muncul:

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
> Baca selengkapnya tentang [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Pemecahan masalah

Jika registry npm Anda tidak dapat menemukan Inspector 2.18.0, gunakan
[petunjuk build dari sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
untuk membangun CLI-nya. CLI yang dibangun dari sumber terpisah dari UI web.

## Uji pemahaman Anda

Apakah Inspector memerlukan server dari langkah 3 untuk tetap berjalan? Tidak. Inspector
memulai servernya sendiri.

## Ringkasan

Server mengekspos alat, templat sumber daya, dan prompt melalui stdio.

## Langkah selanjutnya

Lanjutkan dengan [klien pertama Anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->