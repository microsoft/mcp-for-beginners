# Ke mana pelajaran 3.14 berpindah: tanyakan kepada pengguna atau model

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh abstrak blog dan deskripsi produk yang berdiri sendiri telah
dihapus. Sampling tidak digunakan lagi berdasarkan SEP-2577, bahkan ketika payload-nya dikirim
melalui permintaan dengan beberapa perjalanan pulang-pergi (MRTR). Implementasi baru sebaiknya menggunakan
API penyedia model secara langsung. Lihat [registri fitur yang tidak digunakan lagi](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
dan [catatan revisi](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Apa penggantinya

Pilih baris yang sesuai dengan hal yang ingin Anda lakukan:

| Anda ingin… | Buka | Alasan |
| --- | --- | --- |
| **Bertanya kepada pengguna** untuk nilai yang hilang dan tidak sensitif | [3.18 permintaan dengan beberapa perjalanan pulang-pergi](../18-multi-round-trip/README.md) | Server mengembalikan `input_required` hasil dengan permintaan elicitation, lalu klien mencoba lagi dengan jawaban pengguna. Contoh Python, TypeScript, dan C# dapat dijalankan. |
| **Meminta model** menghasilkan teks dari server Anda | [5.6 Memanggil model secara langsung](../../05-AdvancedTopics/mcp-sampling/README.md) | Server mengelola konfigurasi penyedia, batas biaya, dan kredensial. Ini juga menggantikan perbandingan LLM langsung yang telah dihapus. |
| **Meminta model** dari klien atau host Anda | [3.3 Klien LLM](../03-llm-client/README.md) | Klien menyimpan kredensial penyedia, pemilihan model, dan persetujuan alat. Contoh mencakup Python, TypeScript, C#, Java, dan Rust. |
| **Berikan konteks kepada server**, seperti dokumen yang akan digunakan | [3.17 inti tanpa status](../17-stateless-core/README.md) dan [5.4 konteks eksplisit](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Gunakan argumen yang masuk daftar izin, URI resource, dan handle yang terikat pada pemanggil, bukan kapabilitas Roots. |

Pertahankan status kelanjutan tetap opak dan pantulkan kembali tanpa perubahan. Integritas status dan
kedaluwarsa tidak menggantikan otorisasi pemanggil atau mencegah penulisan duplikat:
otorisasi setiap percobaan ulang dan gunakan idempotensi persisten yang terikat pada pemanggil untuk mutasi.
Pemeriksaan [Python bersama](../tests/python/README.md#protocol-and-security-checks)
mencakup pengujian manipulasi, kedaluwarsa, pengikatan peminta/pemanggil, dan pemutaran ulang dengan
fixture pengujian khusus elicitation.

Rute ini tetap ada sebagai catatan pengganti untuk bookmark yang sudah ada. Tidak ada penugasan Sampling
atau contoh Sampling yang dapat dijalankan yang tersisa di sini.

## Selanjutnya

Lanjutkan ke [MCP Apps](../15-mcp-apps/README.md) atau kembali ke
[jalur pembelajaran](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->