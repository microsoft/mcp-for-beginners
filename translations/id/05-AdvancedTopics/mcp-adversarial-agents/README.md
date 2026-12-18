# Penalaran adversarial multiagen dengan MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, dan `openai` **3.44.0**, yang dipatok versinya di
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, pengunduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan siapkan [lingkungan pengujian lokal](../README.md#run-and-validate).
Di sini, adversarial berarti agen-agen sengaja mempertimbangkan argumen yang berlawanan;
ini tidak memberi mereka izin untuk melewati perlindungan alat.
Baseline adalah pendekatan pembanding, seperti menjawab pertanyaan yang sama
dengan satu agen, yang menjadi tolok ukur evaluasi debat.

## Tujuan pembelajaran

- Beri agen-agen independen peran penalaran yang berlawanan atas bukti MCP yang sama.
- Pertahankan asal-usul bukti sambil menjaga percakapan setiap agen tetap terpisah.
- Tambahkan langkah juri dengan batasan yang melaporkan ketidakpastian.
- Bedakan kesepakatan dalam debat dari kebenaran, dan tegakkan kebijakan alat secara terpusat.

## Jelajahi contoh

Fungsi [debate](../../../../05-AdvancedTopics/samples/debate.py) menggunakan SDK penyedia saat ini dan
MCP resmi `Client`. Fungsi ini mengambil bukti hanya-baca yang sama melalui
`route_query`, lalu mengirimkannya ke dua panggilan Responses yang independen:

| Peran | Instruksi |
| --- | --- |
| Mendukung | Dukung klaim tersebut dengan mengutip sumber dan menyebutkan ketidakpastian |
| Menentang | Bantah klaim tersebut dengan menggunakan bukti yang sama |
| Juri | Bandingkan kedua argumen dengan bukti; kesepakatan bukanlah bukti |

`asyncio.TaskGroup` membatasi dua tugas argumen paralel dan membatalkan
tugas saudaranya jika salah satunya gagal. Panggilan penyedia ketiga yang terpisah menilai hasilnya.
Setiap argumen memiliki batas keluaran 400 token; juri memiliki batas 500 token.
Tidak ada pembuatan agen secara rekursif maupun loop debat tanpa batas.

Bukti berasal dari fixture sintetis eksplisit di
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Bukti ini tidak disajikan sebagai
cuaca langsung ataupun sebagai pengganti ketika penyedia gagal. Untuk latihan
riset langsung, ganti dengan sengaja menggunakan
[server pencarian yang telah diuji](../web-search-mcp/README.md), sambil mempertahankan URL dan tanggal.

## Jalankan dan uji

Dari `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Pengujian ini memanggil `debate` dengan klien MCP modern yang sebenarnya dan penyedia yang di-mock. Pengujian ini memeriksa
bukti bersama, peran yang berlawanan, panggilan yang berbeda, masukan juri,
batas keluaran, dan penanganan kegagalan. Bridge
[Foundry](../mcp-foundry-agent-integration/README.md) menyediakan pola
penerapan dan kredensial untuk aplikasi host langsung.

Untuk menjalankan debat dari host tersebut, berikan klien penyedia yang telah dikonfigurasi,
`Client(..., mode="2026-07-28")`, nama penerapan, dan klaim yang dibatasi.
Simpan kredensial penyedia di luar prompt dan argumen alat.
Pengujian lokal tidak menguji debat model langsung atau membuktikan adanya peningkatan
kualitas maupun perilaku penagihan cloud. Evaluasi hal-hal tersebut memerlukan kredensial
dan kumpulan data evaluasi.

## Batasan dan keselamatan

Dua agen dapat memiliki premis keliru yang sama. Juri dapat lebih menyukai prosa yang lancar
daripada bukti. Evaluasi pola ini terhadap baseline agen tunggal dengan menggunakan
pertanyaan yang jawabannya diketahui, pemeriksaan kutipan, dan tinjauan manusia. Ukur tambahan
latensi dan biaya, serta tingkat kesalahan.

Akses alat tetap menjadi keputusan kebijakan/server host. Peran yang berlawanan tidak memberi
izin untuk mengeksekusi kode, menelusuri sumber daya privat, atau melewati persetujuan.
Contoh ini sengaja tidak menyediakan alat eksekusi kode sembarang.
Teks yang diambil tetap merupakan data yang tidak tepercaya, meskipun dikutip oleh kedua agen.

MCP tidak memiliki sesi protokol yang secara implisit membagikan riwayat agen. Fungsi ini
mengirim bundel bukti eksplisit ke panggilan penyedia yang terpisah.
Jika Anda menyimpan artefak debat, ikat referensinya ke prinsipal yang terautentikasi,
batasi masa penyimpanan, dan otorisasi ulang setiap pembacaan.

## Latihan

Buat kumpulan evaluasi kecil yang berisi klaim ambigu dan keliru. Bandingkan hasil
agen tunggal, debat, dan tinjauan manusia. Tambahkan kasus kegagalan penyedia
dan pastikan aplikasi melaporkan kegagalan alih-alih mengarang
argumen atau menyatakan adanya konsensus.

## Pemeriksaan dan rangkuman

Jika kedua agen sepakat, apakah klaim itu terbukti? Tidak. Keduanya dapat memiliki premis keliru
atau bukti yang menyesatkan. Periksa sumber secara mandiri dan bandingkan debat
dengan baseline; host tetap menegakkan izin alat yang sama.

## Berikutnya

**Sebelumnya:** [fitur protokol](../mcp-protocol-features/README.md) ·
**Berikutnya:** kembali ke [indeks topik lanjutan](../README.md) untuk memilih topik lain.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->