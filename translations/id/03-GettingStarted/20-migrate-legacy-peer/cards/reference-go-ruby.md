# Catatan referensi Go dan Ruby

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini adalah catatan referensi, bukan bagian dari jalur pembelajaran. Kursus ini tidak memiliki
solusi Go atau Ruby, jadi tidak ada yang bisa dijalankan terhadap transkrip bersama. Setiap
catatan menjawab satu pertanyaan yang cenderung diajukan tim migrasi, dengan tautan ke
rilis yang menjawabnya.

> [!NOTE]
> **BELUM TERVERIFIKASI:** Go maupun Ruby tidak diinstal atau dijalankan untuk lab ini. Setiap
> pernyataan di bawah dikutip atau diparafrasekan dari sumber bertag dan catatan rilis
> yang ditautkannya.

## Go 1.9.0: HTTP stateful diam-diam bernegosiasi ke versi lebih rendah

Go SDK 1.9.0 adalah rilis perbaikan dan penguatan. Catatan
[rilis](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
mengatakan, "tidak menambahkan revisi protokol baru: `2026-07-28` tetap menjadi versi terbaru
SDK mulai mendukung 2026-07-28 pada
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
dan rilis itu menyebutkan pengaturan yang perlu diperiksa:

> Transport HTTP streamable menerima permintaan pada versi protokol
> `2026-07-28` hanya jika `StreamableHTTPOptions.Stateless = true`. Jika Anda ingin
> mengekspos protokol baru melalui HTTP, atur `Stateless = true`; jika Anda ingin
> mempertahankan sesi stateful, klien Anda akan bernegosiasi turun ke `2025-11-25`.

Field tersebut adalah `Stateless bool` pada `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 pada v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Komentarnya mengaitkan hal itu dengan MCP tanpa sesi
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). Dalam
mode stateless, handler hanya menerima `POST`, dan `GET` serta `DELETE` mendapatkan
`405 Method Not Allowed` (L157, L414-423).

**Mengapa hal ini penting untuk lab ini.** Server Go stateful tidak gagal menangani klien
modern. Server itu menjawab, dan klien menggunakan 2025-11-25. Python SDK 2.3.0 bahkan
memiliki komentar untuk kasus ini: server yang menjawab `server/discover` tetapi
tidak mengiklankan versi modern ("perilaku ini terjadi pada default streamable stateful go-sdk"
"") mendapatkan `initialize` fallback (`mcp/client/_probe.py` L104-111). Itulah
penurunan versi diam-diam yang `require_modern()` dicegah oleh guard lab ini. Jika Anda
memigrasikan server HTTP Go, atur `Stateless = true` dan periksa trace, bukan hanya
build-nya.

## Ruby 1.13.0: bus langganan untuk lebih dari satu proses

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
menambahkan bus langganan yang dapat dipasang
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Masalah
yang diatasinya berkaitan dengan penskalaan: sebuah `subscriptions/listen` aliran berada di
proses yang menerimanya, sehingga perubahan yang diterbitkan oleh worker atau replika lain
tidak pernah sampai kepadanya. PR tersebut menyebutnya "satu-satunya bagian state lintas proses yang tersisa
dalam siklus hidup modern".

- Berikan bus ke transport HTTP Streamable dengan `subscription_bus:`
  kata kunci
  ([`streamable_http_transport.rb` L262 pada v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Bus tersebut harus merespons `publish` dan `subscribe`, atau transport akan memunculkan
  `ArgumentError` (L380-382).
- Default-nya `MCP::Server::SubscriptionBus` berada dalam proses
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Panduan [langganan](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  menjelaskan bus yang didukung Redis. SDK ini tidak menyertakan adaptor broker.

**Bandingkan dengan Python.** Pelajaran
[langganan](../../19-subscriptions/README.md) menggunakan
`InMemorySubscriptionBus` Python dan mencatat bahwa replika di balik load balancer memerlukan
sebuah `SubscriptionBus` yang didukung oleh layanan publish-subscribe bersama. PR Ruby
menyatakan bahwa PR tersebut mengadaptasi titik ekstensi yang sama seperti milik Python `SubscriptionBus` dan TypeScript
`ServerEventBus`. Pertanyaan desainnya sama di ketiganya:
proses mana yang menampung aliran, dan bagaimana perubahan yang dibuat di tempat lain dapat sampai ke sana?

## Tingkat bukanlah janji fitur

Di [daftar SDK](https://modelcontextprotocol.io/docs/sdk), Go dan Ruby
sama-sama berada di Tier 1. Halaman [tingkat SDK](https://modelcontextprotocol.io/community/sdk-tiers)
menyatakan bahwa ekstensi protokol seperti Tasks "tidak diwajibkan untuk tingkat mana pun". Periksa
catatan setiap rilis untuk fitur yang Anda perlukan.

Kembali ke [ikhtisar pelajaran](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->