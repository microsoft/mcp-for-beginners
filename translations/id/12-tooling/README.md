# Perangkat MCP

Pelajaran ini ditujukan untuk [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Tahap akhir Anda: Melangkah lebih jauh

**Sebelumnya:** [Lab database MCP dan RAG](../11-MCPServerHandsOnLabs/README.md)

**Tingkat:** Menengah. **Waktu:** 20–40 menit untuk menjelajahi ikhtisar ini dan
sumber dayanya, tidak termasuk instalasi, unduhan, dan penyediaan cloud.

Gunakan tahap akhir opsional ini setelah lab database dan RAG untuk menghubungkan MCP
server ke aplikasi host: program
yang membuat alat server tersedia bagi agen AI. Anda tidak memerlukan
deployment Azure atau database yang sedang berjalan untuk latihan di sini.

Anda seharusnya sudah memahami klien, server, alat, dan penggunaan alat secara aman dari
[konsep inti](../01-CoreConcepts/README.md) dan
[keamanan](../02-Security/README.md). Jika istilah-istilah tersebut tidak familier bagi Anda,
tinjau modul-modul tersebut terlebih dahulu.

## Pilih langkah Anda berikutnya

1. Ikuti [Menggunakan server MCP di aplikasi GitHub Copilot](./01-copilot-app/README.md)
   untuk menghubungkan server dokumentasi publik dan kalkulator lokal, lalu memeriksa
   hasil alat yang sebenarnya. Panduan ini memerlukan waktu 45–90 menit, tidak termasuk penyiapan.
2. Bandingkan perilaku host dan server dengan spesifikasi saat ini. Sebuah
   pemanggilan alat yang berhasil saja tidak membuktikan revisi protokol mana yang digunakan.
3. Gunakan sumber daya di bawah ini untuk menjelajahi server yang relevan dengan pekerjaan Anda. Tinjau
   penerbit, izin, dan panduan keamanannya sebelum menghubungkannya.

## Periksa pemahaman Anda

Sebelum melanjutkan, jelaskan perbedaan antara jawaban AI dan alat
hasil. Sebuah jawaban mungkin dihasilkan tanpa memanggil server; hasil alat
menunjukkan pemanggilan server dan data yang dikembalikannya.

## Sumber daya MCP resmi

- 📘 [Dokumentasi MCP](https://modelcontextprotocol.io/) –
  Tutorial terperinci dan panduan pengguna
- 📜 [Spesifikasi MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
  Arsitektur protokol dan referensi teknis
- 🧑‍💻 [Organisasi GitHub MCP](https://github.com/modelcontextprotocol) –
  SDK sumber terbuka, alat, dan contoh kode
- 🌐 [Komunitas MCP](https://modelcontextprotocol.io/community/communication) –
  Bergabung dalam diskusi dan berkontribusi kepada komunitas
- 🔒 [Panduan keamanan MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/mcp/)
  Praktik terbaik keamanan dan mitigasi risiko

## Komunitas dan dukungan

### Dapatkan bantuan

- **Azure AI Discord**: [Bergabung untuk mendapatkan dukungan ahli](https://discord.com/invite/ByRwuEEgH4)
- **Komunitas MCP**: [Bergabung dalam diskusi MCP yang lebih luas](https://modelcontextprotocol.io/community/communication)

## Selesaikan perjalanan

Setelah mengikuti panduan, pilih tugas yang ingin Anda tingkatkan dengan MCP, lalu identifikasi
alat dan data minimum yang dibutuhkannya, serta tinjau izinnya sebelum menghubungkan
server. Kembali ke [beranda kurikulum](../README.md) untuk meninjau kembali topik atau
membagikan hal yang Anda pelajari dengan komunitas di atas.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->