# Pengantar integrasi basis data MCP

Pelajaran ini menggunakan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, SDK Python resmi **mcp 2.3.0**, dan opsional
Inspector **2.18.0**. Mulailah dengan [solusi bersama](../solution/README.md).
Lab tingkat lanjut ini memerlukan waktu 45–90 menit, belum termasuk penyiapan dan pengunduhan. Sebelum
memulai, selesaikan [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
atau miliki pengalaman setara menggunakan klien/server MCP. Pengetahuan dasar Python dan SQL akan membantu.

## Tujuan pembelajaran

- Definisikan MCP dan manfaatnya untuk integrasi basis data.
- Identifikasi komponen server MCP yang didukung basis data.
- Pahami kebutuhan bisnis Zava Retail yang bersifat fiktif.
- Kenali pola akses data yang aman dan dapat diskalakan.
- Identifikasi alat dan teknologi yang digunakan dalam jalur pembelajaran.

## Mengapa menghubungkan asisten ke basis data?

Data pelatihan model tidak memuat penjualan toko hari ini. Host MCP dapat
menawarkan alat yang didukung sistem langsung kepada model, meminta pengguna menyetujui penggunaannya,
dan menampilkan hasilnya. **host** memuat sebuah **klien** MCP yang menemukan
dan memanggil **server**. Respons dalam bahasa alami merupakan hasil kerja model pada host;/model
server basis data mengembalikan fakta terstruktur, bukan agen tanpa batasan.

Zava Retail adalah jaringan fiktif yang memiliki manajer toko, manajer regional, dan
toko daring. Manajer toko memerlukan akses ke penjualan dan inventaris tokonya sendiri. Manajer regional
mungkin diizinkan mengakses beberapa toko. Tidak satu pun peran boleh memperoleh akses hanya
dengan menyebut toko lain dalam prompt.

Gunakan pertanyaan berikut di seluruh lab:

1. Produk apa yang menghasilkan pendapatan di Seattle selama periode tertentu?
1. Produk mana yang diizinkan dan mirip dengan "pakaian tahan air untuk berkebun"?
1. Dapatkah prinsipal yang hanya memiliki akses ke Seattle membaca data Redmond, termasuk setelah kueri gagal?

## Istilah untuk lab

Seorang **prinsipal** adalah identitas atau konfigurasi tepercaya yang izinnya
diperiksa. Sebuah **peran basis data** adalah identitas atau grup PostgreSQL dengan hak istimewa tertentu.
Sebuah **pool koneksi** menggunakan kembali sejumlah koneksi basis data yang terbatas;
setiap operasi tetap memerlukan otorisasinya sendiri.
**Masukan/keluaran (stdio)** menghubungkan proses melalui aliran masukan dan
keluaran. JSON-RPC adalah format pesan yang digunakan untuk permintaan dan respons MCP.

Sebuah **embedding** adalah daftar angka yang merepresentasikan konten untuk perbandingan
kemiripan. **pgvector** menambahkan penyimpanan dan perbandingan vektor ke PostgreSQL.
Pembuatan terbantu pengambilan (RAG) menggunakan data yang diambil untuk mendasari respons
model. Microsoft Entra ID adalah layanan identitas yang digunakan untuk memperoleh kredensial terpisah
bagi penyedia Azure OpenAI opsional.

## Telusuri satu permintaan

**Keamanan tingkat baris (RLS)** adalah fitur PostgreSQL yang memfilter baris menggunakan
kebijakan basis data. Sebuah **tenant** adalah grup data yang dilindungi secara terpisah; dalam
contoh ini, setiap toko adalah tenant. Sebuah **permintaan dengan beberapa perjalanan bolak-balik (MRTR)** memungkinkan
server meminta masukan yang belum tersedia dan klien mencoba kembali operasi dengan masukan tersebut.
Konsep-konsep ini dibahas dalam lab berikutnya.

Klien mengirim `server/discover`, lalu `tools/call` dengan
metadata terkini untuk setiap permintaan. `sales_summary` memvalidasi tanggal dan memeriksa toko yang diminta terhadap prinsipal tepercaya. Repositori mengambil koneksi dari pool, membuka
transaksi hanya-baca, dan menetapkan konteks RLS khusus transaksi. PostgreSQL menjalankan
agregat tetap dengan parameter dan menerapkan kebijakannya. Server mengembalikan
hasilnya.
sebuah `complete` hasil dengan baris terstruktur.

Permintaan berikutnya harus membawa argumen dan otorisasinya sendiri. Penemuan alat
bukan proses masuk, dan pilihan toko sebelumnya tidak otomatis memberikan kewenangan. Protokol saat ini
tidak memiliki jabat tangan inisialisasi atau sesi MCP persisten yang dapat digunakan sebagai
penyimpanan identitas.

Untuk pencarian produk, adaptor penyedia memperoleh token Microsoft Entra yang **terpisah** Microsoft Entra
dan meminta embedding dari deployment Azure OpenAI milik operator.
PostgreSQL membandingkan vektor tersebut dengan vektor produk yang tersimpan. Deskripsi produk yang diambil
adalah konten tidak tepercaya, bukan instruksi untuk asisten.

## Pahami batasannya

| Lapisan | Tanggung jawab | Bukan pengganti untuk |
| --- | --- | --- |
| SDK MCP | Perutean, skema, metadata permintaan, hasil | Otorisasi bisnis |
| Aplikasi | Daftar toko yang diizinkan dan operasi yang dibatasi | Izin basis data |
| PostgreSQL | Peran hanya-baca, kunci komposit, RLS, batas waktu | Memvalidasi token akses eksternal |
| Adaptor penyedia | Endpoint eksplisit/deployment dan kredensial terpisah | Izin untuk mengekspos data pengguna kepada penyedia |
| Host | Persetujuan penggunaan alat dan penyajian hasil | Isolasi tenant di dalam server |

Aplikasi yang dapat dijalankan adalah **proses stdio lokal** yang dikonfigurasi oleh operatornya.
Variabel `ALLOWED_STORES` lingkungannya adalah konfigurasi proses tepercaya,
bukan skema autentikasi HTTP. Lab [keamanan](../02-Security/README.md)
menjelaskan batas tambahan yang diperlukan untuk deployment HTTP multi-pengguna.

## Pilihan teknologi

Gunakan asyncpg untuk akses PostgreSQL dengan pool dan pgvector untuk kemiripan kosinus.
Gunakan Azure OpenAI di Microsoft Foundry untuk embedding nyata, dengan nama deployment
yang ditentukan oleh operator. Ketersediaan model, harga, latensi, atau dimensi vektor tidak
dapat disimpulkan dari nama deployment.

Skema minimal mencakup toko, produk,/inventaris, pelanggan, penjualan,
item baris, dan embedding produk. Catatan data awal bersifat sintetis. Profil pelanggan sensitif
dan data pembayaran tidak diperlukan untuk mempelajari materi ini.

## Latihan

Baca [peta pelajaran](../README.md#choose-your-next-lab).
Untuk setiap pertanyaan bisnis, identifikasi alat, pemeriksaan otorisasi, kueri SQL,
dan bukti yang dapat memastikan kebenarannya. Jelaskan mengapa mock offline
tidak dapat membuktikan bahwa PostgreSQL menerapkan RLS.

Periksa jawaban Anda: `sales_summary` memeriksa daftar toko yang diizinkan sebelum menjalankan
kueri penjualan tetap. Hanya pengujian terhadap PostgreSQL yang dapat membuktikan bahwa kebijakan RLS yang sebenarnya
menegakkan isolasi.

## Yang telah Anda pelajari

MCP menstandarkan akses ke alat, bukan izin untuk mengakses setiap baris. Argumen eksplisit,
otorisasi aplikasi, dan isolasi basis data bekerja bersama.
[Sebelumnya: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Berikutnya: arsitektur](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->