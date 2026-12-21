# Pelayan Rust pertama

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sampel ini menggunakan SDK Rust rasmi `rmcp` 3.12.1.

Jalankan pelayan Rust setempat yang menyediakan alat penambahan.

## Perkara yang akan anda pelajari

Mulakan pelayan melalui stdio dan periksa alatnya.

## Prasyarat

Gunakan Rust 1.100.1 (edisi 2024); lihat [rustup](https://rustup.rs/). Inspector
Perintah juga memerlukan [Node.js](https://nodejs.org/).
Jalankan arahan di bawah dari direktori ini.
Semak [pelajaran pelayan pertama](../../README.md).

## -1- Pasang kebergantungan dan bina projek

```bash
cargo build --locked
```

## -2- Jalankan sampel

```bash
cargo run --locked
```

Pelayan menggunakan pengangkutan stdio dan menunggu klien pada stdin. Cargo mungkin memaparkan maklumat binaan. Tekan
untuk menghentikannya. `Ctrl+C` untuk menghentikannya.

## -3- Uji sampel

Jalankan ujian aritmetik, klien SDK rasmi dan protokol mentah:

```bash
cargo test --locked
```

Klien menggunakan `server/discover`, kemudian menghantar versi dan keupayaan dalam setiap
permintaan `_meta`. Jabat tangan pemulaan tidak diperlukan. Ujian ini turut menyemak
`resultType`, petunjuk cache senarai dan penolakan versi protokol yang tidak disokong.

### Sediakan MCP Inspector 2.18.0

Arahan di bawah menggunakan CLI yang dibina daripada
[sumber rasmi Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Jika pakej npm yang sepadan tidak tersedia dalam pendaftaran anda, bina daripada sumber.
Dalam direktori alat yang berasingan, jalankan:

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

Dalam PowerShell, gunakan [panduan binaan sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
kemudian tetapkan `$env:INSPECTOR_CLI = $inspector`. Gunakan `$env:INSPECTOR_CLI` sebagai ganti
di bawah, dan gantikan setiap `"$INSPECTOR_CLI"` di hujung `\` dengan aksen belakang.
Kembali ke direktori sampel Rust sebelum menjalankan arahan Inspector.
Inspector menapis persekitaran pelayan. Untuk pemasangan Rust bagi sesi ini sahaja, hantarkan
pemasangan Rust bagi sesi ini sahaja, hantarkan `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, dan
`CARGO_TARGET_DIR` secara jelas dengan pilihan `-e KEY=VALUE` sebelum `--`.

Inspector memulakan salinan pelayannya sendiri, jadi anda tidak perlu membiarkan pelayan dari langkah 2 berjalan.
dari langkah 2 berjalan.

Untuk menyenaraikan alat, jalankan:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Anda sepatutnya melihat alat `add` dengan parameternya `a` dan `b` parameter nombor.

Untuk memanggil alat, jalankan:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Kandungan alat yang dikembalikan sepatutnya merangkumi `3` dan menunjukkan bahawa tiada ralat alat.

Inspector memaparkan kandungan alat, bukan sampul wayar yang lengkap. Ujian protokol mentah mengesahkan secara berasingan
ujian protokol mentah mengesahkan secara berasingan `resultType: "complete"`. Pilihan
`--protocol-era modern` memilih protokol berasaskan penemuan.

## Perkara yang telah anda pelajari

Sediakan alat kalkulator bertip melalui stdio dan temuinya dengan permintaan MCP
MCP yang kendiri.

## Penyelesaian masalah

Jika Inspector tidak dapat memulakan pelayan, pastikan Rust dan Cargo telah dipasang
dan `cargo build --locked` berjaya dalam direktori ini.

## Semak pemahaman anda

Adakah Inspector memerlukan pelayan dari langkah 2 untuk terus berjalan? Tidak. Arahan Inspector yang ditunjukkan
memulakan pelayannya sendiri.

## Ringkasan

Inspector memulakan pelayan dan memanggil alat penambahannya melalui stdio.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->