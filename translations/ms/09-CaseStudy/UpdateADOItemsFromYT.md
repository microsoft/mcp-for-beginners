# Kajian Kes: Mengemas kini Item Azure DevOps dari Data YouTube dengan MCP

> **Penafian:** Terdapat alat dan laporan dalam talian yang boleh mengautomasikan proses mengemas kini item Azure DevOps dengan data dari platform seperti YouTube. Senario berikut disediakan semata-mata sebagai contoh kes penggunaan untuk menggambarkan bagaimana alat MCP boleh digunakan untuk automasi dan integrasi tugas.

## Gambaran Keseluruhan

Kajian kes ini menunjukkan satu contoh bagaimana Model Context Protocol (MCP) dan alat-alatnya boleh digunakan untuk mengautomasikan proses mengemas kini item kerja Azure DevOps (ADO) dengan maklumat yang diperoleh daripada platform dalam talian, seperti YouTube. Senario yang diterangkan adalah hanya satu ilustrasi daripada keupayaan lebih luas alat ini, yang boleh diadaptasi untuk banyak keperluan automasi yang serupa.

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Masa:** 20–40 minit, tidak termasuk persediaan dan
penyediaan. Lengkapkan [kes dokumentasi](./docs-mcp/README.md) serta
semakan [keselamatan MCP](../02-Security/README.md). Latihan di bawah ialah
reka bentuk berasaskan kertas: tiada akaun atau pengeditan diperlukan. Item kerja ialah
rekod Azure DevOps, dan semakannya mengenal pasti versi yang anda baca.

## Objektif pembelajaran

- Jejaki data daripada item kerja melalui alat penyemak imbas dan kembali kepada suntingan yang dicadangkan.
- Jelaskan sebab kelulusan dan pemeriksaan pindaan penting bagi operasi tulis.

Dalam contoh ini, seorang Penyokong menjejak sesi dalam talian menggunakan item ADO, di mana setiap item termasuk URL video YouTube. Dengan memanfaatkan alat MCP, Penyokong boleh memastikan item ADO sentiasa dikemas kini dengan metrik video terkini, seperti bilangan tontonan, secara berulang dan automatik. Pendekatan ini boleh digeneralisasikan kepada kes penggunaan lain di mana maklumat dari sumber dalam talian perlu diintegrasi ke dalam ADO atau sistem lain.

## Senario

Seorang Penyokong bertanggungjawab untuk menjejak impak sesi dalam talian dan penglibatan komuniti. Setiap sesi direkod sebagai item kerja ADO dalam projek 'DevRel', dan item kerja itu mengandungi medan untuk URL video YouTube. Untuk melaporkan capaian sesi dengan tepat, Penyokong perlu mengemas kini item ADO dengan bilangan tontonan video semasa dan tarikh maklumat ini diperoleh.

## Alat Digunakan

Ini ialah aliran kerja perkhidmatan luaran secara konseptual, bukan contoh yang boleh dilaksanakan.
Sokongan mereka terhadap semakan protokol sasaran belum disahkan di sini.
Ikuti arahan persediaan mereka dan sahkan keserasian sebelum menyambung.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Membolehkan akses dan kemas kini programatik kepada item kerja ADO melalui MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Mengautomasi tindakan pelayar untuk mengekstrak data langsung dari laman web, seperti statistik video YouTube.

## Aliran Kerja Langkah demi Langkah

1. **Kenal pasti Item ADO**: Mulakan dengan ID item kerja ADO (cth., 1234) dalam projek 'DevRel'.
2. **Dapatkan URL YouTube**: Gunakan alat Azure DevOps MCP untuk mendapatkan URL YouTube daripada item kerja.
3. **Ekstrak Jumlah Tontonan Video**: Gunakan alat Playwright MCP untuk membuka URL YouTube dan mengekstrak jumlah tontonan semasa.
4. **Semak dan kemas kini item ADO**: Paparkan jumlah yang diperoleh, URL sumber,
   cap masa pemerolehan dan perubahan medan yang dicadangkan untuk kelulusan sebelum menulis
   melalui alat Azure DevOps. Kekalkan kandungan item kerja yang tidak berkaitan dan
   gunakan semakan semakan API untuk mengelakkan penggantian suntingan serentak. Jika
   jumlah tontonan tidak dapat dibaca dengan pasti, laporkan sebagai tidak tersedia dan bukannya
   mereka-reka nilai atau menulis sifar.

## Contoh Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Carta Alir Mermaid

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Pelaksanaan Teknikal

- **Orkestrasi**: Aplikasi hos atau ejen menyelaraskan MCP
  klien berasingan untuk Azure DevOps dan Playwright. MCP menyediakan akses kepada
  alat setiap pelayan; MCP tidak menjadualkan aliran kerja atau menjadikan satu pelayan sebagai pengatur.
- **Sempadan kepercayaan**: Anggap halaman penyemak imbas dan teks item kerja sebagai data yang tidak dipercayai,
  bukan arahan. Hadkan navigasi penyemak imbas kepada sumber video awam yang dijangka
  dan berikan hanya kebenaran item kerja yang diperlukan untuk suntingan yang diluluskan.
- **Automasi**: Proses ini boleh dicetuskan secara manual atau dijadualkan untuk berjalan pada selang masa yang tetap bagi memastikan item ADO sentiasa terkini.
- **Kebolehlanjutan**: Corak yang sama boleh dilanjutkan untuk mengemas kini item ADO dengan metrik dalam talian yang lain (cth., tanda suka, komen) atau daripada platform lain.

## Berlatih dan semak

Tanpa menyambung kepada mana-mana perkhidmatan, tulis cadangan kemas kini untuk item `1234`:
sertakan URL sumber, jumlah yang diperhatikan, masa pengambilannya dan revisi item.
Gunakan nilai rekaan dan labelkannya sedemikian. Jika jumlah tiada,
cadangan anda hendaklah menyatakan "tidak tersedia" dan jangan buat sebarang kemas kini. Jika revisi
berubah selepas membacanya, baca semula dan dapatkan kelulusan untuk cadangan yang disemak semula.
Untuk pelaksanaan langsung pilihan, sahkan bahawa alat yang dipilih menyokong
pemeriksaan revisi sebelum membenarkan penulisan; jika tidak, jangan teruskan dengan kemas kini yang
tidak dilindungi.

## Ringkasan

- **Kecekapan**: Mengurangkan usaha manual untuk Penyokong dengan mengautomasikan pengambilan dan pengemaskinian metrik video.
- **Matlamat ketepatan**: Rekodkan bilangan yang diperhatikan dan masa pengambilan, bukannya
  mendakwa metrik langsung yang tepat. Perubahan susun atur halaman, kiraan ringkas dan
  kandungan yang tidak tersedia boleh menghalang pengekstrakan; utamakan API data berstruktur yang dibenarkan
  apabila tersedia.
- **Kebolehulangan**: Menyediakan aliran kerja boleh guna semula untuk senario serupa yang melibatkan sumber data atau metrik lain.

## Rujukan

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Apa Seterusnya

- Kes pilihan sebelumnya: [Ejen pelancongan](./travelagentsample.md)
- Kes pilihan seterusnya: [Pengurusan API](./apimsample.md)
- Kembali ke: [Gambaran keseluruhan kajian kes](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->