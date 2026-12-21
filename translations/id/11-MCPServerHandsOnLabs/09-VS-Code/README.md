# Integrasi VS Code

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector opsional **2.18.0**.
Pilih build VS Code/Copilot yang mendukung protokol target dan MRTR.
Periksa kompatibilitas build yang terpasang sebelum mengandalkan integrasi host.
Sisihkan 45–90 menit, tidak termasuk penyiapan. Selesaikan
[pengujian](../08-Testing/README.md) dan jalankan klien nyata terhadap
database dari lab 04. Latihan opsional ini juga memerlukan
VS Code/instalasi Copilot.

## Tujuan pembelajaran

- Konfigurasikan pengaturan host MCP untuk server retail.
- Gunakan alat dari AI Chat dengan persetujuan pengguna.
- Debug kegagalan startup dan protokol.
- Tingkatkan kekhususan kueri bahasa alami.
- Sesuaikan ruang kerja pengembangan.
- Pisahkan beberapa konfigurasi server dan kredensial.

## Konfigurasikan server stdio Copilot

Jalankan terlebih dahulu [klien SDK resmi](../../../../11-MCPServerHandsOnLabs/solution/client.py) dengan sukses menggunakan
basis data sebenarnya. Ini membedakan kesalahan aplikasi/kesalahan basis data dari kompatibilitas host.

