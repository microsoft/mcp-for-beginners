# Solusi server stdio MCP

Pelajaran ini ditujukan untuk [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Setelah [pelajaran stdio](../README.md), pilih solusi. Setiap panduan menjelaskan
prasyarat runtime-nya dan cara menjalankannya. Stdio (input dan output standar)
menghubungkan klien ke proses lokal. Gunakan Streamable HTTP untuk server yang di-host secara terpisah;
HTTP+SSE lama sudah tidak digunakan lagi.

Pilih runtime:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Solusi ini menunjukkan penggunaan tools melalui stdio. Stdio menghindari listener HTTP lokal
tetapi tidak menggantikan penerapan tool yang aman atau otorisasi. Ikuti petunjuk
dalam panduan masing-masing untuk klien yang mendukung protokol terkait.

## Apa selanjutnya

Lanjutkan dengan [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->