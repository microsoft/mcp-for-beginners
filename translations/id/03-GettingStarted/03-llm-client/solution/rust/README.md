# Menjalankan sampel ini

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sampel ini menggunakan Rust SDK resmi `rmcp` 3.12.1.

Jalankan klien yang menghubungkan model ke server kalkulator lokal.

## Yang akan Anda pelajari

Biarkan model memilih alat dan mengembalikan hasil alat untuk jawaban akhir.

## Prasyarat

Gunakan Rust 1.100.1 (edisi 2024); lihat [panduan instalasi resmi](https://www.rust-lang.org/tools/install).
Gunakan klona repositori lengkap yang berisi server Rust saudara dan deployment model Microsoft
Foundry. Jalankan perintah dari direktori ini. Permintaan penyedia
dapat dikenai biaya.
Prompt aritmetika tetap dan definisi alat dikirim ke penyedia, begitu pula
hasil alat ketika model memilih alat. Gunakan contoh yang tidak sensitif
jika Anda mengubah prompt.

Klien memanggil model Microsoft Foundry yang di-deploy melalui endpoint Azure OpenAI
v1.

> [!NOTE]
> Nilai yang diteruskan sebagai `model` adalah nama deployment Foundry Anda, belum tentu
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

## -1- Bangun sampel

```bash
cargo build --locked
```

## -2- Jalankan sampel

```bash
cargo run --locked
```

Klien memulai server MCP kalkulator dari `01-first-server/solution/rust`
itu sendiri (dengan `cargo run`), mengambil daftar alatnya, dan meminta model yang di-deploy untuk
menambahkan dua angka. Jika model memilih `add`, klien menampilkan usulan
nama dan argumen untuk disetujui. Masukkan `y` untuk menjalankan
alat tersebut; jawaban lain, atau menjalankannya tanpa terminal interaktif, menolak
pemanggilan. Persetujuan tidak memastikan bahwa alat aman. Jika disetujui, klien
mengirimkan hasilnya kembali ke model dan mencetak jawaban akhir. Redaksi dan perilaku model
dapat bervariasi. Output dapat menyerupai:

```text
Approve tool call {"arguments":{"a":3,"b":2},"tool":"add"}? [y/N] y
⚡ Calling tool: add
🤖 The sum of 3 and 2 is 5.
```

Koneksi MCP menggunakan `server/discover` tanpa handshake inisialisasi.
SDK menyertakan versi dan kemampuan klien pada setiap permintaan.

## -3- Uji tanpa kredensial cloud

```bash
cargo test --locked
```

Pengujian menggunakan mock lokal dari endpoint model dan server MCP Rust yang sebenarnya.
Pengujian ini memeriksa bahwa alat yang dipilih model ditolak ketika masukan tidak interaktif.
Helper persetujuan juga diuji dengan jawaban disetujui, ditolak, dan kosong.
Pengujian ini tidak memanggil Azure atau memerlukan kunci. Proses
Foundry langsung memerlukan deployment dan kredensial Anda sendiri.

## Yang telah Anda pelajari

Ubah skema alat MCP menjadi definisi fungsi model dan kembalikan hasil alat ke model.

## Pemecahan masalah

Jika server tidak dapat dimulai, periksa apakah klona lengkap menyertakan
server Rust. Untuk kesalahan penyedia, periksa endpoint, deployment, dan kunci di
terminal yang sama tanpa membagikan kunci.

## Uji pemahaman Anda

Apakah `cargo test` menghubungi model cloud? Tidak. Ini menggunakan mock model lokal.

## Ringkasan

Klien menjalankan alat yang dipilih model dan mengembalikan hasilnya ke model.

## Selanjutnya

Lanjutkan dengan [menggunakan server di VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->