# Contoh: Host Asas

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hos rujukan setempat yang menyambung kepada pelayan MCP semasa dan memaparkan
UI alat melalui kotak pasir iframe daripada asal yang berasingan. Ia bukan sempadan
keselamatan untuk aplikasi sewenang-wenangnya yang tidak dipercayai.

Host asas ini juga boleh digunakan untuk menguji Aplikasi MCP semasa pembangunan tempatan.

## Perkara yang akan anda pelajari

Sambungkan hos kepada pelayan aplikasi tempatan dan periksa cara hos memaparkan UI alat.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan pelayar. Mulakan daripada klon repositori penuh dan
semak [pelajaran MCP Apps](../../../README.md).

## Fail Utama

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - Hos React
  untuk pemilihan alat, parameter dan pengurusan iframe.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Luaran
  proksi iframe dengan pengesahan dan penyampaian semula mesej dua hala.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Sambungan pelayan,
  panggilan alat dan persediaan AppBridge.

## Mula

Jalankan `npm test` untuk pemeriksaan regresi tema dengan Vitest 4, dan
`npm run build` untuk menyemak jenis dan membina pakej kedua-dua halaman hos.
Mula-mula bina dan mulakan [pelayan App](../../../code/typescript/README.md).
Kemudian, dari direktori ini, mulakan hos:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Secara lalai, hos bersambung ke `http://127.0.0.1:3001/mcp` menggunakan
`2026-07-28` penemuan yang ditetapkan, tanpa SSE atau sandaran legasi. Kedua-dua port hos
8080 dan 8081 mesti kosong. Pelayan hanya mengikat kepada `127.0.0.1` dan menolak
Hos dan Asal yang tidak disenaraikan. Konfigurasikan titik akhir MCP yang berbeza dengan JSON
tatasusunan dalam `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Dalam pelayar, pilih pelayan dan `get-time` alat, kemudian pilih **Panggil
Alat**. Periksa cap masa yang dikembalikan dan antara muka yang dipaparkan; cap masa
berbeza-beza.

## Seni Bina

Contoh ini menggunakan corak sandbox dua iframe untuk mengasingkan UI:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Mengapa dua iframe?**

- Iframe luar berjalan pada origin yang berasingan (port 8081), sekali gus menghalang akses terus
  kepada hos.
- Iframe dalaman menerima HTML melalui `srcdoc` dan dihadkan oleh atribut kotak pasir
  .
- Mesej mengalir melalui iframe luar, yang mengesahkan dan menyampaikannya.

Pemisahan origin dan sekatan sandbox mengurangkan akses kepada DOM hos.
Semak pengesahan mesej, CSP, domain sumber yang dibenarkan, kebenaran,
dan konfigurasi pelaksanaan sebelum mempercayai kandungan apl luaran.

## Penyelesaian masalah

Jika hos tidak dapat bersambung, pastikan pelayan aplikasi sedang berjalan di
`http://127.0.0.1:3001/mcp` dan port 8080 dan 8081 tidak digunakan.
Jika antara muka tidak muncul, periksa hasil alat dan bina semula aplikasi pelayan
UI-nya.

## Semak pemahaman anda

Adakah sekatan iframe menggantikan semakan kawalan keselamatan aplikasi? Tidak.
Semak juga pengesahan mesej, kebenaran dan tetapan penggunaan.

## Ringkasan

Hos bersambung ke pelayan MCP dan memaparkan sumber aplikasi yang dipautkan kepadanya.

## Apa seterusnya

Kembali ke [pelajaran MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->