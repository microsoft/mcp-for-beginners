# Contoh kalkulator Rust

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh pilihan ini mengiringi [pelayan pertama anda](../../01-first-server/README.md)
dan menggunakan SDK Rust rasmi `rmcp` 3.12.1.

Gunakan Rust 1.100.1 (edisi 2024).

## Perkara yang akan anda pelajari

Jalankan kalkulator setempat dan kenal pasti cara kalkulator melaporkan pembahagian yang tidak sah.

## Prasyarat

Semak pelajaran pelayan pertama di atas dan gunakan Rust 1.100.1. Inspector juga
memerlukan Node.js.

Berikut ialah bahagian kalkulator daripada [`src/main.rs`](../../../../../03-GettingStarted/samples/rust/src/main.rs):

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

## Pasang

Daripada `03-GettingStarted/samples/rust`, jalankan:

```bash
cargo build --locked
```

## Jalankan

```bash
cargo run --locked
```

Pelayan menunggu klien pada stdin dan menggunakan stdout untuk mesej protokol.
Stdio ialah sambungan input standard dan output standard yang digunakan oleh klien.
Klien menyertakan versi protokol dan keupayaan klien dalam setiap permintaan,
jadi jabat tangan pemulaan tidak diperlukan. Klien boleh memanggil `server/discover`
terlebih dahulu untuk mengetahui perkara yang disokong oleh pelayan, atau menghantar permintaan biasa seperti
`tools/list` terlebih dahulu; kedua-duanya sah.

## Uji

```bash
cargo test --locked
```

Ujian merangkumi operasi aritmetik, pembahagian dengan sifar dan klien SDK rasmi yang
menemui pelayan, menyenaraikan alat dalam susunan deterministik dan memanggil setiap alat.
Pembahagian dengan sifar ialah ralat alat (`isError: true`), bukannya hasil teks yang berjaya.

Sediakan CLI Inspector 2.18.0 yang dibina daripada kod sumber menggunakan
[arahan pelayan pertama](../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180).
Untuk memeriksa panggilan alat, jalankan dalam mod protokol moden:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=3 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Dalam PowerShell, gunakan `$env:INSPECTOR_CLI` sebagai ganti `"$INSPECTOR_CLI"` dan
gantikan `\` di hujung dengan tanda aksen grave.
Hasil penambahan sepatutnya mengandungi `5`.

## Perkara yang telah anda pelajari

Dedahkan berbilang alat bertip melalui stdio dan laporkan ralat pengiraan dengan jelas.

## Uji pemahaman anda

Apakah yang berlaku apabila pembahagi ialah sifar? Alat itu memulangkan hasil ralat.

## Penyelesaian masalah

Jika pelayan tidak dapat dibina, pastikan Rust dan Cargo telah dipasang dan
anda menjalankan perintah binaan dalam direktori ini.

## Ringkasan

Pelayan setempat mendedahkan alat aritmetik dan menolak pembahagian dengan sifar.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->