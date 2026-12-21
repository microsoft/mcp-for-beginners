# Merutekan permintaan alat MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0** dari
[persyaratan](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Perutean memilih tujuan yang menangani suatu permintaan.
Tekanan balik memperlambat atau menolak pekerjaan baru saat layanan mencapai kapasitasnya.
Operasi idempoten dapat diulangi tanpa menimbulkan efek tambahan.

## Tujuan pembelajaran

- Terapkan perutean berbasis konten ke layanan yang telah diketahui.
- Bedakan perutean aplikasi dari perutean berdasarkan nama/metode HTTP.
- Rencanakan penyeimbangan beban dengan tenggat waktu, pemeriksaan kesehatan, dan tekanan balik.
- Terapkan otorisasi sebelum memilih backend.

## Jalankan contoh

Server [lanjutan](../../../../05-AdvancedTopics/samples/advanced_server.py) menyediakan
`route_query` alat melalui MCP SDK resmi. Enum topiknya memilih
salah satu dari dua backend yang telah diketahui, `weather` atau `security`, lalu mengembalikan teks beserta
pengenal sumber. Tujuan yang tidak didukung akan gagal dalam validasi skema.

Dari `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Klien mencetak penemuan protokol dan dokumen fixture; klien tidak
memanggil `route_query`. Pengujian memanggil alat tersebut dengan `security` dan memeriksa bahwa
milik hasil tersebut `source` adalah `security`; pengujian juga memeriksa bahwa URL sembarang
ditolak. Harapkan ringkasan lulus/gagal pytest. Jika/tidak dapat diimpor, `mcp` aktifkan
lingkungan di [penyiapan modul](../README.md#run-and-validate).

Jembatan [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
menunjukkan model memilih alat ini, dengan daftar izin eksplisit dan persetujuan
sebelum host melakukan pemanggilan. Model tidak dapat memberikan URL tujuan sembarang
atau mengubah alat mana yang diizinkan.

## Lapisan perutean

| Lapisan | Tanggung jawab |
| --- | --- |
| Transport HTTP MCP | Cocokkan `Mcp-Method`/`Mcp-Name` dengan operasi |
| Kebijakan aplikasi | Periksa identitas, izin, masukan, dan tujuan |
| Router konten | Pilih backend yang memenuhi syarat untuk topik yang diminta |
| Penyeimbang beban | Pilih replika yang sehat dalam backend yang diotorisasi |
| Klien penyedia | Batasi permintaan; gunakan kredensial khusus layanan |

Header perutean bukan pernyataan identitas. Jangan gunakan header buatan model
untuk melewati kebijakan. Topik atau nama dokumen memilih konteks, bukan hak istimewa.

## Skalakan keputusan dengan aman

Gunakan aturan perutean eksplisit sebelum memperkenalkan pengklasifikasi berbasis model.
Ukur kesalahan, latensi, dan biaya pengklasifikasi berdasarkan kueri berlabel. Jika
pengklasifikasi tidak dapat memilih dengan yakin, kembalikan permintaan yang secara eksplisit tidak didukung
atau minta klarifikasi melalui
[permintaan beberapa kali bolak-balik (MRTR)](../mcp-protocol-features/README.md). Dalam
MRTR, server meminta masukan dan klien mencoba lagi dengan respons tersebut.
Jangan diam-diam mengirim data sensitif ke penyedia lain.

Di dalam backend yang diotorisasi, gunakan kedalaman antrean, latensi, dan kesehatan terukur
untuk penyeimbangan. Batasi konkurensi dan percobaan ulang; pemanggilan alat dengan efek eksternal
memerlukan idempotensi sebelum failover. Pemutus sirkuit harus melaporkan
layanan yang tidak tersedia, bukan mengembalikan hasil rekaan.

MCP tidak lagi menyediakan sesi protokol untuk afinitas. Simpan status yang diperlukan
lintas pemanggilan di backend bersama yang diotorisasi dan berikan
[handle yang dibuat server](../mcp-root-contexts/README.md). Katalog penemuan dan alat
tidak boleh berbeda-beda berdasarkan koneksi.

## Latihan

Tambahkan topik ketiga ke daftar izin, lalu uji rutenya dan penolakan terhadap
URL sembarang. Rancang backend dengan dua replika dan tentukan tenggat waktunya,
batas konkurensi, kebijakan kesehatan, dan aturan percobaan ulang. Contoh lokal ini tidak
mengukur beban atau menguji failover terdistribusi; uji hal tersebut terhadap
deployment Anda sebelum mengandalkannya.

## Periksa dan rangkum

Dapatkah model memilih URL backend sembarang dalam contoh ini? Tidak. Alat ini
hanya menerima topik `weather` dan `security` . Perutean memilih
tujuan setelah pemeriksaan kebijakan; pilihan rute itu sendiri bukan otorisasi.

## Langkah selanjutnya

**Sebelumnya:** [konteks eksplisit](../mcp-root-contexts/README.md) ·
**Selanjutnya:** [memanggil model secara langsung](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->