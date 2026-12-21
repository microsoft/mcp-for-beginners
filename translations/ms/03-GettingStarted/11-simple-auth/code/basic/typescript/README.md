# Pengesahan bearer setempat

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan setempat yang dilindungi oleh kredensial bearer.

## Perkara yang akan dipelajari

Hantar token pengajaran bersama permintaan dan lihat token tidak sah ditolak.

## Prasyarat

Gunakan Node.js 26.14.0 LTS. Ini ialah kredensial pengajaran setempat, bukan pelayan
kebenaran OAuth atau reka bentuk pengesahan untuk persekitaran produksi. Pelaksanaan jauh
memerlukan HTTPS dan aliran kebenaran dalam spesifikasi.
Semak [pelajaran pengesahan](../../../README.md) terlebih dahulu.

## Sediakan dan jalankan

Dari direktori ini, pasang kebergantungan dan bina sampel:

```sh
npm ci
npm run build
```

Dalam PowerShell, jana token pengajaran rawak dan mulakan pelayan:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Salin token yang dipaparkan secara peribadi; jangan komitkannya atau kongsikan output terminal.
Dalam terminal PowerShell kedua di direktori ini, tetapkan
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` dan jalankan
`npm run client`.
Klien yang dipinkan menemui pelayan dan memanggil `get-current-time`.
Output menyenaraikan alat itu dan menyertakan masa UTC semasa; masanya berbeza-beza.
Pelayan hanya mengikat pada `127.0.0.1:8000`, menyemak Host dan Origin, serta mengesahkan
kredensial bearer pada setiap permintaan. Pelayan ini tidak mewujudkan sesi MCP.

Ubah nilai persekitaran klien untuk mengesahkan `401 Unauthorized`. Kredensial yang tiada
dan kredensial tanpa awalan `Bearer` juga ditolak.

## Konsep

Kredensial bearer memberikan akses kepada sesiapa sahaja yang mengemukakannya. Simpan secara peribadi.
Sampel ini membandingkan token setempat; ia tidak mengeluarkan atau mengesahkan token OAuth.

## Penyelesaian masalah

Jika klien tidak dapat menyambung, pastikan pelayan masih berjalan, kedua-dua
terminal menggunakan token yang sama dan port 8000 tidak digunakan oleh proses lain.

## Uji pemahaman anda

Adakah token pengajaran ini pelaksanaan OAuth untuk produksi? Tidak. Contoh ini
menggunakan kredensial bearer setempat dan tidak melaksanakan pelayan kebenaran.

## Ringkasan

Klien menghantar token pengajaran setempat bersama setiap permintaan kepada pelayan.

## Langkah seterusnya

Teruskan dengan [penyelesaian pengesahan](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->