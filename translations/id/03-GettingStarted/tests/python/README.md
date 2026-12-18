# Verifikasi contoh Python Modul 03

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17** dan MCP Python SDK **2.3.0**.

## Yang akan Anda pelajari

Gunakan referensi opsional tingkat menengah ini bersama
[Pengujian dan debugging](../../08-testing/README.md).
Ini termasuk dalam perkiraan durasi pelajaran tersebut, yaitu 45–90 menit, tidak termasuk penyiapan.
Anda akan menjalankan pemeriksaan contoh Python dan membedakan lalu lintas MCP yang sesungguhnya dari
respons penyedia yang disimulasikan.

## Prasyarat

Selesaikan [Server pertama Python](../../01-first-server/solution/python/README.md)
dan baca [Modul 02](../../../02-Security/README.md) sebelum mempelajari contoh
otorisasi. Untuk menyegarkan ingatan tentang klien, alat, dan transport, lihat
[Konsep inti](../../../01-CoreConcepts/README.md). Mulailah dari
direktori root repositori dengan lingkungan virtual pelajaran server pertama yang sudah aktif. Jalankan
`python --version` untuk mengonfirmasi interpreter.

## Cara kerja pemeriksaan

Sebuah *fixture* menyiapkan pengujian dan membersihkannya setelah selesai. Fixture ini menjalankan
server di mesin lokal dan membuat kunci penandatanganan sementara. Penyedia model
disimulasikan; permintaan ke server MCP benar-benar terjadi. Anda tidak memerlukan
akun cloud atau token akses.

## Jalankan rangkaian pengujian

### Langkah 1: Instal paket pengujian

Di lingkungan aktif Anda, jalankan:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Langkah 2: Jalankan kedua kumpulan pengujian

Berikan kedua direktori kepada pytest agar Anda memeriksa contoh dan kalkulator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Eksekusi yang berhasil berakhir dengan `passed` jumlah hasil pytest dan tanpa kegagalan. Jika
pytest tidak dapat mengimpor sebuah paket, gunakan `python -m pip --version` untuk memeriksa
lingkungan sebelum mengulangi langkah 1. Jika pengujian gagal, jalankan kembali langkah 2 dengan
`-x` agar proses berhenti pada kegagalan pertama dan menampilkan namanya.

## Cakupan berdasarkan root contoh

Semua jalur di bawah ini relatif terhadap `03-GettingStarted`. Untuk istilah token,
(JWT dan kunci publik yang digunakan untuk memverifikasinya), lihat
[Autentikasi sederhana](../../11-simple-auth/README.md).
MRTR berarti [permintaan pulang-pergi multi putaran][mrtr]:
server dapat meminta masukan tambahan dari kliennya.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Root contoh | Cakupan |
| --- | --- |
| `01-first-server/solution/python` | Penemuan, kedua alat, dan sebuah templat |
| `02-client/solution/python` | Klien yang diluncurkan dari luar direktorinya sendiri; pencarian kode opsional melalui stdio |
| `03-llm-client/solution/python` | Hasil alat dikembalikan ke model yang disimulasikan |
| `05-stdio-server/solution/python` | Empat alat dan argumen tidak valid |
| `06-http-streaming/solution/python` | Progres, perutean, dan header HTTP |
| `10-advanced/code/python` | Definisi alat, validasi, dan klien |
| `11-simple-auth/code/basic/python` | Verifikasi token dan `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Penandatanganan token; tanpa server MCP |
| `11-simple-auth/solution/python` | Verifikasi token dan `Admin.Write` |
| `16-foundry-toolbox/python` | Header Bearer, daftar alat, dan metadata persetujuan terhadap pengganti lokal; tanpa Azure |
| `samples/python` | Alat kalkulator, pembagian dengan nol, dan klien |

Beberapa contoh menggunakan helper bersama: kedua contoh autentikasi menggunakan
pemeriksaan token yang sama.
Jalankan kedua jalur pada langkah 2 agar Anda menguji kode bersama serta
kalkulator. Rangkaian pengujian ini juga mengompilasi cuplikan Python dari pelajaran tertentu
serta menjalankan contoh pengujian dan kalkulator Toolkit secara luring.

## Pemeriksaan protokol dan keamanan

Penemuan meminta server menyatakan kemampuan yang didukungnya. Klien mengunci `mode="2026-07-28"`,
mengirim `server/discover` yang sebenarnya dengan
`client.session.send_discover("2026-07-28")`, memvalidasi `DiscoverResult`, lalu
mengadopsinya. Dalam SDK ini, `session.discover()` saja mengembalikan hasil sintetis
yang diinstal oleh mode terkunci. Fallback legacy otomatis dan hasil sintetis bukan
bukti dukungan modern.
Pengujian lain memeriksa pesan secara langsung. Pengujian ini memeriksa jenis hasil,
apakah hasil dapat digunakan kembali, apakah daftar alat yang berulang tetap berada dalam
urutan yang sama, dan apakah versi yang tidak didukung mengembalikan `-32022`.
Pengujian ini menguji alat, sumber daya, dan templat sumber daya. Server-server ini
tidak menyediakan prompt.

Pemeriksaan HTTP mensyaratkan POST dengan versi, metode, dan metadata nama yang cocok,/serta/tanpa
inisialisasi legacy, header sesi, atau aliran GET mandiri.
Pengujian otorisasi membedakan kredensial yang tidak ada atau tidak valid (401)
dari kredensial yang tidak memiliki izin untuk operasi tersebut (403). Pengujian ini juga
memeriksa tanda tangan, masa berlaku, serta penerbit dan penerima token yang dituju.
Pengujian MRTR menggunakan [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), server
elisitasi khusus pengujian, bukan contoh Sampling yang telah dihapus. Pengujian ini mencakup
panggilan stdio dan HTTP yang sebenarnya, persetujuan,/penolakan,/pembatalan, pengubahan, kedaluwarsa,
argumen yang berubah, penolakan kelanjutan lintas alat dan lintas pemanggil, serta
pemutaran ulang identik. Pengujian subjek terautentikasi tetap menggunakan verifier JWT
yang sebenarnya dari solusi autentikasi.

## Batasan

Rangkaian pengujian ini tidak memeriksa penyedia model, proses masuk, atau deployment yang sesungguhnya.
Fixture pengujian menyimpan catatan di memori; mulai ulang akan menghapus data tersebut.
Status tersegel tidak mencegah pemutaran ulang identik yang membuat catatan lain.
Mutasi produksi memerlukan idempotensi persisten yang terikat pada pemanggil dan
otorisasi per operasi. Fixture ini bukan contoh deployment.

Bacaan lebih lanjut: [pengujian SDK resmi](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
dan [otorisasi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Periksa pemahaman Anda

Jika pengujian klien-model berhasil, jalur mana yang diperiksanya? Model yang disimulasikan
dapat meminta alat dan menerima hasilnya melalui klien MCP dan
server yang sesungguhnya. Pengujian itu tidak menguji akun penyedia aktif Anda.

## Ringkasan dan langkah berikutnya

Anda dapat menggunakan pemeriksaan lokal untuk menguji alat, transport, dan otorisasi
tanpa mengirim data ke penyedia. Kembali ke
[Pengujian dan debugging](../../08-testing/README.md) untuk merancang pemeriksaan Anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->