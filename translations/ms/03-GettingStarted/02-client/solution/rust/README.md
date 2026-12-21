# Klien kalkulator Rust

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh ini menggunakan SDK Rust rasmi `rmcp` 3.12.1.

Jalankan klien yang memulakan pelayan kalkulator Rust setempat.

## Perkara yang akan dipelajari

Temui pelayan dan panggil alat tambahannya melalui stdio.

## Prasyarat

Gunakan Rust 1.100.1 (edisi 2024). Klien ini memulakan
[pelayan Rust pertama](../../../01-first-server/solution/rust/README.md) dengan
`cargo run --quiet --locked`; pemasangan .NET tidak diperlukan.
Gunakan klon repositori penuh dan jalankan arahan dari direktori ini.
Semak [pelajaran klien pertama](../../README.md).

## -1- Pasang kebergantungan dan bina projek

```bash
cargo build --locked
```

## -2- Jalankan sampel

```bash
cargo run --locked
```

Anda tidak perlu memulakan pelayan sendiri. Klien menyenaraikan `add` alat
dan melaporkan `Result: 5`; log pelayan juga muncul pada stderr. Butiran penemuan lain
bergantung pada pelayan.

Klien secara jelas memilih mod penemuan dan bukannya mod
pemulaan legasi SDK. Setiap permintaan membawa versi dan keupayaan klien;
pelayan menolak versi yang tidak disokong.

## -3- Uji sampel

```bash
cargo test --locked
```

Ujian ringkas memulakan klien ini, yang menemui pelayan Rust sebenar, menyenaraikan
alatnya dan memanggil `add`.

## Perkara yang dipelajari

Mulakan pelayan proses anak dan gunakan penemuan, penyenaraian alat dan panggilan alat
melalui stdio.

## Penyelesaian masalah

Jika klien tidak dapat memulakan pelayan, pastikan Rust dan Cargo tersedia
dan penyelesaian pelayan pertama yang dipautkan wujud dalam klon repositori anda.

## Uji pemahaman anda

Adakah anda memulakan pelayan secara berasingan? Tidak. Klien melancarkannya sebagai anak
proses.

## Ringkasan

Klien memulakan pelayan Rust dan memanggil alat tambahannya.

## Langkah seterusnya

Teruskan dengan [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->