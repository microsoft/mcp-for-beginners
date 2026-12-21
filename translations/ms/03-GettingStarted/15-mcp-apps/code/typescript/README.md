# Jalankan contoh MCP App

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan MCP setempat yang menyediakan antara muka aplikasi interaktif kepada
hos yang serasi.

## Perkara yang akan dipelajari

Mulakan pelayan, sambungkan hos, dan periksa hasil alat serta antara mukanya.

## Prasyarat

Lengkapkan [pelajaran MCP Apps](../../README.md), gunakan Node.js 26.14.0 LTS, dan
mulakan daripada klon repositori penuh. Anda memerlukan VS Code dengan Copilot atau
hos asas yang disertakan serta pelayar.

## Pasang

1. Pergi ke *my-app* folder
1. Jalankan `npm ci` untuk memasang kebergantungan frontend dan backend yang dikunci versinya.

Bina deklarasi backend dan UI frontend sebelum memulakan pelayan:

```sh
npm run build
```

Binaan menyemak jenis backend dan menulis bundle UI ke `dist/mcp-app.html`.
Output yang dijana tidak disertakan dalam komit. Jalankan `npm test` untuk membina semula dan menguji
pelayan tanpa hos yang menyokong UI.

## Jalankan backend

`npm start` menjalankan dua proses: Vite membina semula UI aplikasi (`mcp-app.html`)
apabila ada perubahan, dan `tsx` menjalankan pelayan (`main.ts`). Skrip ini juga berfungsi pada
Windows.

Aplikasi ini mempunyai dua bahagian, bahagian backend dan bahagian hos.

Mulakan backend dengan memanggil:

```sh
npm start
```

Ini memulakan backend pada `http://127.0.0.1:3001/mcp`. Ia mendedahkan `get-time`,
`get-faq`, `play-rps`, `get-app-info`, `simple-click`, dan aplikasi
alat bernama `ping` (bukan kaedah ping protokol yang telah dibuang). Semua kecuali `ping`
memaut ke sumber UI (`ui://...`) yang dipaparkan oleh hos.

Sampel ini hanya untuk loopback dan membenarkan asal pelayar `http://127.0.0.1:8080`
dan `http://localhost:8080`. Jangan jadikan port yang diteruskan tersedia kepada umum. Pelaksanaan jauh
memerlukan tetapan Host dan/Origin yang dipercayai secara jelas, HTTPS, dan
pengesahan; pelaksanaan bukan sebahagian daripada latihan setempat ini.

## Pilihan 1: Uji aplikasi dalam Visual Studio Code

Dengan backend berjalan, pilih **Copilot** sebagai sasaran sesi VS Code.
Jalankan **MCP: Add Server**, pilih **HTTP**, dan masukkan
`http://127.0.0.1:3001/mcp`. Namakan pelayan, pilih **Global** >
**Copilot Global**, dan semak sebarang gesaan kepercayaan.

Minta Copilot menggunakan alat `get-faq` pelayan itu dan periksa hasil alat.
Hos yang menyokong MCP Apps boleh memaparkan antara muka berkaitan, seperti dalam
contoh VS Code terdahulu ini:

![Antara muka FAQ yang memaparkan jawapan tentang waranti dan medan pertanyaan.](../../../../../../translated_images/ms/vscode-ui.f2771dcfce25ca0f.webp)

## Pilihan 2: Uji aplikasi dengan hos

Pelajaran ini menyertakan salinan hos asas daripada
<https://github.com/modelcontextprotocol/ext-apps> dalam
[*ext-apps/examples/basic-host*](../../ext-apps/examples/basic-host/README.md).
Ia dipasang dan dibina secara berasingan, jadi anda tidak perlu mengklon
repositori itu. Repositori tersebut mengandungi lebih banyak hos jika anda mahu mencuba hos lain.

Pastikan backend daripada langkah sebelumnya terus berjalan, kemudian dalam terminal berasingan:

1. Pergi ke *03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host*.

1. Pasang kebergantungan:

    ```sh
    npm ci
    ```

1. Bina dan mulakan hos:

    ```sh
    npm start
    ```

    Ini menyediakan hos pada `http://localhost:8080` (dan sandboxnya pada port
    8081). Bukanya dalam pelayar; ia menyambung ke backend pada
    `http://127.0.0.1:3001/mcp`. Hos memaparkan pemilih pelayan dan alat:

    ![Basic host with get-time selected and a Call Tool button.](../../../../../../translated_images/ms/mcp-app.50dd20a779bea32f.webp)

Hos yang disertakan menetapkan `2026-07-28` dan tidak mencuba semula dengan pengangkutan SSE legasi
. Gunakan Node.js 26.14.0 LTS dan hos MCP Apps yang menyokong
semakan protokol ini.

## Uji aplikasi

Cuba aplikasi dengan cara berikut:

- Pilih **butang Call Tool** dengan `get-time` dipilih. Nilai cap masa yang dipulangkan
  berbeza-beza:

    ![Hasil alat yang memaparkan cap masa dan penunjuk pemuatan untuk antara muka.](../../../../../../translated_images/ms/tool-result.cfec4814ce8e0146.webp)

Semak hasil alat dan antara muka yang dipaparkan sebelum meneruskan.

## Penyelesaian masalah

Jika hos tidak dapat menyambung, pastikan backend masih berjalan pada
`http://127.0.0.1:3001/mcp`. Jika antara muka tidak muncul, pastikan
hos anda menyokong MCP Apps dan periksa hasil alat.

## Uji pemahaman anda

Adakah contoh aplikasi setempat menyediakan pengesahan untuk pengeluaran? Tidak. Ia mengikat kepada
loopback dan memerlukan kawalan tambahan sebelum pelaksanaan jauh.

## Ringkasan

Hos MCP Apps boleh memaparkan sumber UI yang dikaitkan dengan alat.

## Langkah seterusnya

Semak [basic host](../../ext-apps/examples/basic-host/README.md) untuk mengetahui
cara ia memaparkan antara muka aplikasi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->