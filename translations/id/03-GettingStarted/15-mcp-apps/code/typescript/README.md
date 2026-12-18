# Jalankan contoh MCP App

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server MCP lokal yang menyediakan antarmuka aplikasi interaktif untuk
host yang kompatibel.

## Yang akan Anda pelajari

Mulai server, sambungkan host, lalu periksa hasil tool dan antarmukanya.

## Prasyarat

Selesaikan [pelajaran MCP Apps](../../README.md), gunakan Node.js 26.14.0 LTS, dan
mulailah dari hasil kloning repositori lengkap. Anda memerlukan VS Code dengan Copilot atau
host dasar yang disertakan dan browser.

## Instal

1. Buka *my-app* folder
1. Jalankan `npm ci` untuk menginstal dependensi frontend dan backend yang versinya telah dikunci.

Bangun deklarasi backend dan UI frontend sebelum memulai server:

```sh
npm run build
```

Build memeriksa tipe backend dan menulis bundel UI ke `dist/mcp-app.html`.
Output yang dihasilkan tidak disertakan dalam commit. Jalankan `npm test` untuk membangun ulang dan mencoba
server tanpa host yang mendukung UI.

## Jalankan backend

`npm start` menjalankan dua proses: Vite membangun ulang UI aplikasi (`mcp-app.html`)
saat ada perubahan, dan `tsx` menjalankan server (`main.ts`). Skrip ini juga berfungsi di
Windows.

Aplikasi ini memiliki dua bagian: bagian backend dan bagian host.

Mulai backend dengan menjalankan:

```sh
npm start
```

Ini memulai backend pada `http://127.0.0.1:3001/mcp`. Backend ini menyediakan `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, dan aplikasi
tool bernama `ping` (bukan metode ping protokol yang telah dihapus). Semua tool kecuali `ping`
tertaut ke sumber daya UI (`ui://...`) yang dirender oleh host.

Contoh ini hanya untuk loopback dan mengizinkan origin browser `http://127.0.0.1:8080`
dan `http://localhost:8080`Penerapan jarak jauh memerlukan pengaturan Host tepercaya yang eksplisit,
Origin/dan pengaturan HTTPS, serta
autentikasi; penerapan bukan bagian dari latihan lokal ini.

## Opsi 1: Uji aplikasi di Visual Studio Code

Saat backend berjalan, pilih **Copilot** sebagai target sesi VS Code.
Jalankan **MCP: Add Server**, pilih **HTTP**, dan masukkan
`http://127.0.0.1:3001/mcp`. Beri nama server, pilih **Global** >
**Copilot Global**, dan tinjau permintaan kepercayaan yang muncul.

Minta Copilot menggunakan tool server `get-faq` dan periksa hasil tool.
Host yang mendukung MCP Apps dapat merender antarmuka terkait, seperti pada contoh
VS Code sebelumnya:

![Antarmuka FAQ yang menampilkan jawaban tentang garansi dan kolom kueri.](../../../../../../translated_images/id/vscode-ui.f2771dcfce25ca0f.webp)

## Opsi 2: Uji aplikasi dengan host

Pelajaran ini menyertakan salinan host dasar dari
<https://github.com/modelcontextprotocol/ext-apps> di
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Host ini dapat diinstal dan dibangun secara mandiri, jadi Anda tidak perlu mengkloning
repositori upstream. Repositori tersebut memiliki host lain jika Anda ingin mencobanya.

Biarkan backend dari langkah sebelumnya tetap berjalan, lalu buka terminal terpisah:

1. Buka *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Instal dependensi:

    ```sh
    npm ci
    ```

1. Bangun dan mulai host:

    ```sh
    npm start
    ```

    Perintah ini menyajikan host di `http://localhost:8080` (dan sandbox-nya pada port
    8081). Buka di browser; host akan tersambung ke backend di
    `http://127.0.0.1:3001/mcp`. Host menampilkan pemilih server dan tool:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/id/mcp-app.50dd20a779bea32f.webp)

Host yang disertakan mengunci `2026-07-28` dan tidak mencoba ulang dengan transport SSE lama
Gunakan Node.js 26.14.0 LTS dan host MCP Apps yang mendukung
revisi protokol ini.

## Coba aplikasinya

Coba aplikasi dengan cara berikut:

- Pilih tombol **Call Tool** dengan `get-time` yang dipilih. Nilai
  stempel waktu yang dikembalikan bervariasi:

    ![Hasil tool yang menampilkan stempel waktu dan indikator pemuatan untuk antarmuka.](../../../../../../translated_images/id/tool-result.cfec4814ce8e0146.webp)

Periksa hasil tool dan antarmuka yang dirender sebelum melanjutkan.

## Pemecahan masalah

Jika host tidak dapat tersambung, periksa apakah backend masih berjalan di
`http://127.0.0.1:3001/mcp`. Jika antarmuka tidak muncul, pastikan
host Anda mendukung MCP Apps dan periksa hasil tool.

## Uji pemahaman Anda

Apakah contoh aplikasi lokal ini menyediakan autentikasi produksi? Tidak. Aplikasi ini terikat ke
loopback dan memerlukan kontrol tambahan sebelum diterapkan dari jarak jauh.

## Ringkasan

Host MCP Apps dapat merender sumber daya UI yang terkait dengan suatu tool.

## Langkah berikutnya

Tinjau [host dasar](../../ext-apps/examples/basic-host/README.md) untuk mempelajari
cara host tersebut merender antarmuka aplikasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->