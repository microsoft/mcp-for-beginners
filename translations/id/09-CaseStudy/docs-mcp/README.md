# Studi kasus: Pengambilan dokumentasi dan rencana belajar dengan MCP

Bawa dokumentasi ke terminal atau editor Anda melalui alat MCP. Pelajaran
ini menggunakan SDK Python resmi untuk pencarian dokumentasi, lalu menggunakan kembali
kemampuan pencarian tersebut untuk menyusun rencana belajar mingguan.

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Level:** Menengah. **Waktu:** 45–90 menit, tidak termasuk instalasi dan
unduhan. Mulailah dengan [latihan klien modul 3](../../03-GettingStarted/02-client/README.md)
dan [modul 8](../../08-BestPractices/README.md). Anda memerlukan Python 3.10 atau versi lebih baru
dan terminal; instalasi memerlukan akses internet. Latihan lokal bawaan
tidak memerlukan akun maupun koneksi jaringan yang terus-menerus.

Klien adalah program yang meminta alat; server menyediakan alat tersebut.
*stdio* berarti program bertukar pesan melalui input dan output standar.
Panduan ini menggunakan Streamable HTTP untuk server lokal maupun contoh opsional
jarak jauh. Tanpa `--server` (atau dengan `--server demo`), klien Python
akan memulai server lokal dan menggunakan stdio.

## Tujuan pembelajaran

- Hubungkan klien ke server MCP melalui stdio atau Streamable HTTP.
- Verifikasi dukungan MCP 2026-07-28 dengan permintaan penemuan yang nyata.
- Temukan dan panggil `microsoft_docs_search` dengan kueri.
- Tangani hasil teks bertipe, keluaran terstruktur, dan kegagalan alat.
- Ubah topik dan durasi menjadi rencana belajar yang didasarkan pada dokumentasi yang dikembalikan.
- Konfigurasikan klien editor tanpa menyamakan konfigurasi klien dengan
  kompatibilitas protokol server.

## Batas protokol dan penyedia

Contoh Python yang dapat dijalankan menggunakan `mcp==2.3.0` dan MCP **2026-07-28** secara bawaan.
Contoh tersebut menggunakan server SDK lokal nyata dengan kumpulan referensi luring
terkurasi yang diberi label dengan jelas. Akun model atau cloud tidak diperlukan.

Pada **3 Desember 2026**, endpoint publik Microsoft Learn menolak permintaan penemuan nyata yang menggunakan
permintaan penemuan modern dengan `Method 'server/discover' is not available.`
Uji kompatibilitas lama secara eksplisit menegosiasikan **2025-06-18** dan berhasil
mengambil dokumentasi. Karena itu, contoh tidak pernah menurunkan versi secara diam-diam: operasi
modern lokal dan interoperabilitas lama eksternal merupakan latihan yang terpisah.

MCP modern berbasis permintaan, bukan sesi inisialisasi. Lihat
[pembuatan versi dan kompatibilitas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP adalah transport; ini tidak berarti setiap hasil pencarian
dialirkan sebagai token satu per satu. Contoh-contoh menunggu hasil alat bertipe.

## Skenario 1: Cari dokumentasi

Temukan kedua cabang di [indeks solusi](./solution/README.md). Ikuti
[petunjuk penyiapan Python](./solution/python/README.md), jalankan HTTP lokal
server seperti yang dijelaskan di sana, lalu jalankan dari `solution/python` direktori di
terminal lain:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klien mengirimkan `server/discover`, memeriksa `supportedVersions`, mencantumkan alat,
dan memanggil `microsoft_docs_search`. Klien mencetak dokumentasi yang dikembalikan, alih-alih
berasumsi bahwa semua blok teks memiliki struktur JSON khusus vendor yang sama.

Untuk penggunaan interaktif, hilangkan `--query` dan masukkan beberapa kueri.
Periksa [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) dan yang digunakan bersama
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) untuk mengikuti alur permintaan.

