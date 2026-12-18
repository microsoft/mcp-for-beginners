# Konteks eksplisit dan handle yang diterbitkan server

Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh ini menggunakan Python **3.13.17** dan yang resmi `mcp` SDK **2.3.0**.

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, pengunduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Handle adalah pengenal opak yang digunakan untuk merujuk pada status yang disimpan di server. OS berarti
sistem operasi.

## Tujuan pembelajaran

- Teruskan konteks secara eksplisit melalui argumen alat dan URI sumber daya.
- Bedakan pemilihan konteks dari izin untuk mengakses data.
- Buat, gunakan, kedaluwarsakan, dan cabut handle konteks yang opak.
- Rancang state lintas-panggilan tanpa sesi protokol.

## Mengapa ini menggantikan Roots

Sebuah aplikasi sering kali perlu melakukan beberapa panggilan untuk merujuk ke dokumen yang sama. Hal itu
tidak mengharuskan klien mengumumkan root sistem berkas atau server mengingat
koneksi yang telah diinisialisasi. Pilih salah satu dari tiga pola yang tersedia saat ini:

| Persyaratan | Pola |
| --- | --- |
| Konteks kecil | Teruskan nama dokumen yang tercantum dalam daftar izin sebagai argumen |
| Konten yang dapat dialamatkan | Baca `lesson://documents/weather` |
| State lintas panggilan | Teruskan handle opak yang dibuat server sebagai argumen |

Baik URI maupun handle bukanlah keputusan otorisasi. Filesystem
path yang diberikan tidak memberikan izin untuk membaca path tersebut.

## Jalankan contoh

Dari `05-AdvancedTopics`, instal [dependensi dengan versi yang dikunci](../../../../05-AdvancedTopics/requirements.txt)
di lingkungan virtual, lalu jalankan:

```powershell
python samples\advanced_client.py
```

Pihak [server](../../../../05-AdvancedTopics/samples/advanced_server.py) menggunakan daftar kecil dokumen publik yang
diizinkan, alih-alih menerima jalur sistem berkas sembarang. Pihak
[klien](../../../../05-AdvancedTopics/samples/advanced_client.py) membuka `weather`, meneruskan hasil
handle ke `read_context`, lalu menutupnya dalam sebuah `finally` blok. Sistem ini menggunakan
`Client(..., mode="2026-07-28")`; tidak ada jabat tangan inisialisasi.

Komponen `ContextStore` mengikat setiap handle ke principal OS lokal dan membuatnya kedaluwarsa
setelah 60 detik, serta memeriksa ulang daftar izin dokumen pada setiap pembacaan. Pencabutan
menghapus handle. Handle yang tidak dikenal, kedaluwarsa, dimiliki pihak yang salah, atau telah dicabut menghasilkan
kesalahan yang sama sehingga pemanggil tidak dapat membedakan handle milik pengguna lain.

Ini adalah **contoh konteks khusus stdio**. Pengikatan pengguna OS-nya sesuai
untuk subprocess yang diluncurkan secara lokal, bukan server HTTP jarak jauh yang digunakan bersama. Versi yang diterapkan
harus memperoleh identitas principal dari middleware autentikasi yang divalidasi,
bukan dari argumen alat, metadata klien, atau header permintaan sembarang.
Simpan handle di backend bersama yang terotorisasi jika beberapa replika membutuhkannya.
Pertahankan masa kedaluwarsa dan pemeriksaan otorisasi untuk setiap operasi, meskipun handle tersebut
tidak dapat diprediksi secara kriptografis.

## Buktikan bahwa handle milik pemanggil A ditolak untuk pemanggil B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` di
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) menjalankan dua
klien dalam proses yang sama terhadap satu `ContextStore`, dengan principal `alice` dan `bob`,
serta menegosiasikan `2026-07-28`. Alice membuka konteks dan mendapatkan handle. Bob
menggunakan kembali handle yang persis sama dan menerima kesalahan yang sama `Context unavailable` seperti
handle palsu, sehingga kesalahan tersebut tidak mengungkapkan bahwa handle itu ada. Operasi Bob
`close_context` juga gagal, dan Alice masih dapat membaca setelahnya. Hapus
`entry.principal != principal` pemeriksaan di `ContextStore.read` dan pengujian ini
gagal. Sebuah handle menunjuk ke state; handle tidak pernah memberi otorisasi kepada pemanggil.

## MRTR bukan sesi

Saat alat memerlukan masukan tambahan yang tidak sensitif, kembalikan `InputRequiredResult`
dan biarkan klien mencoba kembali operasi asli dengan `inputResponses`.
Pelajaran [pelajaran protokol](../mcp-protocol-features/README.md) menguji alur tersebut.
Jika Anda menggunakan `requestState`, ikat state yang dilindungi integritas ke prinsipal,
operasi, parameter, dan masa kedaluwarsa singkat; terapkan penggunaan sekali saja di sisi server ketika
operasi memerlukannya. Contoh ini tidak memerlukan `requestState` karena
pilihan audiensnya hanya memengaruhi ringkasan singkat yang hanya dapat dibaca.

## Latihan

Jalankan tes konteks, lalu tambahkan dokumen ketiga ke daftar izin server.
Pastikan bahwa nama yang tidak dikenal, string traversal, pemilik yang salah, handle kedaluwarsa,
dan handle yang ditutup gagal. Jelaskan di mana autentikasi akan menyediakan identitas dalam
deployment jarak jauh.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Sejarah: cara Roots bekerja dahulu

> [!NOTE]
> Sebelum `2026-07-28`, server dapat mengirim permintaan `roots/list` tanpa diminta
> untuk mengetahui direktori mana yang diekspos oleh klien. Roots ditandai usang di
> `2026-07-28` dan memenuhi syarat untuk dihapus pada atau setelah 2027-07-28; tanggal tersebut
> bukan janji penghapusan. Server yang masih memerlukan Roots untuk
> kompatibilitas memintanya di dalam MRTR `input_required` hasil, bukan sebagai sebuah
> permintaan yang dimulai oleh server. Roots tidak pernah menjadi batas kontrol akses:
> klien tidak menegakkannya, jadi server tetap mengotorisasi setiap jalur.
> Ajarkan penggunaan argumen eksplisit, URI resource, dan handle yang diterbitkan server sebagai gantinya,
> seperti yang dilakukan pelajaran ini.

## Periksa dan rangkum

Apakah kepemilikan handle membuktikan bahwa pemanggil boleh membaca dokumen? Tidak.
Server harus memeriksa pemanggil dan masa berlaku pada setiap pembacaan. Contoh lokal ini mengikat
handle ke pengguna sistem operasi; layanan bersama memerlukan principal yang terautentikasi
dan penyimpanan bersama yang sesuai.

## Referensi

- [Fitur yang tidak digunakan lagi dan penggantinya](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Siklus hidup tanpa status](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Permintaan multi-putaran bolak-balik](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Apa selanjutnya

**Sebelumnya:** [konten multimodal](../mcp-multi-modality/README.md) ·
**Berikutnya:** [perutean](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->