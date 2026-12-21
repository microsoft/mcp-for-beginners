# Tempat pelajaran 3.14 dipindahkan: tanya pengguna atau model

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh berasingan untuk abstrak blog dan penerangan produk telah
dialih keluar. Persampelan telah ditamatkan di bawah SEP-2577, walaupun muatannya dihantar
melalui permintaan berbilang perjalanan ulang-alik (MRTR). Pelaksanaan baharu patut menggunakan
API penyedia model secara langsung. Lihat [daftar ciri yang ditamatkan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
dan [log semakan](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

## Apakah penggantinya

Pilih baris yang sepadan dengan tujuan anda:

| Anda mahu… | Pergi ke | Sebab |
| --- | --- | --- |
| **Tanya pengguna** untuk mendapatkan nilai yang tiada dan tidak sensitif | [3.18 permintaan berbilang perjalanan ulang-alik](../18-multi-round-trip/README.md) | Pelayan memulangkan satu `input_required` hasil dengan permintaan elisitasi, dan klien mencuba semula dengan jawapan pengguna. Contoh Python, TypeScript dan C# boleh dijalankan. |
| **Minta model** menjana teks daripada pelayan anda | [5.6 Memanggil model secara langsung](../../05-AdvancedTopics/mcp-sampling/README.md) | Pelayan mengurus konfigurasi penyedia, had kos dan kelayakan. Ini juga menggantikan perbandingan LLM langsung yang telah dipadamkan. |
| **Minta model** daripada klien atau hos anda | [3.3 Klien LLM](../03-llm-client/README.md) | Klien mengurus kelayakan penyedia, pemilihan model dan kelulusan alat. Contoh meliputi Python, TypeScript, C#, Java dan Rust. |
| **Berikan konteks kepada pelayan**, seperti dokumen yang perlu digunakan | [3.17 teras tanpa keadaan](../17-stateless-core/README.md) dan [5.4 konteks eksplisit](../../05-AdvancedTopics/mcp-root-contexts/README.md) | Gunakan argumen yang dibenarkan, URI sumber dan pemegang yang terikat pada pemanggil, bukannya keupayaan Roots. |

Kekalkan keadaan sambungan secara legap dan pantulkan semula tanpa perubahan. Integriti keadaan dan
tempoh luput tidak menggantikan kebenaran pemanggil atau menghalang penulisan pendua:
beri kebenaran pada setiap percubaan semula dan gunakan idempotensi tahan lama yang terikat pada pemanggil untuk mutasi.
Semakan Python [bersama](../tests/python/README.md#protocol-and-security-checks)
mengekalkan liputan ujian bagi pengusikan, luput tempoh dan pengikatan pemanggil permintaan/serta main semula dengan lekapan ujian yang
khusus untuk elisitasi.

Laluan ini kekal sebagai nota pengganti untuk penanda halaman sedia ada. Tiada tugasan
Sampling atau contoh Sampling yang boleh dijalankan kekal di sini.

## Langkah seterusnya

Teruskan dengan [MCP Apps](../15-mcp-apps/README.md) atau kembali ke
[laluan pembelajaran](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->