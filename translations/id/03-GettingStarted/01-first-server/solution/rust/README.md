# Server pertama Rust

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh ini menggunakan SDK Rust resmi `rmcp` 3.12.1.

Jalankan server Rust lokal yang menyediakan alat penjumlahan.

## Yang akan Anda pelajari

Jalankan server melalui stdio dan periksa alatnya.

## Prasyarat

Gunakan Rust 1.100.1 (edisi 2024); lihat [rustup](https://rustup.rs/). Inspector
perintah juga memerlukan [Node.js](https://nodejs.org/).
Jalankan perintah di bawah ini dari direktori ini.
Tinjau [pelajaran server pertama](../../README.md).

## -1- Instal dependensi dan bangun proyek

```bash
cargo build --locked
```

## -2- Jalankan contoh

```bash
cargo run --locked
```

Server menggunakan transport stdio dan menunggu klien melalui stdin. Cargo mungkin
menampilkan informasi build. Tekan `Ctrl+C` untuk menghentikannya.

## -3- Uji contoh

Jalankan pengujian aritmetika, klien SDK resmi, dan protokol mentah:

```bash
cargo test --locked
```

Klien menggunakan `server/discover`, lalu mengirim versi dan kapabilitas dalam setiap
permintaan `_meta`. Tidak diperlukan jabat tangan inisialisasi. Pengujian juga memeriksa
`resultType`, petunjuk cache daftar, dan penolakan versi protokol yang tidak didukung.

### Siapkan MCP Inspector 2.18.0

Perintah di bawah ini menggunakan CLI yang dibuat dari
[sumber resmi Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Jika paket npm yang cocok tidak tersedia di registri Anda, bangun dari sumber.
Jalankan perintah berikut di direktori alat yang terpisah:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

Di PowerShell, gunakan [panduan build dari sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
lalu atur `$env:INSPECTOR_CLI = $inspector`. Gunakan `$env:INSPECTOR_CLI` sebagai pengganti
di bawah ini, dan ganti setiap `"$INSPECTOR_CLI"` di akhir baris `\` dengan tanda backtick.
Kembali ke direktori contoh Rust sebelum menjalankan perintah Inspector.
Inspector memfilter lingkungan server. Untuk instalasi Rust khusus sesi,
teruskan `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, serta
`CARGO_TARGET_DIR` secara eksplisit dengan opsi `-e KEY=VALUE` berulang sebelum `--`.

Inspector memulai salinan servernya sendiri, jadi Anda tidak perlu membiarkan server
dari langkah 2 tetap berjalan.

Untuk melihat daftar alat, jalankan:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Anda akan melihat alat `add` dengan parameter `a` dan `b` bertipe angka.

Untuk memanggil alat, jalankan:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Konten alat yang dikembalikan seharusnya mencakup `3` dan menunjukkan bahwa tidak ada kesalahan alat.

Inspector menampilkan konten alat, bukan seluruh amplop wire. Pengujian protokol
mentah secara terpisah memverifikasi `resultType: "complete"`. Opsi
`--protocol-era modern` memilih protokol berbasis penemuan.

## Yang telah Anda pelajari

Sediakan alat kalkulator bertipe melalui stdio dan temukan alat tersebut dengan
permintaan MCP mandiri.

## Pemecahan masalah

Jika Inspector tidak dapat memulai server, pastikan Rust dan Cargo telah terpasang
dan `cargo build --locked` berhasil dijalankan di direktori ini.

## Uji pemahaman Anda

Apakah Inspector memerlukan server dari langkah 2 untuk tetap berjalan? Tidak. Perintah
Inspector yang ditampilkan memulai servernya sendiri.

## Ringkasan

Inspector memulai server dan memanggil alat penjumlahannya melalui stdio.

## Selanjutnya

Lanjutkan dengan [klien pertama Anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->