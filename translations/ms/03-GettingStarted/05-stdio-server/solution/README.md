# Penyelesaian pelayan stdio MCP

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Selepas [pelajaran stdio](../README.md), pilih satu penyelesaian. Setiap panduan menerangkan
prasyarat masa jalannya dan cara menjalankannya. Stdio (input dan output standard)
menghubungkan klien kepada proses setempat. Gunakan Streamable HTTP untuk pelayan yang dihoskan secara berasingan;
HTTP+SSE legasi tidak lagi disokong.

Pilih persekitaran masa jalan:

- [TypeScript](./typescript/README.md)
- [Python](./python/README.md)
- [.NET](./dotnet/README.md)

Penyelesaian ini menunjukkan penggunaan alat melalui stdio. Stdio mengelakkan pendengar HTTP setempat
tetapi tidak menggantikan pelaksanaan alat yang selamat atau pemberian kebenaran. Ikuti setiap
arahan panduan untuk klien yang menyokong protokol sasaran.

## Langkah seterusnya

Teruskan dengan [Streamable HTTP](../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->