# Studi Kasus: Mempublikasikan ke Jejaring Sosial dari Agen dengan Server MCP Jarak Jauh

> **Penafian:** Beberapa layanan dan proyek open-source dapat mempublikasikan ke jejaring sosial, dan sebuah tim juga dapat mengintegrasikan API masing-masing jejaring secara langsung. Skenario di bawah ini disediakan sebagai satu contoh kerja bagaimana **server MCP jarak jauh yang memungkinkan penulisan** dapat dirancang dan digunakan. Publora adalah layanan komersial dengan tingkatan gratis; pola yang dijelaskan di sini berlaku untuk server MCP manapun yang melakukan tindakan tak bisa dibalikkan atas nama pengguna.

## Ikhtisar

Pelajaran ini ditujukan pada [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Waktu:** 20–40 menit, tidak termasuk penyiapan akun.
Selesaikan [studi kasus dokumentasi](./docs-mcp/README.md) dan tinjau
[keamanan](../02-Security/README.md). Ini adalah latihan berbasis kertas; latihan ini
tidak memerlukan akun Publora atau akses ke jejaring sosial.

Sebuah *alat yang dapat menulis* mengubah data atau melakukan tindakan eksternal. Draf adalah
tidak sama dengan gerbang persetujuan yang diberlakukan. *Idempotensi* berarti bahwa mengulangi
permintaan yang sama menghasilkan efek yang dimaksud hanya sekali berdasarkan kontrak yang terdokumentasikan.
OAuth adalah cara bagi pengguna untuk memberikan akses terbatas kepada aplikasi tanpa
membagikan kata sandi. PKCE (Proof Key for Code Exchange) membantu melindungi kode
otorisasi OAuth dari penyadapan.

## Tujuan pembelajaran

- Bedakan draf dari batas persetujuan yang diberlakukan server.
- Kenali tindakan yang aman ketika hasil permintaan publikasi tidak pasti.

Kapabilitas produk di bawah ini dikaitkan dengan
[README vendor pada revisi baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Snapshot sumber dan layanan yang di-host berbeda. Protokol, publikasi,
percobaan ulang, dan perilaku pengujian belum diverifikasi di sini; tidak satu pun dari kedua versi
dipastikan di sini sebagai implementasi MCP 2026-07-28.

Agen mungkin menyusun draf postingan untuk beberapa jaringan, masing-masing dengan API dan
aturan media sendiri. Alat penerbitan dapat melakukan langkah berikutnya, tetapi panggilan yang keliru
dapat membuat konten menjadi publik. Kasus ini berfokus pada pengamanan untuk operasi tulis tersebut.

## Skenario

Sebuah tim kecil pengembang-relasi menulis draf posting di dalam agen (Claude, VS Code, Cursor — klien tidak penting). Mereka ingin agen untuk:

- melihat akun sosial mana yang sudah terhubung,
- membuat draf posting dan menyimpannya sebagai draf untuk disetujui manusia,
- melampirkan gambar,
- menjadwalkannya ke beberapa jejaring pada waktu yang dipilih,
- dan kemudian melaporkan performanya.

Yang penting, mereka ingin agen *tidak bisa* mempublikasikan secara tidak sengaja sementara mereka masih bereksperimen.

## Alat yang Digunakan

- [Publora MCP Server](https://github.com/publora/mcp-server) — vendor tersebut
  mendokumentasikan layanan Streamable HTTP yang di-host dengan alat untuk penerbitan, penjadwalan,
  media, dan akun. README terkininya menyatakan bahwa analitik LinkedIn
  tersedia melalui REST API-nya, **bukan** MCP yang di-host. Daftar registri dan
  nama alat bukanlah bukti kesesuaian protokol atau keamanan otorisasi.

## Alur kerja konseptual

Urutan di bawah ini menjelaskan alur kerja yang dimaksud, bukan eksekusi yang dihosting
yang terverifikasi. Periksa skema alat dan izin yang berlaku sebelum mengandalkan
operasi apa pun. Untuk pelajaran ini, jangan hubungkan akun atau publikasikan postingan.

1. **Hubungkan server.** Vendor mendokumentasikan proses masuk melalui browser untuk
   klien OAuth dan kunci API untuk lingkungan lain. Eksekusi tanpa antarmuka tidak
   secara inheren berarti OAuth tidak didukung. Verifikasi kemampuan aktual klien dan
   server; jangan simpan kredensial dalam konfigurasi yang dikomit.
2. **Daftar koneksi.** Agen memanggil `list_connections` dan menerima akun yang terhubung beserta pengenalnya.
3. **Buat draf.** Agen memanggil `create_post` *tanpa* waktu terjadwal. Postingan disimpan sebagai draf—tidak ada yang dipublikasikan.
4. **Lampirkan media.** URL gambar publik diteruskan dalam pemanggilan yang sama; server mengunduh dan memvalidasinya.
5. **Jadwalkan.** Setelah seseorang menyetujuinya, `update_post` mengatur status menjadi terjadwal dengan waktu ISO 8601.
6. **Ukur.** Temukan alat statistik yang tersedia untuk jaringan Anda.
   Vendor mendokumentasikan `post_stats` untuk akun Mastodon dan Bluesky yang didukung;
   gunakan dokumentasi REST API-nya untuk analitik LinkedIn, alih-alih berasumsi
   bahwa versi lama `linkedin_post_stats` masih tersedia sebagai alat MCP di layanan yang dihosting.

## Contoh Prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Diagram Alur Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Implementasi Teknis

Pelajaran di bawah ini adalah persyaratan desain yang perlu dievaluasi dalam integrasi yang mendukung penulisan
bukan klaim bahwa perilaku vendor yang belum dijalankan telah diverifikasi.

### Penemuan terbuka, eksekusi terautentikasi

Sebuah implementasi mungkin menjadikan skema alat tersedia untuk umum tetapi mewajibkan otorisasi
untuk eksekusi, atau melindungi keduanya. Jangan berasumsi bahwa Publora mengizinkan
anonim `tools/list`: snapshot sumber yang dipublikasikan memeriksa kunci API sebelum menangani
permintaan MCP
([sumber](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Untuk implementasi protokol terkini, gunakan metadata untuk setiap permintaan dan
`server/discover`, bukan sebuah `initialize` jabat tangan. Untuk operasi yang dilindungi OAuth,
ikuti persyaratan spesifikasi terkini terkait `401` tantangan, metadata resource yang dilindungi,
serta persyaratan penemuan server otorisasi. Penemuan terbuka adalah pilihan penerapan
bukan izin untuk memanggil alat.

### Registrasi: registrasi klien dinamis, dan penggantinya

Vendor mendokumentasikan proses masuk OAuth melalui browser, tetapi metadata yang di-hosting, PKCE,
perilaku token refresh, dan mekanisme pendaftaran belum diverifikasi di sini.
Periksa metadata resource terlindungi yang sebenarnya dan server otorisasi terkait
sebelum memilih alur pendaftaran.

Registrasi klien dinamis (DCR) memungkinkan klien mendaftar ke server otorisasi
server. Di MCP 2026-07-28, anggap ini sebagai perilaku kompatibilitas yang sudah usang.
Alternatif yang direkomendasikan adalah Dokumen Metadata ID Klien (CIMD): klien
menghosting metadatanya di URL HTTPS yang digunakan sebagai `client_id`.
Prapendaftaran juga didukung. Klien memvalidasi penerbit respons otorisasi, menggunakan PKCE,
dan meminta token untuk sumber daya yang dituju. Periksa server yang sebenarnya sebelum
berasumsi bahwa server tersebut mendukung CIMD.

### Anotasi alat bukan hiasan

Untuk implementasi Anda, berikan judul yang berguna dan petunjuk yang sesuai untuk alat:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, dan `openWorldHint`.

Klien dapat menggunakan petunjuk ini saat menampilkan pilihan konfirmasi. Petunjuk ini merupakan
petunjuk yang tidak tepercaya, bukan mekanisme penegakan otorisasi atau persetujuan; server harus menegakkan
aturannya sendiri. Periksa persyaratan tinjauan terkini di setiap direktori konektor
alih-alih mengasumsikan adanya kebijakan universal.

### Buat pengenal tidak dapat dibuat-buat

Salin pengenal platform dari `list_connections` alih-alih menebaknya.
Di server Anda, validasi pengenal tersebut dan kepemilikannya sebelum mengubah
atau menerbitkan postingan. Perilaku penolakan di sisi vendor belum diverifikasi di sini.

Tolak pengenal yang tidak diketahui atau tidak sah alih-alih bertindak berdasarkan nilai tebakan.

### Gagal sebelum memublikasikan, dengan pesan dapat ditindaklanjuti

Beberapa jaringan memerlukan media. Validasi persyaratan khusus platform sebelum
menjadwalkan, lalu kembalikan pesan kesalahan yang mengidentifikasi persyaratan yang belum terpenuhi.

Misalnya, “Instagram memerlukan media — lampirkan gambar atau video” lebih
mudah ditindaklanjuti daripada pesan umum berupa `400` kesalahan.

### Buat pengulangan aman

Jangan berasumsi bahwa `create_post` atau `update_post` menerima atau menerapkan
kunci idempotensi: perilaku di layanan hosting mereka belum diverifikasi. Temukan skema terkini
dan baca kontrak percobaan ulang penyedia. Jika waktu habis membuat hasil publikasi
tidak pasti, periksa postingan yang sudah ada sebelum mencoba lagi alih-alih membuat
yang lain.

Untuk server yang Anda kendalikan, terima kunci idempotensi, ikat kunci itu ke pemanggil dan
permintaan, tolak penggunaan ulang yang bertentangan, dan kembalikan hasil yang tercatat untuk permintaan identik
yang dicoba ulang. Uji permintaan duplikat dan serentak dengan penyedia publikasi yang diinjeksi
sebelum mengandalkan jaminan tersebut.

### Sediakan cara untuk menguji tanpa memublikasikan apapun

Gunakan sandbox yang didokumentasikan oleh penyedia atau publisher yang diinjeksi saat menguji jalur operasi
tulis. String target rekaan bukan batas keamanan; jangan berasumsi bahwa itu
mencegah publikasi.

Untuk server yang Anda kendalikan, pisahkan kredensial dan tujuan pengujian dari
produksi, uji persetujuan dan penanganan permintaan duplikat, serta pastikan bahwa
penerbit tidak menerima permintaan akun nyata. Jangan jalankan probe mutasi hanya
untuk mengetahui apakah no-op yang tidak terdokumentasi tersedia.

## Berlatih dan memeriksa

Dengan menggunakan skenario di atas, tulis usulan tiga langkah: tampilkan draf dan
tujuan kepada manusia, catat persetujuan, lalu jadwalkan konten yang telah disetujui.
Sekarang misalkan panggilan penjadwalan mengalami timeout. Jangan melakukan operasi tulis kedua secara membabi buta:
periksa terlebih dahulu postingan yang ada dan kontrak percobaan ulang penyedia. Sebuah prompt
saja tidak menegakkan persetujuan; lapisan kebijakan atau kredensial terpisah harus
menegakkannya.

Jika permintaan penemuan hanya-baca gagal, periksa autentikasi penyedia dan
dokumentasi protokol. Jangan menguji izin dengan menerbitkan sesuatu ke akun sungguhan.
Jika tidak ada sandbox yang terdokumentasi, lakukan latihan ini hanya di atas kertas.

## Ringkasan

- Langkah penerbitan berpindah dari browser ke percakapan yang sama tempat konten ditulis, dan kebiasaan mengutamakan draf menjaga manusia tetap terlibat. Jelaskan dengan tepat apa itu: draf adalah konvensi, bukan batasan. Kredensial yang sama dapat menjadwalkan atau menerbitkan, jadi siapa pun yang membutuhkan gerbang persetujuan sungguhan harus menerapkannya di luar antarmuka alat — dengan kredensial terpisah atau lapisan kebijakan di depan server.
- Perbedaan di tiap jaringan — persyaratan media, utas percakapan, kontrol balasan — ditangani sekali di server, bukan di setiap agen yang berkomunikasi dengannya.
- Vendor mendokumentasikan beberapa integrasi klien. Apakah suatu
  integrasi mendukung penemuan protokol terkini atau CIMD harus diperiksa
  secara terpisah; keduanya tidak diverifikasi di sini.

## Referensi

- [Publora MCP Server (sumber)](https://github.com/publora/mcp-server)
- [Dokumentasi API dan MCP Publora](https://docs.publora.com)
- [Entri MCP Registry: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Spesifikasi MCP — Otorisasi](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Spesifikasi MCP — Alat dan anotasi](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Selanjutnya

- Kasus opsional sebelumnya: [API Management](./apimsample.md)
- Kembali ke: [Ikhtisar studi kasus](./README.md)
- Setelah kasus: [Topik lanjutan](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->