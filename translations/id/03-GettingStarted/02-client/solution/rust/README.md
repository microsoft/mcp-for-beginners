# Klien kalkulator Rust

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh ini menggunakan SDK Rust resmi `rmcp` 3.12.1.

Jalankan klien yang memulai server kalkulator Rust lokal.

## Yang akan Anda pelajari

Temukan server dan panggil alat penjumlahannya melalui stdio.

## Prasyarat

Gunakan Rust 1.100.1 (edisi 2024). Klien ini memulai
[server Rust pertama](../../../01-first-server/solution/rust/README.md) dengan
`cargo run --quiet --locked`; instalasi .NET tidak diperlukan.
Gunakan klona repositori lengkap dan jalankan perintah dari direktori ini.
Pelajari [pelajaran klien pertama](../../README.md).

## -1- Instal dependensi dan bangun proyek

```bash
cargo build --locked
```

## -2- Jalankan contoh

```bash
cargo run --locked
```

Anda tidak perlu memulai server sendiri. Klien menampilkan daftar `add` alat
dan melaporkan `Result: 5`; log server juga muncul di stderr. Detail penemuan lainnya
bergantung pada server.

Klien secara eksplisit memilih mode penemuan, bukan mode inisialisasi lama dari SDK.
Setiap permintaan menyertakan versinya dan kapabilitas klien;
server menolak versi yang tidak didukung.

## -3- Uji contoh

```bash
cargo test --locked
```

Uji asap memulai klien ini, yang menemukan server Rust sebenarnya, menampilkan daftar
alatnya, dan memanggil `add`.

## Yang telah Anda pelajari

Mulai server proses anak dan gunakan penemuan, pencantuman alat, serta pemanggilan alat
melalui stdio.

## Pemecahan masalah

Jika klien tidak dapat memulai server, pastikan Rust dan Cargo tersedia
dan solusi server-pertama yang ditautkan tersedia dalam klona repositori Anda.

## Uji pemahaman Anda

Apakah Anda memulai server secara terpisah? Tidak. Klien menjalankannya sebagai proses
anak.

## Ringkasan

Klien memulai server Rust dan memanggil alat penjumlahannya.

## Langkah selanjutnya

Lanjutkan ke [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->