# Menjalankan sampel ini

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan klien yang memulakan dan berkomunikasi dengan pelayan MCP setempat.

## Perkara yang akan anda pelajari

Mendapatkan prompt, membaca sumber dan memanggil alat.

## Prasyarat

Anda memerlukan [Node.js](https://nodejs.org/) 26.14.0 LTS. Gunakan keluaran LTS yang disokong.
Sampel ini disertakan bersama [pelajaran klien](../../README.md).
Jalankan arahan di bawah dari direktori ini.

## -1- Pasang kebergantungan

```bash
npm ci
```

## -2- Bina sampel

```bash
npm run build
```

Ini menyusun pelayan (`src/index.ts`) dan klien (`src/client.ts`)
ke dalam `build/`.

## -3- Jalankan klien

```sh
npm run client
```

Klien memulakan pelayan melalui input dan output standard (stdio), jadi anda
tidak memerlukan terminal pelayan yang berasingan. Klien mendapatkan prompt (mesej yang boleh digunakan semula),
menyenaraikan templat sumber (corak untuk alamat sumber), membaca
`greeting://hello` sumber itu, memanggil `add` alat itu, kemudian keluar.

Anda sepatutnya melihat hasil yang serupa dengan:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Hasil alat mungkin mengandungi metadata tambahan.

## Penyelesaian masalah

Jika klien tidak dapat mencari pelayan, jalankan `npm ci` dan `npm run build` dalam
direktori ini terlebih dahulu. Klien melancarkan `build/index.js` dirinya sendiri.

## Semak pemahaman anda

Adakah anda memerlukan terminal pelayan yang berasingan? Tidak. Klien memulakan pelayan stdio.

## Ringkasan

Klien memulakan pelayan, menggunakan prompt, sumber dan alatnya, kemudian menutupnya.

## Langkah seterusnya

Teruskan dengan [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->