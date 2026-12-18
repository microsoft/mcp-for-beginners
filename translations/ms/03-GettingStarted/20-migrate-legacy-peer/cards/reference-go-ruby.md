# Nota rujukan Go dan Ruby

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini nota rujukan, bukannya satu laluan pembelajaran. Kursus ini tidak mempunyai
penyelesaian Go atau Ruby, jadi tiada apa-apa di sini untuk dijalankan terhadap transkrip kongsi. Setiap
nota menjawab satu soalan yang lazim ditanya oleh pasukan migrasi, dengan pautan kepada
keluaran yang menjawabnya.

> [!NOTE]
> **TIDAK DISAHKAN:** Go mahupun Ruby tidak dipasang atau dijalankan untuk makmal ini. Setiap
> kenyataan di bawah dipetik atau diparafrasa daripada kod sumber bertag dan nota keluaran
> yang dipautkannya.

## Go 1.9.0: HTTP stateful merundingkan versi lebih rendah secara senyap

SDK Go 1.9.0 ialah keluaran yang mengandungi pembaikan dan pengukuhan. Nota
[keluarannya](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
menyatakan bahawa ia “tidak menambah semakan protokol baharu: `2026-07-28` kekal sebagai versi terkini
yang dirundingkan oleh SDK”. Sokongan untuk 2026-07-28 tiba dalam
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
dan keluaran itu menamakan tetapan yang perlu diperiksa:

> Pengangkutan HTTP boleh strim menerima permintaan pada versi protokol
> `2026-07-28` hanya apabila `StreamableHTTPOptions.Stateless = true`. Jika anda mahu
> mendedahkan protokol baharu melalui HTTP, tetapkan `Stateless = true`; jika anda mahu
> mengekalkan sesi stateful, klien anda akan merundingkan versi lebih rendah kepada `2025-11-25`.

Medan itu ialah `Stateless bool` pada `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 pada v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Ulasannya mengaitkannya dengan MCP tanpa sesi
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Dalam
mod stateless, pengendali hanya menerima `POST`, dan `GET` serta `DELETE` mendapat
`405 Method Not Allowed` (L157, L414-423).

**Mengapa perkara ini penting untuk makmal ini.** Pelayan Go stateful tidak menyebabkan klien moden gagal.
Ia memberikan respons, dan klien menggunakan 2025-11-25. Python SDK 2.3.0 malah
mempunyai ulasan untuk kes ini: pelayan yang memberikan respons `server/discover` tetapi
tidak mengiklankan versi moden (“lalai go-sdk yang boleh distrim secara stateful melakukan
perkara ini”) mendapat `initialize` versi sandaran (`mcp/client/_probe.py` L104-111). Itulah
penurunan versi senyap yang `require_modern()` dikesan oleh pengawal makmal ini. Jika anda
memigrasikan pelayan HTTP Go, tetapkan `Stateless = true` dan periksa jejak, bukan sekadar
binaan.

## Ruby 1.13.0: bas langganan untuk lebih daripada satu proses

SDK Ruby
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
menambahkan bas langganan yang boleh dipasang
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Masalah
yang diselesaikannya berkaitan penskalaan: satu `subscriptions/listen` strim berada dalam
proses yang menerimanya, jadi perubahan yang diterbitkan oleh pekerja atau replika lain
tidak pernah sampai kepadanya. PR itu menyebutnya sebagai “satu-satunya bahagian yang masih tinggal bagi keadaan
merentas proses dalam kitar hayat moden”.

- Hantar bas kepada pengangkutan HTTP boleh strim dengan `subscription_bus:`
  kata kunci
  ([`streamable_http_transport.rb` L262 pada v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Ia mesti menyokong `publish` dan `subscribe`, atau pengangkutan akan mencetuskan
  `ArgumentError` (L380-382).
- Lalai `MCP::Server::SubscriptionBus` adalah dalam proses
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Panduan [langganan](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  menerangkan secara ringkas bas berasaskan Redis. SDK tidak menyertakan penyesuai broker.

**Bandingkannya dengan Python.** Pelajaran
[langganan](../../19-subscriptions/README.md) menggunakan
`InMemorySubscriptionBus` dan menyatakan bahawa replika di belakang pengimbang beban memerlukan
satu `SubscriptionBus` yang disokong oleh perkhidmatan terbit-langgan kongsi. PR Ruby
menyatakan bahawa ia memindahkan titik sambungan yang sama seperti milik Python `SubscriptionBus` dan milik TypeScript
`ServerEventBus`. Soalan reka bentuknya sama bagi ketiga-tiganya: proses yang mana
mengekalkan strim, dan bagaimana perubahan yang dibuat di tempat lain sampai kepadanya?

## Tahap bukan janji ciri

Dalam [senarai SDK](https://modelcontextprotocol.io/docs/sdk), Go dan Ruby ialah
kedua-duanya Tier 1. Halaman [tahap SDK](https://modelcontextprotocol.io/community/sdk-tiers)
menyatakan bahawa sambungan protokol seperti Tasks “tidak diwajibkan untuk mana-mana tahap”. Semak
nota setiap keluaran untuk ciri yang anda perlukan.

Kembali ke [gambaran keseluruhan pelajaran](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->