# Amati endpoint yang di-host tanpa berasumsi tentang versinya

Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lab migrasi lokal membuktikan perilaku kursus pada bulan Juli. Layanan yang di-host adalah
pengamatan terpisah, bukan jaminan. Rekaman bertanggal ini menunjukkan endpoint MCP publik
[Microsoft Learn](https://github.com/MicrosoftDocs/mcp) merespons
klien SDK. Tidak ada alat yang dipanggil, tidak ada kredensial yang diberikan, dan tidak ada
sumber daya berbayar yang digunakan.

## Diamati pada 5 Desember 2026

Klien: Python 3.13.14, `mcp==2.3.0`, Windows. Endpoint:
`https://learn.microsoft.com/api/mcp`.

| Waktu mulai UTC | Mode dan bukti | Hasil | Yang dibuktikan |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern wajib](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), satu `server/discover` permintaan dengan Juli `_meta` | HTTP 200 yang membawa JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klien keluar dengan kode 1 dan tidak mengirim `initialize`. | Probe ini tidak membuktikan dukungan Juli. Keberhasilan HTTP saja bukan keberhasilan RPC. Galat itu saja tidak mengidentifikasi revisi yang lebih lama. |
| 01:47:56.823829 | [Legacy eksplisit](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), koneksi terpisah dengan `initialize`, `notifications/initialized`, dan `tools/list` | Jabat tangan meminta 2025-11-25 dan server memilih **2025-06-18**. Satu halaman katalog mencantumkan `microsoft_docs_search`, `microsoft_code_sample_search`, dan `microsoft_docs_fetch`, tanpa kursor berikutnya. | Koneksi yang direkam menggunakan 2025-06-18. Mencantumkan alat tidak membuktikan eksekusinya, perilaku Juli, pengiriman langganan, atau dukungan ekstensi. |

Kegagalan modern merupakan kasus tidak didukung yang diharapkan untuk pengamatan bertanggal ini,
bukan izin untuk menurunkan versi secara diam-diam. Perintah kedua di bawah merupakan pilihan kompatibilitas yang terpisah dan
eksplisit. HTTP 401 atau 403 adalah kegagalan otorisasi,
bukan bukti protokol yang lebih lama; pengamat mengeluarkan galat alih-alih mencatat pengamatan legacy yang
berhasil.

Ini adalah frame JSON-RPC yang didekodekan dan pengamatan status HTTP, bukan tangkapan
paket. `event` catatan merupakan catatan perekam. SDK legacy juga mencoba melakukan
pemeliharaan transportasinya; dua catatan status HTTP 405 tidak memiliki metode RPC dan
tidak mengidentifikasi revisi protokol. Kedua jejak tidak mencatat kredensial HTTP,
cookie, atau handel sesi.
Instruksi server dan deskripsi alat dalam rekaman adalah data yang tidak tepercaya,
bukan instruksi bagi pembaca atau izin untuk memanggil alat.

## Reproduksi dengan sengaja

Lab normal dan CI tetap offline. Setelah
[penyiapan Python](../solution/python/README.md#prerequisites-and-setup), jalankan dari
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Untuk pengamatan di atas, harapkan kode keluar **1**, `Wire evidence: unproven`,
dan galat penemuan. Jangan mencoba ulang secara otomatis dalam mode legacy. Untuk membuat
pengamatan legacy secara terpisah dan sengaja:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Harapkan kode keluar **0** dan
`Wire evidence: legacy (initialize negotiated 2025-06-18)` untuk versi layanan yang
direkam. Respons mendatang dapat berbeda. Kedua perintah memiliki batas waktu keseluruhan 45 detik
dan menyimpan stempel waktu UTC, versi klien, serta frame. Pengamat
memiliki endpoint publik tetap, tanpa opsi kredensial dan tanpa `tools/call` jalur.
Tanpa `--live`, proses gagal sebelum terhubung atau menulis pengamatan.

Simpan file baru bertanggal setiap kali memeriksa ulang; jangan timpa rekaman historis
agar pengujian berhasil. Klasifikasikan hasil yang berubah berdasarkan bukti di wire.

## Verifikasi secara offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` menggunakan peer loopback untuk memeriksa penolakan, pencantuman legacy secara eksplisit,
kegagalan otorisasi, dan keikutsertaan langsung. Ini juga membaca rekaman yang telah dikomit
dan membuktikan bahwa **tidak satu pun** memenuhi `require_modern`. Pemeriksaan ini dijalankan
dalam CI sampel tanpa permintaan ke Microsoft Learn. Pemeriksaan ini melindungi penafsiran
atas bukti bertanggal, bukan ketersediaan layanan langsung yang berkelanjutan.

## Batasan

- Dua contoh Foundry Toolbox yang di-host tetap **TIDAK TERVERIFIKASI**: tidak ada endpoint proyek
  atau kredensial nyata yang digunakan. Lihat [pelajaran 3.16](../../16-foundry-toolbox/README.md)
  dan [pelajaran Foundry lanjutan](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Ini adalah klien Python yang terhubung ke satu server publik jarak jauh, bukan sertifikasi
  Inspector, VS Code, browser, tenant terautentikasi, atau lintas host.
- Mengiklankan `listChanged` bukan bukti bahwa notifikasi telah dikirim.
  Tasks, Apps, otorisasi, dan eksekusi alat tidak diuji dari jarak jauh.
- Pengamatan [3 Desember](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  dipertahankan sebagai riwayat; rekaman ini menambahkan bukti yang dapat direproduksi tanpa
  mengubah target kursus pada bulan Juli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->