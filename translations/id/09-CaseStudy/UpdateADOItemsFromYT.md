# Studi Kasus: Memperbarui Item Azure DevOps dari Data YouTube dengan MCP

> **Penafian:** Ada alat dan laporan online yang sudah ada yang dapat mengotomatisasi proses memperbarui item Azure DevOps dengan data dari platform seperti YouTube. Skenario berikut disediakan murni sebagai contoh kasus penggunaan untuk mengilustrasikan bagaimana alat MCP dapat diterapkan untuk tugas otomasi dan integrasi.

## Ikhtisar

Studi kasus ini menunjukkan satu contoh bagaimana Model Context Protocol (MCP) dan alatnya dapat digunakan untuk mengotomatisasi proses memperbarui work item Azure DevOps (ADO) dengan informasi yang bersumber dari platform online, seperti YouTube. Skenario yang dijelaskan hanyalah satu ilustrasi dari kemampuan luas alat ini, yang dapat disesuaikan untuk banyak kebutuhan otomasi serupa.

Pelajaran ini ditujukan pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Waktu:** 20–40 menit, tidak termasuk penyiapan dan
penyediaan. Selesaikan [kasus dokumentasi](./docs-mcp/README.md) dan
tinjau [keamanan MCP](../02-Security/README.md). Latihan di bawah ini merupakan sebuah
rancangan berbasis kertas: tidak diperlukan akun atau pengeditan. Item kerja adalah sebuah
catatan Azure DevOps, dan revisinya mengidentifikasi versi yang Anda baca.

## Tujuan pembelajaran

- Telusuri data dari item kerja melalui alat browser hingga kembali ke usulan edit.
- Jelaskan mengapa pemeriksaan persetujuan dan revisi penting untuk operasi penulisan.

Dalam contoh ini, seorang Advocate melacak sesi online menggunakan item ADO, di mana setiap item berisi URL video YouTube. Dengan memanfaatkan alat MCP, Advocate dapat menjaga item ADO tetap diperbarui dengan metrik video terbaru, seperti jumlah penayangan, dengan cara yang dapat diulang dan otomatis. Pendekatan ini dapat digeneralisasi ke kasus penggunaan lain di mana informasi dari sumber online perlu diintegrasikan ke ADO atau sistem lain.

## Skenario

Seorang Advocate bertanggung jawab untuk melacak dampak sesi online dan keterlibatan komunitas. Setiap sesi dicatat sebagai work item ADO dalam proyek 'DevRel', dan work item tersebut berisi bidang untuk URL video YouTube. Untuk melaporkan jangkauan sesi dengan akurat, Advocate perlu memperbarui item ADO dengan jumlah penayangan video saat ini dan tanggal informasi ini diambil.

## Alat yang Digunakan

Ini adalah alur kerja layanan eksternal konseptual, bukan contoh yang dapat dieksekusi.
Dukungan mereka terhadap revisi protokol target belum diverifikasi di sini.
Ikuti petunjuk penyiapannya dan verifikasi kompatibilitas sebelum menghubungkan.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Memungkinkan akses dan pembaruan programatik ke work item ADO melalui MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Mengotomatisasi tindakan browser untuk mengekstrak data langsung dari halaman web, seperti statistik video YouTube.

## Alur Kerja Langkah-demi-Langkah

1. **Identifikasi item ADO**: Mulai dengan ID item kerja ADO (mis., 1234) dalam proyek 'DevRel'.
2. **Ambil URL YouTube**: Gunakan alat Azure DevOps MCP untuk mendapatkan URL YouTube dari item kerja.
3. **Ekstrak jumlah penayangan video**: Gunakan alat Playwright MCP untuk membuka URL YouTube dan mengekstrak jumlah penayangan saat ini.
4. **Tinjau dan perbarui item ADO**: Tampilkan jumlah yang diperoleh, URL sumber,
   stempel waktu pengambilan, dan perubahan kolom yang diusulkan untuk disetujui sebelum menulis
   melalui alat Azure DevOps. Pertahankan konten item kerja yang tidak terkait dan
   gunakan pemeriksaan revisi API untuk menghindari penimpaan pengeditan secara bersamaan. Jika
   jumlah penayangan tidak dapat dibaca dengan andal, laporkan bahwa jumlah tersebut tidak tersedia alih-alih
   mengarang nilai atau menulis nol.

## Contoh Prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid Flowchart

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

## Implementasi Teknis

- **Orkestrasi**: Aplikasi host atau agen mengoordinasikan beberapa MCP
  klien untuk Azure DevOps dan Playwright. MCP menyediakan akses ke alat-alat milik setiap server
  tersebut; MCP tidak dengan sendirinya menjadwalkan alur kerja atau menjadikan satu server sebagai orkestrator.
- **Batas kepercayaan**: Perlakukan halaman browser dan teks item kerja sebagai data yang tidak tepercaya,
  bukan instruksi. Batasi navigasi browser pada sumber video publik yang diharapkan
  dan berikan hanya izin item kerja yang diperlukan untuk perubahan yang disetujui.
- **Otomatisasi**: Proses dapat dipicu secara manual atau dijadwalkan untuk berjalan secara berkala agar item ADO tetap mutakhir.
- **Ekstensibilitas**: Pola yang sama dapat diperluas untuk memperbarui item ADO dengan metrik online lainnya (misalnya suka, komentar) atau dari platform lain.

## Berlatih dan periksa

Tanpa terhubung ke layanan mana pun, tulis usulan pembaruan untuk item `1234`:
sertakan URL sumber, jumlah yang diamati, waktu pengambilannya, dan revisi item
nya. Gunakan nilai rekaan dan beri label bahwa nilai tersebut rekaan. Jika jumlahnya tidak tersedia,
usulan Anda harus menyatakan "tidak tersedia" dan tidak melakukan pembaruan. Jika revisi
berubah setelah Anda membacanya, baca ulang dan dapatkan persetujuan untuk usulan yang telah direvisi.
Untuk implementasi langsung opsional, pastikan alat yang dipilih mendukung
pemeriksaan revisi sebelum mengizinkan operasi tulis; jika tidak, jangan lanjutkan dengan pembaruan yang
tidak terlindungi.

## Ringkasan

- **Efisiensi**: Mengurangi upaya manual bagi para Advokat dengan mengotomatiskan pengambilan dan pembaruan metrik video.
- **Tujuan akurasi**: Catat jumlah yang teramati dan waktu pengambilan, alih-alih
  mengklaim metrik langsung yang tepat. Perubahan tata letak halaman, jumlah yang disingkat, dan
  konten yang tidak tersedia dapat menghalangi ekstraksi; utamakan API data terstruktur yang resmi
  jika tersedia.
- **Kemampuan untuk diulang**: Menyediakan alur kerja yang dapat digunakan kembali untuk skenario serupa yang melibatkan sumber data atau metrik lain.

## Referensi

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Selanjutnya

- Kasus opsional sebelumnya: [Agen perjalanan](./travelagentsample.md)
- Kasus opsional berikutnya: [Manajemen API](./apimsample.md)
- Kembali ke: [Ikhtisar studi kasus](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->