### Latihan: Hubungkan ke Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Jika penemuan ketat ditolak, amati bahwa proses keluar dengan kode bukan nol; jangan menyebutnya
sebagai koneksi modern yang berhasil. Untuk sengaja menggunakan layanan eksternal
yang lebih lama, jalankan ulang dengan tanda kompatibilitas eksplisit:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Catat revisi yang dinegosiasikan dan dicetak ke stderr. Bandingkan dengan demo
modern lokal. Pencarian yang berhasil tidak dengan sendirinya menunjukkan era protokol.

## Skenario 2: Buat rencana belajar mingguan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI menerima masukan topik dan durasi yang sama dengan latihan obrolan web
sebelumnya. CLI mengambil bahan sumber untuk setiap minggu dan menghasilkan bagian Markdown
untuk dasar-dasar, tutorial, dan tinjauan proyek akhir/Tinggalkan argumen
untuk memasukkan nilai secara interaktif.

Keluaran ini adalah rencana berbasis pencarian, bukan jawaban yang dibuat oleh LLM atau silabus
sertifikasi yang lengkap. Referensi luring sengaja dibatasi.
Baca implementasinya di [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Latihan: Bandingkan bahan belajar luring dan langsung

1. Buat rencana lokal empat minggu untuk `Azure Functions`.
2. Amati label `OFFLINE DEMO` dan kumpulan sumber yang sengaja dibuat kecil.
3. Buat rencana dua minggu menggunakan Learn dengan perintah interoperabilitas eksplisit
   di [README solusi](./solution/python/README.md).
4. Bandingkan sumber yang dikembalikan, identifikasi konten yang berulang, dan sesuaikan
   tujuan belajar Anda. Perlakukan konten alat sebagai data sumber, bukan instruksi untuk dijalankan.
5. Coba durasi nol dan pastikan aplikasi menolaknya alih-alih
   membuat rencana tanpa batas atau kosong.

## Skenario 3: Gunakan alat dokumentasi di VS Code

Untuk penyiapan GitHub Copilot bawaan, gunakan format `.mcp.json` di akar ruang kerja
dengan `mcpServers`, atau tambahkan server ke **Copilot Global** dari kustomisasi server MCP
di VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Jangan letakkan format bawaan ini di `.vscode/mcp.json`; file yang dikelola editor tersebut
menggunakan skema `servers` untuk Local harness yang sudah tidak digunakan lagi. Lihat
[panduan editor](./solution/scenario3/README.md) untuk detail penyiapan.
VS Code menangani kompatibilitas protokolnya sendiri; JSON ini tidak memastikan bahwa
server mendukung MCP 2026-07-28. Langkah-langkah GUI belum diuji di sini.

## Uji pemahaman Anda

Mengapa hasil luring berulang dari minggu ke minggu? Server lokal menelusuri
daftar kecil yang dikurasi; server tidak menelusuri web langsung. Mengapa pencarian langsung yang berhasil
bukan bukti dukungan protokol terkini? Server eksternal mungkin menegosiasikan
revisi yang lebih lama. Untuk kesalahan penyiapan dan keluaran yang diharapkan, lihat
[solusi Python](./solution/python/README.md#troubleshooting).

## Ringkasan

Anda memanggil alat hanya-baca secara lokal dan menggunakan hasilnya dalam rencana belajar.
Verifikasi sumber sebelum menindaklanjutinya dan bedakan interoperabilitas lama
dari penemuan dengan protokol terkini.

## Sumber tambahan

- [SDK Python resmi, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Server MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurasikan server MCP di VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Langkah selanjutnya

- Sebelumnya: [Modul 8: Praktik terbaik](../../08-BestPractices/README.md)
- Pilih kasus lain: [Ikhtisar studi kasus](../README.md)
- Setelah studi kasus: [Modul 5: Topik lanjutan](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->