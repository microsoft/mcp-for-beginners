# Keselamatan MCP Lanjutan dengan Azure Content Safety

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28][mcp-spec].
Patuhi keperluan [keizinan semasa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
serta [amalan terbaik keselamatan](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
sebelum menambahkan pemeriksaan kandungan. Penapisan kandungan ialah satu lapisan pertahanan,
bukan bukti bahawa sesuatu operasi dibenarkan atau bahawa output alat selamat.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Tahap:** Konsep daripada peringkat pemula hingga pertengahan. **Anggaran masa:** 20 minit,
tidak termasuk persediaan.

**Prasyarat:** Selesaikan [pelajaran keselamatan](./README.md) terlebih dahulu. Satu
**percubaan jailbreak** cuba menyebabkan sistem AI mengabaikan perlindungan keselamatannya.
Pemeriksaan kandungan menyemak teks untuk mengesan risiko; ia tidak menentukan sama ada pemanggil
mempunyai kebenaran. Konsep ini tidak memerlukan akaun Azure atau pelaksanaan.

## Objektif pembelajaran

Selepas membaca konsep ini, anda akan dapat:

- Huraikan cara pemeriksaan kandungan dapat membantu mengenal pasti teks berisiko.
- Jelaskan sebab keputusan pemeriksaan yang lulus tidak menggantikan kebenaran.

Untuk JWT dan MRTR, lihat [istilah lanjutan](./README.md#terms-for-the-advanced-references).

> **Risiko OWASP MCP Ditangani**: [MCP06 - Intent Flow Subversion](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Azure Content Safety menyediakan beberapa alat berkuasa yang dapat meningkatkan keselamatan pelaksanaan MCP anda. Untuk pengalaman pelaksanaan secara langsung, lihat [MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/) Kem 3: Keselamatan I/O.

## Pelindung Prompt

Perisai Gesaan AI Microsoft membantu mengesan suntikan gesaan secara langsung dan tidak langsung
percubaan melalui:

1. **Pengesanan Lanjutan**: Menggunakan pembelajaran mesin untuk mengenal pasti arahan berniat jahat yang tertanam dalam kandungan.
2. **Penyinaran**: Mengubah teks input untuk membantu sistem AI membezakan antara arahan yang sah dan input luaran.
3. **Penanda Sempadan dan Penandaan Data**: Menanda sempadan antara data yang dipercayai dan tidak dipercayai.
4. **Integrasi Content Safety**: Bekerjasama dengan Azure AI Content Safety untuk mengesan cubaan jailbreak dan kandungan berbahaya.
5. **Kemas Kini Berterusan**: Microsoft secara berkala mengemas kini mekanisme perlindungan terhadap ancaman yang muncul.

## Melaksanakan Azure Content Safety dengan MCP

Aplikasi boleh menggabungkan berbilang kawalan:
- Mengimbas input sebelum diproses
- Mengesahkan output sebelum dipulangkan
- Menggunakan senarai blok untuk corak yang diketahui berbahaya
- Memanfaatkan model keselamatan kandungan Azure yang dikemas kini secara berterusan

## Kekalkan sempadan permintaan dan kepercayaan

Benarkan setiap permintaan secara berasingan. Sahkan yang diperlukan bagi `_meta` medan
dan HTTP `MCP-Protocol-Version`, `Mcp-Method`, serta yang berkenaan `Mcp-Name`
pengepala sebelum penghantaran. Tiada jabat tangan MCP atau sesi protokol.
Gunakan `server/discover`, argumen alat yang dinyatakan secara eksplisit dan keadaan yang terikat pada prinsipal
pemegang seperti yang diterangkan dalam senarai semak [modul](./README.md#secure-the-current-request-model).

Anggap dokumen yang diperoleh dan output alat sebagai data yang tidak dipercayai walaupun selepas
pengelas menerimanya. Hadkan kebenaran alat, kurung akses sistem fail,
dan wajibkan kelulusan untuk tindakan sensitif. Pengesan mungkin terlepas suntikan;
ia tidak boleh sekali-kali memberikan kebenaran baharu atau menggantikan pengesahan JWT bagi/skop.
Percubaan semula MRTR memerlukan kebenaran yang diperbaharui dan pemeriksaan kandungan.

## Semak pemahaman anda

Pemanggil yang diberi kuasa meminta ringkasan dokumen yang diperoleh. Kandungan
perkhidmatan pemeriksaan tidak menandakan dokumen itu, tetapi dokumen tersebut mengandungi arahan
untuk menghantar fail lain ke tempat lain. Patutkah pembantu menghantarnya?

**Jawapan:** Tidak. Pengesan boleh terlepas serangan, dan keputusan lulus tidak
memberikan kebenaran untuk menghantar fail. Anggap dokumen itu tidak dipercayai dan secara berasingan
benarkan tindakan yang dicadangkan dan, jika sesuai, minta kelulusan untuk tindakan tersebut.

## Sumber Azure Content Safety

Untuk mengetahui lebih lanjut tentang pelaksanaan Azure Content Safety dengan pelayan MCP anda, rujuk sumber rasmi berikut:

1. [Dokumentasi Azure AI Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Dokumentasi rasmi untuk Azure Content Safety.
2. [Dokumentasi Prompt Shield](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Ketahui cara mencegah serangan suntikan prompt.
3. [Rujukan API Content Safety](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) - Rujukan API terperinci untuk melaksanakan Content Safety.
4. [Panduan mula pantas: Azure Content Safety dengan C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) - Panduan pelaksanaan pantas menggunakan C#.
5. [Pustaka Klien Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) - Pustaka klien untuk pelbagai bahasa pengaturcaraan.
6. [Mengesan Percubaan Jailbreak](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Panduan khusus tentang pengesanan dan pencegahan percubaan jailbreak.
7. [Amalan terbaik keselamatan Azure AI](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) - Panduan pertahanan berlapis, termasuk penapisan kandungan dan Prompt Shields.

Untuk pelaksanaan yang lebih mendalam, lihat [panduan Pelaksanaan Azure Content Safety](./azure-content-safety-implementation.md).

## Inti pati

Pemeriksaan kandungan membantu mengenal pasti teks berisiko tetapi tidak menjadikan kandungan yang tidak dipercayai
sebagai arahan yang dibenarkan.

## Apa Seterusnya

- Sebelumnya: [Pelajaran keselamatan](./README.md)
- Seterusnya pilihan: [Corak pelaksanaan Azure Content Safety](./azure-content-safety-implementation.md)
- Kembali ke: [Gambaran Keseluruhan Modul Keselamatan](./README.md)
- Teruskan perjalanan teras: [Pengesahan ringkas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->