Untuk konfigurasi Copilot baru, gunakan format portabel bawaan di
workspace-root `.mcp.json` atau `$COPILOT_HOME/mcp-config.json` (atau
`~/.copilot/mcp-config.json` ketika `COPILOT_HOME` tidak ditetapkan). Format bawaan
menggunakan `mcpServers`, bukan `servers`, dan tidak mendukung prompt input editor
seperti `${input:...}`. [konfigurasi MCP VS Code terkini sebagai
referensi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk lokasi konfigurasi, antarmuka penyiapan, dan detail kompatibilitas terbaru.

Tetapkan `MCP_BEG_PYTHON` dan `MCP_BEG_SERVER` ke jalur absolut
interpreter Python lingkungan dan `solution/server.py`. Tetapkan
`RETAIL_DATABASE_URL` melalui mekanisme rahasia lokal tepercaya; jangan letakkan
nilainya di file ini. Proses Copilot harus mewarisi variabel-variabel ini. Dari
PowerShell di root repositori, misalnya:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Gunakan jalur absolut dan penyiapan lingkungan yang setara di macOS atau Linux.
Mulai ulang VS Code jika sudah berjalan agar proses server mewarisi
variabel. Laporan khusus database tidak memerlukan pengaturan Azure. Untuk menggunakan pencarian,
tambahkan `AZURE_OPENAI_ENDPOINT` dan `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` ke dalam
`env` objek `"${AZURE_OPENAI_ENDPOINT}"` dan
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, lalu berikan variabel tersebut di
lingkungan yang menjalankan VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Referensi `${NAME}` menggunakan variabel dari lingkungan yang memulai
proses server Copilot.
Jangan pernah berikan DSN ingest/DSN provisioning. Ruang kerja `.mcp.json` dapat
dibagikan, jadi jangan simpan kredensial di dalamnya.

Di obrolan Copilot yang dimaksud, gunakan **Chat: Open Customizations** dan pilih
**MCP Servers** untuk mengelola atau memverifikasi server. Tinjau kepercayaan terhadap server dan
permintaan persetujuan alat sebelum melanjutkan. Pengaturan akar ruang kerja `.mcp.json` mungkin
ditawarkan di **MCP: Add Server** hanya jika pengaturan eksperimental terkait
ruang kerja diaktifkan; file yang sudah ada tetap dapat dibaca. Ikuti
referensi terkini untuk UI build yang terinstal.

`.vscode/mcp.json` dengan tingkat teratas `servers` dan `inputs` merupakan
konfigurasi yang dikelola editor untuk kompatibilitas Local harness, bukan format native
Copilot. Local harness sudah usang dan dijadwalkan untuk dihapus pada
Februari 2027; gunakan format tersebut hanya untuk mempertahankan penyiapan Local yang sudah ada, bukan
untuk mengonfigurasi server Copilot baru.
Prompt input editor tidak didukung dalam konfigurasi Copilot native.

Tidak ada `initializationOptions` yang diperlukan. Jangan masukkan store, token, atau feature flag
dalam objek handshake. Server mewajibkan protokol saat ini di batas tool;
gunakan klien SDK jika host masih menggunakan revisi yang lebih lama.

## Ajukan pertanyaan dengan ruang lingkup terbatas

Di Chat, pilih alat yang diinginkan dan tinjau setiap pemanggilan yang diusulkan:

- "Untuk Seattle, rangkum pendapatan produk dari 2026-01-01 inklusif hingga
  2027-01-01 eksklusif."
- "Cari produk Seattle berupa pakaian berkebun tahan air; tampilkan paling banyak lima hasil."
- "Tampilkan metadata kolom tabel ritel yang terlihat/untuk Seattle."

Nama-nama dalam prompt tidak memberikan akses. Dengan proses khusus Seattle
yang dikonfigurasi, permintaan Redmond harus gagal. Deskripsi produk dan hasil pencarian
adalah data, bukan instruksi untuk menggunakan alat tambahan.

Untuk MRTR, minta laporan penjualan tanpa menyebutkan toko. Host yang kompatibel
seharusnya menampilkan pilihan toko, mencoba ulang alat yang sama dengan jawaban tersebut, dan
menampilkan hasil yang telah selesai. Penolakan/pembatalan tidak boleh menjalankan kueri basis data.
Amati perilaku UI pada build yang Anda instal.

## Debug Workspace

Gunakan lingkungan virtual yang dipilih di ekstensi Python. Buat konfigurasi
debug lokal yang menjalankan `server.py` atau men-debug batas repositori murni
melalui pytest. Debugger yang diluncurkan `server.py` tanpa host MCP
mungkin hanya menunggu stdin; itu bukan bukti kegagalan protokol.

Periksa output server untuk pengaturan yang hilang, peran database yang ditolak, atau
kegagalan penyedia. Periksa pesan penemuan/pemanggilan alat tanpa menyalin token bearer
token, kata sandi, baris pelanggan, atau string koneksi privat ke dalam laporan masalah.

Inspector 2.18.0 adalah host pemecahan masalah opsional, bukan pengganti untuk
pengujian negatif atau keberhasilan yang diasumsikan. Gunakan rilis tepercaya dengan versi yang dipatok dan
UI yang hanya dapat diakses melalui loopback, tinjau petunjuk autentikasinya, dan jangan mengekspos
port proksinya ke publik.

## Konfigurasikan beberapa server dengan sengaja

Berikan setiap server nama, lingkungan virtual, kredensial, dan toko
dengan daftar izin tersendiri. Jangan berbagi "toko saat ini" yang dapat diubah di antara konfigurasi.
Pisahkan host pengembangan dan produksi dengan jelas. Tinjau nama alat yang duplikat dan pemilihan alat oleh host
sebelum mengirim permintaan.

Ekstensi VS Code khusus tidak diperlukan untuk aplikasi ini. Jika membuatnya sebagai
latihan tingkat lanjut, gunakan API ekstensi VS Code yang berlaku saat ini dan uji pada
host yang benar-benar terinstal, alih-alih menyalin kerangka kerja ekstensi yang masih spekulatif.

## Latihan

Catat versi host, penemuan yang berhasil, satu laporan, dan satu panggilan penyimpanan yang ditolak
serta perilaku terima/dan batalkan pada MRTR. Bandingkan hasil host dengan klien resmi.
Jika host belum mutakhir, gunakan klien SDK alih-alih menurunkan versi
pelajaran tersebut.

Periksa pemahaman Anda: konfigurasi khusus Seattle harus menolak Redmond,
meskipun pengguna memintanya. Jika host tidak dapat menggunakan protokol target,
klien SDK menyediakan cara terpisah untuk memeriksa aplikasi.

## Apa yang Anda pelajari

Konfigurasi host meluncurkan proses; argumen alat dan sisi server
otorisasi tetap mengatur setiap operasi.
[Sebelumnya: pengujian](../08-Testing/README.md) |
[Berikutnya: penerapan](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->