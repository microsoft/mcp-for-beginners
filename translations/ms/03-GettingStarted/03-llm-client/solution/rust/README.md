# Menjalankan sampel ini

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sampel ini menggunakan SDK Rust rasmi `rmcp` 3.12.1.

Jalankan klien yang menghubungkan model kepada pelayan kalkulator setempat.

## Perkara yang akan dipelajari

Biarkan model memilih alat dan mengembalikan hasil alat untuk jawapan akhir.

## Prasyarat

Gunakan Rust 1.100.1 (edisi 2024); lihat [panduan pemasangan rasmi](https://www.rust-lang.org/tools/install).
Gunakan klon repositori penuh yang mengandungi pelayan Rust setara dan model Microsoft
Foundry yang telah digunakan. Jalankan arahan dari direktori ini. Permintaan kepada penyedia
mungkin dikenakan caj.
Gesaan aritmetik tetap dan takrif alat dihantar kepada penyedia, begitu juga
hasil alat apabila model memilih alat. Gunakan contoh yang tidak sensitif
jika anda mengubah gesaan.

Klien memanggil model Microsoft Foundry yang telah digunakan melalui titik akhir Azure OpenAI
v1.

> [!NOTE]
> Nilai yang diberikan kepada `model` ialah nama penggunaan Foundry anda, dan tidak semestinya
> nama model yang mendasarinya.

## -0- Konfigurasikan Microsoft Foundry

```bash
# zsh/bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

```powershell
# PowerShell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

## -1- Bina sampel

```bash
cargo build --locked
```

## -2- Jalankan sampel

```bash
cargo run --locked
```

Klien memulakan pelayan MCP kalkulator daripada `01-first-server/solution/rust`
direktorinya sendiri (dengan `cargo run`), mendapatkan senarai alatnya, dan meminta model yang telah digunakan untuk
menambah dua nombor. Jika model memilih `add`, klien memaparkan nama dan argumen yang dicadangkan untuk kelulusan. Masukkan
untuk menjalankannya `y` untuk menjalankan
alat itu; sebarang jawapan lain, atau menjalankannya tanpa terminal interaktif, menolak
panggilan tersebut. Kelulusan tidak membuktikan bahawa alat itu selamat. Jika diluluskan, klien
menghantar hasilnya kembali kepada model dan mencetak jawapan akhir. Perkataan dan tingkah laku model
mungkin berbeza. Output mungkin kelihatan seperti:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Sambungan MCP menggunakan `server/discover` tanpa jabat tangan pemulaan.
SDK melampirkan versi dan keupayaan klien pada setiap permintaan.

## -3- Uji tanpa kelayakan awan

```bash
cargo test --locked
```

Ujian ini menggunakan olokan setempat bagi titik akhir model dan pelayan MCP Rust sebenar.
Ujian ini memastikan alat yang dipilih model ditolak apabila input bukan interaktif.
Pembantu kelulusan turut diuji dengan jawapan yang diluluskan, ditolak dan kosong.
Ia tidak memanggil Azure atau memerlukan kunci. Pelaksanaan Foundry langsung
memerlukan penggunaan dan kelayakan anda sendiri.

## Perkara yang telah dipelajari

Tukarkan skema alat MCP kepada takrif fungsi model dan kembalikan hasil alat kepada model.

## Penyelesaian masalah

Jika pelayan tidak dapat dimulakan, pastikan klon penuh itu mengandungi pelayan Rust
setara. Untuk ralat penyedia, semak titik akhir, penggunaan dan kunci dalam
terminal yang sama tanpa berkongsi kunci.

## Uji kefahaman anda

Adakah `cargo test` menghubungi model awan? Tidak. Ia menggunakan olokan model setempat.

## Ringkasan

Klien menjalankan alat yang dipilih model dan mengembalikan hasilnya kepada model.

## Langkah seterusnya

Teruskan dengan [menggunakan pelayan dalam VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->