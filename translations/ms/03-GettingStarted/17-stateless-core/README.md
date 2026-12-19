# Permintaan tanpa keadaan dan handle yang jelas

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Cipta bakul pada pelayan A, kemudian tambah dokumen pada pelayan B. Gerbang
round-robin biasa menyelang-selikan permintaan tanpa penghalaan melekit. Bakul itu ialah
data aplikasi, bukan sesi protokol.

## Objektif pembelajaran

- Temui pelayan melalui STDIO dan pilih semakan protokol yang disokong.
- Hantar metadata permintaan bebas dan pengepala penghalaan HTTP yang sepadan.
- Hantar handle yang dikeluarkan oleh pelayan antara panggilan dan beri kebenaran bagi setiap penggunaan.
- Gantikan Roots dengan argumen dokumen yang dibenarkan.
- Perhatikan `resultType`, petunjuk cache peribadi dan ralat versi pada wayar.

## Prasyarat

Lengkapkan [pelayan pertama anda](../01-first-server/README.md) dan
[klien pertama anda](../02-client/README.md). Pilih satu pelaksanaan setempat:

| Bahasa | Persekitaran masa jalan | SDK yang dipinkan | Arahan |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Penyelesaian Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Pakej modular 2.4.0; penyesuai Node 2.1.2 | [Penyelesaian TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` dan integrasi ASP.NET Core 2.4.1 | [Penyelesaian# C](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API moden) | [Penyelesaian Java](solution/java/README.md) |
| Rust | Rust 1.100.1, edisi 2024 | `rmcp` 3.12.1 | [Penyelesaian Rust](solution/rust/README.md) |

Sumber awan, API model atau kelayakan peribadi tidak diperlukan. Keluaran SDK stabil pertama yang menyokong didokumenkan dalam
jadual tahap sokongan
[.](../../working/mcp-2026-07-28-migration.md#sdk-support).
Sampel ini meminkan sasaran repositori yang lebih baharu dan bukannya menurunkan taraf kepada tahap tersebut. Kelima-lima pelayan lulus pemeriksaan wayar yang sama.
dan `test_protocol.py` juga
`test_transcript.py` Port Java dan Rust merangkumi pertukaran teras
sahaja: penemuan, setiap permintaan `_meta`, `-32022`, susunan `tools/list`,
dan handle bakul. README mereka menyenaraikan perkara yang tidak diliputi.

## Jalankan latihan

Dalam folder penyelesaian pilihan anda, ikuti arahan persediaannya. Jalankan klien dahulu:
klien itu memulakan pelayan STDIO sebenar dan menyelidik penemuan, bukannya menganggap pin pakej membuktikan keserasian. Dalam mod HTTP, mulakan pelayan dalam satu terminal
dan jalankan klien dengan
dalam terminal yang lain. `--url http://127.0.0.1:8017/mcp` di terminal yang lain.

Program HTTP memulakan dua pendengar MCP yang bebas dan sebuah gerbang dalam satu proses. Kedua-dua pendengar berkongsi stor aplikasi yang terhad. Program ini memaparkan:
Output berikut:

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Klien mencipta bakul dan menghantar `basket_id` yang tidak dapat diramal itu
`add_document` kepada `document: "guide"`dengan `guide`. Output merangkumi
; Python juga `Created on A; continued on B` (memaparkan).
urutan boleh diterbalikkan
Ujian protokol mengesahkan bahawa penciptaan dan penerusan sampai ke replika yang berlainan dalam setiap bahasa.

Setiap permintaan HTTP membawa `Mcp-Method`, `MCP-Protocol-Version`, dan, untuk
`tools/call`, `Mcp-Name`. Gerbang mengekalkan pengepala ini; SDK menyemaknya
berbanding sampul JSON-RPC. Metadata mengandungi versi protokol, keupayaan klien dan maklumat klien pada
setiap **panggilan.** panggilan.

## Sempadan yang penting

> [!WARNING]
> Rentetan awam `Bearer local-alice` dan `Bearer local-bob` ialah identiti untuk tujuan pengajaran,
> bukan pengesahan untuk kegunaan produksi. Mana-mana pengguna setempat yang mengetahuinya boleh menyamar sebagai salah satu identiti. Semua pendengar terikat pada gelung balik, mengehadkan Host,
> dan hanya menerima pengepala
> Origin untuk `http` atau `localhost` . Origin yang kosong, cacat dan selainnya ditolak. Jangan dedahkan atau terowongkan `127.0.0.1`.
> titik akhir ini.
> titik akhir ini.

Sempadan proses STDIO menyediakan identiti tetap `local-process`.
Tiada `clientInfo` mahupun argumen alat yang menetapkan identiti. Bukti kelayakan pengajaran HTTP yang tidak diketahui
ditolak sebelum pengendali SDK.

Bakul dimiliki oleh penciptanya, luput selepas lima minit dan hanya mengandungi kunci dokumen yang dibenarkan. Identiti lain tidak boleh menggunakannya. Anggap
sebagai tiket tuntutan, bukan kunci kepada bakul orang lain: ia memberitahu
`basket_id` pelayan bakul yang anda maksudkan, tetapi bukan bukti bahawa anda dibenarkan menggunakannya. Pelayan menyemak identiti pemanggil terhadap pemilik bakul pada setiap panggilan.
Bukan laluan untuk dibuka: ia ialah kunci yang tidak diketahui. Mengulangi penambahan tidak menghasilkan pendua.
Stor menampung paling banyak 100 bakul aktif dan lenyap apabila dimulakan semula.
`../private.txt`
Ini
bukan

contoh ketekalan teragih: proses berasingan memerlukan pangkalan data kongsi dengan kebenaran dan kemas kini atomik. Penciptaan handle **tidak** bersifat idempoten; jangan ulang percubaan secara membuta tuli selepas respons yang tidak pasti.
Penciptaan handle
tidak bersifat idempoten; jangan ulang percubaan secara membuta tuli selepas respons yang tidak pasti.

## Perhatikan keserasian, caching dan kegagalan

Hasil biasa membawa `resultType: "complete"`. Penemuan/hasil senarai mendedahkan
petunjuk cache SDK; latihan ini menetapkan senarai alat kepada `ttlMs: 0`,
`cacheScope: "private"`. Latihan ini tidak melaksanakan cache atau mendakwa pengasingan
cache hit. Jangan sekali-kali berkongsi data cache khusus pemanggil hanya kerana nama kaedah
sepadan.

Ujian menghantar semakan yang tidak disokong dalam proses STDIO baharu dan menjangkakan
`-32022`, kemudian menunjukkan permintaan HTTP yang sah selepas penolakan versi.
Klien Python juga menunjukkan pemulihan baca sahaja ini secara langsung.
Autoperundingan TypeScript hanya membenarkan `2026-07-28`; C# meminkan semakan itu.
Tiada satu pun yang kembali secara senyap kepada jabat tangan legasi.

Ujian yang sama menyemak susunan alat yang stabil, metadata yang hilang (`-32602`),
pengepala bernama yang tidak sepadan (`-32020`), pemilikan peribadi, kunci dokumen yang tidak dibenarkan
dan penambahan berulang, serta metadata HTTP daripada klien SDK sebenar. Perakam ujian yang telus memajukan permintaan kepada pelayan SDK sebenar; ia tidak
menggantikan pelayan MCP olok-olok. Permintaan berketul yang berasingan dihantar terus melalui
gerbang tanpa perakam. Semasa menimbal permintaan, gerbang TypeScript
membuang pengepala pembingkaian masuknya supaya
membingkaikan hop seterusnya. `fetch` membingkaikan hop seterusnya.

## Inspector dan sumber asal kod

Gunakan arahan Inspector 2.18.0 dalam README bahasa berkenaan. Pilih mod moden
secara jelas: lalai Inspector ialah legasi. `tools/list` sepatutnya menunjukkan
`create_basket` dan `add_document`; `tools/call create_basket` mengembalikan handle.
Arahan Inspector memulakan proses STDIO baharu, jadi handle tidak kekal antara penggunaan CLI yang berasingan. Gunakan klien SDK atau ujian untuk aliran itu.
Gunakan klien SDK atau ujian untuk aliran itu.

Sumber API yang dirujuk:

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` dan
  `src/mcp/server/mcpserver/server.py`
  ([keluaran](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([sumber](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([sumber](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Lihat [peraturan pemversian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
dan [daftar ciri yang ditamatkan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Rakaman larian dan batasannya terdapat dalam [laporan migrasi](../../working/mcp-2026-07-28-migration.md).

## Langkah seterusnya

Teruskan dengan [input pengguna berbilang pusingan](../18-multi-round-trip/README.md),
kembali ke [laluan pembelajaran modul](../README.md#your-learning-path), atau kaji
[klien penyedia langsung](../03-llm-client/README.md) untuk integrasi model.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->