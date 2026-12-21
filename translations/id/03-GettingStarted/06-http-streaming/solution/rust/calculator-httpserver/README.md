# Server Rust Streamable HTTP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server kalkulator Rust lokal melalui Streamable HTTP.

## Yang akan Anda pelajari

Menyajikan dan menguji alat penjumlahan melalui HTTP.

## Prasyarat

Gunakan SDK Rust resmi `rmcp` 3.12.1 dan Node.js untuk Inspector.
Gunakan Rust 1.100.1 (edisi 2024).
Jalankan perintah di bawah ini dari direktori ini.
Tinjau [pelajaran Streamable HTTP](../../../README.md).

## -1- Instal dependensi dan bangun proyek

```bash
cargo build --locked
```

## -2- Jalankan contoh

```bash
cargo run --locked
```

Server mendengarkan di `http://127.0.0.1:8000` dan menyajikan MCP melalui Streamable HTTP
di `/mcp`. Siapkan CLI Inspector 2.18.0 yang dibangun dari sumber seperti dijelaskan dalam
[petunjuk server pertama](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
lalu uji dalam mode protokol modern:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Pemanggilan alat mengembalikan teks `6` dengan `isError: false`. Di PowerShell, gunakan
`$env:INSPECTOR_CLI` sebagai pengganti `"$INSPECTOR_CLI"` dan ganti setiap
`\` di akhir dengan tanda backtick.

Ini adalah contoh pembelajaran lokal tanpa autentikasi, bukan deployment produksi.
Server hanya terikat ke loopback dan memeriksa header `Host` . Permintaan browser dengan header
`Origin` akan ditolak; klien baris perintah tanpa `Origin` diizinkan.

Setiap permintaan membawa konteks protokolnya sendiri di `_meta` dan header standar
`Mcp-Method` header (`Mcp-Name` untuk pemanggilan alat). Server menggunakan respons
tanpa status, bukan handshake inisialisasi, ID sesi, atau aliran peristiwa GET.

## -3- Uji contoh

```bash
cargo test --locked
```

Pengujian mengikat port loopback yang tidak digunakan dan menjalankan penemuan, pencantuman, serta penjumlahan
dengan klien Rust resmi dan permintaan HTTP mentah. Pengujian memeriksa tipe hasil,
petunjuk cache daftar, versi yang tidak didukung, origin dan host browser yang ditolak,
serta tidak adanya ID sesi dan endpoint GET.

## Yang telah Anda pelajari

Menyajikan alat kalkulator melalui Streamable HTTP tanpa status dengan konteks per permintaan.

## Pemecahan masalah

Jika Inspector tidak dapat terhubung, periksa apakah server berjalan di port 8000 dan
apakah port tersebut sedang digunakan proses lain.

## Uji pemahaman Anda

Apakah server loopback ini merupakan deployment produksi? Tidak. Server ini tidak mengautentikasi
pemanggil dan ditujukan untuk pembelajaran lokal.

## Ringkasan

Server ini menyediakan alat penjumlahan lokal tanpa autentikasi melalui HTTP.

## Selanjutnya

Lanjutkan dengan [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->