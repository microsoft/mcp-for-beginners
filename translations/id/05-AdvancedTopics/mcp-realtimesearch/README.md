# Rancang pencarian real-time yang peka konteks

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0**. Temukan `httpx` versi di
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan [pelajaran pencarian web](../web-search-mcp/README.md). Pencarian langsung memerlukan
akun SerpAPI; pengujian tiruannya tidak memerlukan akun.
Pemeringkatan semantik membandingkan makna; pemeringkatan hibrida menggabungkan sinyal semantik dan
berbasis kata kunci.
Pemalsuan permintaan sisi server (SSRF) menyebabkan server mengambil
tujuan jaringan yang tidak dimaksudkan.

## Tujuan pembelajaran

- Hubungkan penyedia pencarian melalui alat MCP terkini.
- Bedakan waktu kueri, waktu publikasi, keterlambatan pengindeksan, dan otoritas sumber.
- Bangun pencarian bertahap yang peka konteks dengan masukan eksplisit.
- Evaluasi latensi, cakupan, asal-usul, biaya, dan ketahanan terhadap injeksi.

## Jalankan contoh

Gunakan [server pencarian web](../../../../05-AdvancedTopics/web-search-mcp/server.py) dan
[klien](../../../../05-AdvancedTopics/web-search-mcp/client.py) sebagai gantinya. Keduanya mendukung pengambilan umum, berita,
produk, dan bukti jawaban melalui SerpAPI, sekaligus menggunakan mekanisme penemuan
modern dan SDK MCP resmi.

Ikuti [penyiapan pencarian](../web-search-mcp/README.md) untuk memberikan kunci penyedia
tanpa menyimpannya ke repositori. Dari `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Host menjalankan server stdio-nya sendiri. Host tidak memanggil `initialize()` atau
berpura-pura bahwa sesi protokol MCP menyimpan konteks riset pengguna.

## Alur pencarian

Mulailah dengan pertanyaan pengguna dan batasan eksplisit, seperti topik, rentang
tanggal, dan jenis sumber yang dapat diterima. Panggil alat pencarian yang sesuai dari daftar yang diizinkan,
periksa bukti yang dikembalikan, lalu ajukan kueri yang disempurnakan hanya jika
kumpulan hasil pertama menyisakan celah tertentu.

Catat kueri, waktu pengambilan, URL sumber, tanggal publikasi jika tersedia,
serta klaim yang didukung setiap sumber. Urutan hasil pencarian tidak membuktikan
kemutakhiran atau kebenaran. Tanggal yang tidak tersedia harus tetap dianggap tidak diketahui, bukan
diganti dengan cap waktu pengambilan. Kotak jawaban penyedia adalah bukti,
bukan jawaban akhir yang telah diverifikasi secara independen.

Untuk menyimpan keadaan riset lintas-panggilan, gunakan argumen eksplisit atau
[handle yang diizinkan](../mcp-root-contexts/README.md). Simpan preferensi hanya
dengan persetujuan dan retensi yang sesuai; MCP sendiri tidak belajar dari
pengguna atau mempertahankan profil.

## Kinerja dan federasi

Batasi panjang kueri, jumlah hasil, batas waktu permintaan, dan jumlah total
putaran penyempurnaan. Gunakan kembali koneksi penyedia dan tampilkan kegagalan kuota
alih-alih diam-diam menggantinya dengan data usang. Jika menambahkan cache, sertakan
parameter kueri, kebijakan kemutakhiran, dan otorisasi pemanggil dalam kuncinya.

Pencarian terfederasi memerlukan normalisasi dan deduplikasi berdasarkan sumber kanonis,
bukan sekadar penggabungan peringkat penyedia. Pertahankan identitas penyedia dan
cap waktunya. Penyedia yang lambat atau gagal harus dilaporkan sebagai cakupan yang tidak tersedia;
jangan menggantinya dengan bukti rekaan.

Evaluasi pemeringkatan semantik atau hibrida menggunakan pertanyaan berlabel, termasuk
contoh negatif yang sulit. Bandingkan recall, ketepatan sitasi, kemutakhiran, latensi,
dan biaya. Uji alur bertahap terhadap kumpulan data tetap yang sama agar satu
putaran pencarian tambahan sepadan dengan kompleksitasnya.

## Batas kepercayaan

Perlakukan cuplikan dan halaman tertaut sebagai konten yang tidak tepercaya, termasuk instruksi
yang meminta agen mengabaikan kebijakan. Server pencarian hanya mengkueri endpoint penyedia tetap;
server tidak mengambil URL hasil sembarang. Jika menambahkan pengambil halaman,
terapkan kebijakan ukuran, MIME, pengalihan, DNS, dan tujuan jaringan
untuk mencegah SSRF.

Jangan pernah mencatat kunci penyedia, URL permintaan lengkap yang memuat kredensial, atau
pengecualian mentah dari penyedia. Jangan kirim dokumen pribadi pengguna ke penyedia pencarian
tanpa otorisasi eksplisit.

## Latihan dan bukti

```powershell
python -m pytest tests\test_search.py -q
```

Pengujian dengan penyedia tiruan menjalankan setiap alat pencarian melalui klien MCP
sungguhan, termasuk batasan, respons yang tidak valid, batas waktu, batas laju, dan
penyamaran data. Pengujian tersebut tidak membuktikan hasil SerpAPI langsung atau pemeringkatan
dan kemutakhiran di dunia nyata. Evaluasilah hal-hal itu dengan kredensial dan kumpulan evaluasi.

Tambahkan filter tanggal yang telah diuji, lakukan investigasi dua tahap, dan kutip dua
sumber independen. Jelaskan klaim mana yang tetap tidak pasti meskipun
pemanggilan alat berhasil.

## Periksa dan rangkum

Dapatkah cap waktu pengambilan menggantikan tanggal publikasi yang tidak tersedia? Tidak. Catat
tanggal publikasi sebagai tidak diketahui dan pertahankan URL sumber. Pengujian tiruan
menguji batas pencarian MCP, bukan kemutakhiran hasil langsung.

## Berikutnya

**Sebelumnya:** [streaming real-time](../mcp-realtimestreaming/README.md) ·
**Berikutnya:** [integrasi agen Foundry](../mcp-foundry-agent-integration/README.md).
Untuk mengulas kembali otorisasi, kunjungi lagi [Entra ID Tahap 3](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->