# Klien Rust Streamable HTTP

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan klien Rust ke server kalkulator lokal yang terpisah.

## Yang akan Anda pelajari

Temukan dan panggil tool MCP melalui Streamable HTTP.

## Prasyarat

Gunakan SDK Rust resmi `rmcp` 3.12.1 dan klon repositori lengkap yang berisi
server pendamping.
Gunakan Rust 1.100.1 (edisi 2024).
Tinjau [pelajaran Streamable HTTP](../../../README.md).

## -1- Jalankan server Streamable HTTP

Dari direktori klien ini, buka terminal dan jalankan:

```bash
cd ../calculator-httpserver
cargo run --locked
```

Biarkan terminal server tetap terbuka. Buka terminal lain di direktori klien ini
untuk langkah berikutnya.

## -2- Instal dependensi dan bangun proyek

```bash
cargo build --locked
```

## -3- Jalankan contoh

```bash
cargo run --locked
```

Klien mencantumkan `add` tool dan melaporkan `Result: 5`. Detail penemuan lainnya
bergantung pada server.

Endpoint default adalah `http://127.0.0.1:8000/mcp`. Untuk memilih server lokal lain
berikan URL-nya: `cargo run --locked -- http://127.0.0.1:8001/mcp`.

Klien secara eksplisit memilih mode penemuan. SDK mengirim versi protokol
dan kemampuan klien dalam setiap permintaan di `_meta`, bersama dengan header standar
`Mcp-Method` dan `Mcp-Name` . Tidak ada jabat tangan inisialisasi atau ID sesi
yang digunakan.

## -4- Uji contoh

```bash
cargo test --locked
```

Pengujian menjalankan klien ini terhadap fixture loopback dan memeriksa metadata
permintaan dan header, penemuan, pencantuman, serta penjumlahan yang sebenarnya.

## Yang telah Anda pelajari

Temukan dan panggil tool melalui Streamable HTTP tanpa status.

## Pemecahan masalah

Jika klien tidak dapat terhubung, periksa apakah server pendamping berjalan pada
URL yang diberikan kepada klien dan apakah port tersebut tidak digunakan oleh proses lain.

## Periksa pemahaman Anda

Apakah klien HTTP menjalankan server? Tidak. Jalankan server di terminal terpisah
sebelum menjalankan klien.

## Ringkasan

Klien menemukan dan memanggil server kalkulator melalui HTTP.

## Langkah berikutnya

Lanjutkan dengan [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->