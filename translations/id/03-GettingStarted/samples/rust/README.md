# Contoh kalkulator Rust

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh opsional ini menyertai [server pertama Anda](../../01-first-server/README.md)
dan menggunakan SDK Rust resmi `rmcp` 3.12.1.

Gunakan Rust 1.100.1 (edisi 2024).

## Yang akan Anda pelajari

Jalankan kalkulator lokal dan kenali cara kalkulator melaporkan pembagian yang tidak valid.

## Prasyarat

Tinjau pelajaran server pertama di atas dan gunakan Rust 1.100.1. Inspector juga
memerlukan Node.js.

Berikut bagian kalkulator dari [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

#[tool_router]
impl Calculator {
    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }

    #[tool(description = "Subtracts b from a")]
    async fn subtract(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a - b).to_string()
    }

    #[tool(description = "Multiply a with b")]
    async fn multiply(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a * b).to_string()
    }

    #[tool(description = "Divides a by b")]
    async fn divide(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> CallToolResult {
        if b == 0.0 {
            CallToolResult::error(vec![ContentBlock::text("Division by zero")])
        } else {
            CallToolResult::success(vec![ContentBlock::text((a / b).to_string())])
        }
    }
}
```

## Instalasi

Dari `03-GettingStarted/samples/rust`, jalankan:

```bash
cargo build --locked
```

## Jalankan

```bash
cargo run --locked
```

Server menunggu klien melalui stdin dan menggunakan stdout untuk pesan protokol.
Stdio adalah koneksi input standar dan output standar yang digunakan oleh klien.
Klien menyertakan versi protokol dan kapabilitas klien dalam setiap permintaan,
jadi tidak diperlukan jabat tangan inisialisasi. Klien dapat memanggil `server/discover`
terlebih dahulu untuk mengetahui kemampuan server, atau mengirim permintaan biasa seperti
`tools/list` terlebih dahulu; keduanya valid.

## Pengujian

```bash
cargo test --locked
```

Pengujian mencakup operasi aritmetika, pembagian dengan nol, dan klien SDK resmi yang
menemukan server, mencantumkan alat dalam urutan deterministik, dan memanggil setiap alat.
Pembagian dengan nol adalah kesalahan alat (`isError: true`), bukan hasil teks yang berhasil.

Siapkan CLI Inspector 2.18.0 yang dibangun dari sumber menggunakan
[instruksi server pertama](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Untuk memeriksa pemanggilan alat, jalankan dalam mode protokol modern:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Di PowerShell, gunakan `$env:INSPECTOR_CLI` sebagai pengganti `"$INSPECTOR_CLI"` dan
ganti `\` di bagian akhir dengan tanda backtick.
Hasil penjumlahan seharusnya memuat `5`.

## Yang telah Anda pelajari

Sediakan beberapa alat bertipe melalui stdio dan laporkan kesalahan perhitungan secara eksplisit.

## Periksa pemahaman Anda

Apa yang terjadi jika pembaginya nol? Alat mengembalikan hasil berupa kesalahan.

## Pemecahan masalah

Jika server gagal dibangun, periksa apakah Rust dan Cargo sudah terinstal dan apakah
Anda menjalankan perintah build di direktori ini.

## Ringkasan

Server lokal menyediakan alat aritmetika dan menolak pembagian dengan nol.

## Selanjutnya

Lanjutkan dengan [klien pertama Anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->