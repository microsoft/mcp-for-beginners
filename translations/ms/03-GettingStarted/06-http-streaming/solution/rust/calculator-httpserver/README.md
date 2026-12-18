# Pelayan Rust Streamable HTTP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan kalkulator Rust tempatan melalui Streamable HTTP.

## Perkara yang akan anda pelajari

Sediakan dan uji alat penambahan melalui HTTP.

## Prasyarat

Gunakan SDK Rust rasmi `rmcp` dan Node.js untuk Inspector.
Gunakan Rust 1.100.1 (edisi 2024).
Jalankan arahan di bawah dari direktori ini.
Semak [pelajaran Streamable HTTP](../../../README.md).

## -1- Pasang kebergantungan dan bina projek

```bash
cargo build --locked
```

## -2- Jalankan contoh

```bash
cargo run --locked
```

Pelayan mendengar pada `http://127.0.0.1:8000` dan menyediakan MCP melalui Streamable HTTP
pada `/mcp`. Sediakan CLI Inspector 2.18.0 yang dibina daripada sumber seperti yang diterangkan dalam
[arahan pelayan pertama](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
kemudian uji dalam mod protokol moden:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Panggilan alat mengembalikan teks `6` dengan `isError: false`. Dalam PowerShell, gunakan
`$env:INSPECTOR_CLI` sebagai ganti `"$INSPECTOR_CLI"` dan gantikan setiap aksara di hujung
`\` dengan backtick.

Ini ialah contoh pembelajaran tempatan tanpa pengesahan, bukan penggunaan produksi.
Ia hanya mengikat pada loopback dan memeriksa pengepala `Host` . Permintaan pelayar dengan pengepala
`Origin` ditolak; klien baris perintah tanpa `Origin` dibenarkan.

Setiap permintaan membawa konteks protokolnya sendiri dalam `_meta` dan pengepala
`Mcp-Method` standard (`Mcp-Name` untuk panggilan alat).
Pelayan menggunakan respons tanpa keadaan, bukannya jabat tangan pemulaan, ID sesi atau strim peristiwa GET.

## -3- Uji contoh

```bash
cargo test --locked
```

Ujian mengikat pada port loopback yang tidak digunakan dan menguji penemuan, penyenaraian serta penambahan
dengan klien Rust rasmi dan permintaan HTTP mentah. Ujian ini memeriksa jenis hasil,
petunjuk cache senarai, versi yang tidak disokong, asal dan hos pelayar yang ditolak,
serta ketiadaan ID sesi dan titik akhir GET.

## Perkara yang telah anda pelajari

Sediakan alat kalkulator melalui Streamable HTTP tanpa keadaan dengan konteks bagi setiap permintaan.

## Penyelesaian masalah

Jika Inspector tidak dapat bersambung, pastikan pelayan sedang berjalan pada port 8000 dan
tiada proses lain menggunakan port itu.

## Uji pemahaman anda

Adakah pelayan loopback ini penggunaan produksi? Tidak. Ia tidak mengesahkan
pemanggil dan bertujuan untuk pembelajaran tempatan.

## Ringkasan

Pelayan ini menyediakan alat penambahan tempatan tanpa pengesahan melalui HTTP.

## Langkah seterusnya

Teruskan dengan [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->