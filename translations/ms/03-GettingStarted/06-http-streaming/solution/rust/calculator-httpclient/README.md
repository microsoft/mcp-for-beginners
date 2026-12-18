# Klien Rust Streamable HTTP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan klien Rust terhadap pelayan kalkulator setempat yang berasingan.

## Perkara yang akan anda pelajari

Temui dan panggil alat MCP melalui Streamable HTTP.

## Prasyarat

Gunakan SDK Rust rasmi `rmcp` 3.12.1 dan klon repositori penuh yang mengandungi
pelayan bersebelahan.
Gunakan Rust 1.100.1 (edition 2024).
Semak [pelajaran Streamable HTTP](../../../README.md).

## -1- Jalankan pelayan Streamable HTTP

Dari direktori klien ini, buka terminal dan jalankan:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Biarkan terminal pelayan terbuka. Buka terminal lain dalam direktori klien ini
untuk langkah seterusnya.

## -2- Pasang kebergantungan dan bina projek

```bash
cargo build --locked
```

## -3- Jalankan sampel

```bash
cargo run --locked
```

Klien menyenaraikan alat `add` dan melaporkan `Result: 5`. Butiran penemuan lain
bergantung pada pelayan.

Titik akhir lalai ialah `http://127.0.0.1:8000/mcp`. Untuk memilih
pelayan setempat yang lain, berikan URL-nya: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klien memilih mod penemuan secara jelas. SDK menghantar versi protokol
dan keupayaan klien dalam setiap permintaan `_meta`, serta pengepala standard
`Mcp-Method` dan `Mcp-Name` pengepala
digunakan. Tiada jabat tangan pemulaan atau ID sesi

## -4- Uji sampel

```bash
cargo test --locked
```

Ujian ini menjalankan klien terhadap lekapan gelung balik dan menyemak metadata
permintaan dan pengepala, penemuan, penyenaraian serta penambahan yang sebenar.

## Perkara yang telah anda pelajari

Temui dan panggil alat melalui Streamable HTTP tanpa keadaan.

## Penyelesaian masalah

Jika klien tidak dapat menyambung, pastikan pelayan bersebelahan sedang berjalan pada
URL yang diberikan kepada klien dan port itu tidak digunakan oleh proses lain.

## Uji pemahaman anda

Adakah klien HTTP memulakan pelayan? Tidak. Mulakan pelayan dalam terminal berasingan
sebelum menjalankan klien.

## Ringkasan

Klien menemui dan memanggil pelayan kalkulator melalui HTTP.

## Langkah seterusnya

Teruskan dengan [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->