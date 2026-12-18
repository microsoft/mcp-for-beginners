# Lab 4: Otomatiskan alur kerja GitHub dan VS Code

Bangun alat MCP yang mengkloning repositori GitHub dengan otorisasi eksplisit dan membuka
folder hasilnya di VS Code dengan MCP SDK **2.3.0**.
Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tingkat:** Menengah. **Waktu:** 45–90 menit, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud.

## Tujuan pembelajaran

- Pisahkan maksud model dari otorisasi operator.
- Batasi akses sistem berkas dan proses sebelum menambahkan alat ke agen.
- Kembalikan hasil bertipe dan kesalahan eksekusi yang eksplisit.
- Uji alat yang menimbulkan efek samping melalui rute MCP sesungguhnya dengan fixture terisolasi.
- Bedakan kode pembelajaran lokal dari layanan produksi yang terautentikasi.

## Prasyarat

Selesaikan [Labs 1–3](../README.md#learning-path). Instal CPython **3.13.17**
dan Git. Peluncuran editor sungguhan juga memerlukan VS Code atau VS Code
Insiders dan persetujuan eksplisit operator. Debugging menggunakan debugpy opsional
**1.8.22** dan [Inspector **2.18.0**](../inspector/README.md).
Pengujian tidak memerlukan langganan model.

## Rancang alat

Baca [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Berkas ini menyediakan
`git_clone_repo` dan `open_in_vscode`; alat cuaca yang disalin telah dihapus.
Alat-alat ini mengembalikan model Pydantic agar klien menerima keluaran yang dapat dibaca mesin.

Operator (orang yang menjalankan server) menyiapkan ruang kerja khusus yang sudah ada
`MCP_WORKSPACE`. Daftar izin adalah kumpulan nilai yang diizinkan secara eksplisit.
Setiap folder yang diminta harus dipastikan berada di dalamnya. Selain itu, proses kloning
mensyaratkan URL HTTPS GitHub yang persis sama di `MCP_ALLOWED_REPOSITORIES`.
Target yang sudah ada akan ditolak. Proses Git tidak menelusuri submodul secara rekursif
dan memiliki batas waktu. Shell tidak digunakan.

Membuka proyek merupakan efek samping yang terpisah. Wajibkan `MCP_ALLOW_EDITOR=1`
dan executable native tepercaya di `MCP_VSCODE_EXE` atau
`MCP_VSCODE_INSIDERS_EXE`. Alat-alat ini tidak mengubah jalur yang diberikan model menjadi
perintah shell atau mengandalkan asosiasi berkas Windows.

Anotasi seperti `destructiveHint: false` hanya merupakan metadata deskriptif, bukan
pemberian otorisasi. Penerapan yang terautentikasi tetap memerlukan izin khusus per pengguna
dan alur konfirmasi sebelum mengkloning atau meluncurkan editor.

## Jalankan contoh

Ikuti [penyiapan dan perintah persis seperti dalam contoh](code/github_mcp_server/README.md).
Secara default, penemuan alat berfungsi, tetapi kedua alat menolak efek samping. Pertahankan
pengaturan default ini saat menjelajahi skema dan hasil kesalahan di Inspector.
Coba `git_clone_repo` dengan URL HTTPS GitHub dan folder relatif baru
tanpa mengonfigurasi daftar izin. Harapkan pesan kesalahan yang menyatakan bahwa repositori tidak
tercantum dalam `MCP_ALLOWED_REPOSITORIES`; proses kloning seharusnya tidak dimulai.

Untuk Agent Builder desktop atau mode agen Copilot, tambahkan endpoint Streamable HTTP lokal
secara manual, atau konfigurasi proses stdio. Gunakan hanya versi host
yang mendukung protokol sasaran dan setujui hanya alat yang dimaksud.
Pilih model yang tersedia di akun Anda; jangan bergantung pada nama model dari
lokakarya lama.

Setelah operator mengonfigurasi ruang kerja, daftar izin repositori, dan editor,
contoh prompt-nya adalah:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Prompt alat tidak menggantikan konfirmasi yang diberlakukan oleh host. Jangan berikan
kredensial atau jalankan prompt ini pada repositori sungguhan selama validasi
otomatis.

## Uji tanpa perubahan eksternal

Dari [lingkungan validasi akar modul](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Pengujian Git membuat dan mengkloning repositori lokal sementara. Pengujian ini hanya mengganti
sumber GitHub jarak jauh, sehingga perilaku Git dan sistem berkas yang sesungguhnya berjalan di dalam
fixture. Pengujian editor menangkap pemanggilan proses native yang persis
tanpa membuka aplikasi. Kasus target berulang, URL tidak valid, jalur keluar dari batas,
izin, dan batas waktu mengembalikan kesalahan eksplisit melalui MCP.

Pengujian ini bukan bukti kloning GitHub sungguhan atau GUI desktop. Jalankan
pemeriksaan semacam itu hanya dengan izin terpisah di direktori khusus. Lihat
[batasan produksi](../README.md#connect-and-deploy-safely) sebelum menerapkan
layanan apa pun yang meluncurkan proses.

## Periksa dan atasi masalah

Mengapa prompt contoh bukan otorisasi yang memadai? Model dapat meminta
alat, tetapi server memberlakukan batasan ruang kerja, daftar izin URL, dan pemilihan
editor; host produksi juga memerlukan konfirmasi khusus pengguna. Jika panggilan
ditolak setelah persetujuan, periksa URL persis, ruang kerja yang sudah ada, dan
folder relatif menggunakan [petunjuk dalam contoh](code/github_mcp_server/README.md#troubleshooting).

## Hasil lokakarya

Anda telah berlatih memilih model, menemukan alat modern, mengotomatiskan browser,
menggunakan kapabilitas cuaca bertipe, dan memakai alat alur kerja yang mempertimbangkan otorisasi.
Sebelumnya: [Lab 3: Bangun dan debug server cuaca](../lab3/README.md).
Lanjutkan ke
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), atau lihat kembali
[ikhtisar Modul 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->