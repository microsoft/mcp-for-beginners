# Menjalankan contoh ini

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan klien yang memulai dan berkomunikasi dengan server MCP lokal.

## Yang akan Anda pelajari

Mendapatkan prompt, membaca resource, dan memanggil tool.

## Prasyarat

Anda memerlukan [Node.js](https://nodejs.org/) 26.14.0 LTS. Gunakan rilis LTS yang didukung.
Contoh ini menyertai [pelajaran tentang klien](../../README.md).
Jalankan perintah di bawah ini dari direktori ini.

## -1- Instal dependensi

```bash
npm ci
```

## -2- Bangun contoh

```bash
npm run build
```

Ini mengompilasi server (`src/index.ts`) dan klien (`src/client.ts`)
ke dalam `build/`.

## -3- Jalankan klien

```sh
npm run client
```

Klien memulai server melalui input dan output standar (stdio), jadi Anda
tidak memerlukan terminal server terpisah. Klien mendapatkan prompt (pesan yang dapat digunakan kembali),
mencantumkan templat resource (pola untuk alamat resource), membaca
`greeting://hello` resource, memanggil `add` tool, lalu keluar.

Anda akan melihat hasil yang mirip dengan:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Hasil tool dapat menyertakan metadata tambahan.

## Pemecahan masalah

Jika klien tidak dapat menemukan server, jalankan `npm ci` dan `npm run build` di
direktori ini terlebih dahulu. Klien meluncurkan `build/index.js` dirinya sendiri.

## Uji pemahaman Anda

Apakah Anda memerlukan terminal server terpisah? Tidak. Klien memulai server stdio.

## Ringkasan

Klien memulai server, menggunakan prompt, resource, dan tool-nya, lalu menutupnya.

## Selanjutnya

Lanjutkan ke [pelajaran tentang klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->