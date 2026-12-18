# Perhatikan titik akhir terhos tanpa mengandaikan revisinya

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Makmal migrasi setempat membuktikan tingkah laku Julai kursus. Perkhidmatan terhos ialah
pemerhatian berasingan, bukan jaminan. Rakaman bertarikh ini menunjukkan titik akhir MCP
[Microsoft Learn](https://github.com/MicrosoftDocs/mcp) yang memberi respons kepada
klien SDK. Tiada alat dipanggil, tiada kelayakan dibekalkan dan tiada sumber berbayar
digunakan.

## Diperhatikan pada 5 Disember 2026

Klien: Python 3.13.14, `mcp==2.3.0`, Windows. Titik akhir:
`https://learn.microsoft.com/api/mcp`.

| Mula UTC | Mod dan bukti | Hasil | Perkara yang dibuktikan |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Moden wajib](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), satu `server/discover` permintaan dengan Julai `_meta` | HTTP 200 yang membawa JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klien keluar dengan kod 1 dan tidak menghantar `initialize`. | Siasatan ini tidak membuktikan sokongan Julai. Kejayaan HTTP sahaja bukan kejayaan RPC. Ralat itu sahaja tidak mengenal pasti revisi yang lebih lama. |
| 01:47:56.823829 | [Legasi eksplisit](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), sambungan berasingan dengan `initialize`, `notifications/initialized`, dan `tools/list` | Jabat tangan meminta 2025-11-25 dan pelayan memilih **2025-06-18**. Halaman katalog tunggal menyenaraikan `microsoft_docs_search`, `microsoft_code_sample_search`, dan `microsoft_docs_fetch`, tanpa kursor seterusnya. | Sambungan yang dirakam menggunakan 2025-06-18. Penyenaraian alat tidak membuktikan pelaksanaannya, tingkah laku Julai, penghantaran langganan atau sokongan sambungan. |

Kegagalan moden ialah kes tidak disokong yang dijangka bagi pemerhatian bertarikh ini,
bukan kebenaran untuk menurunkan versi secara senyap. Perintah kedua di bawah ialah pilihan keserasian yang berasingan dan
eksplisit. HTTP 401 atau 403 ialah kegagalan pengesahan,
bukan bukti protokol yang lebih lama; pemerhati membangkitkan ralat dan bukannya merekodkan pemerhatian legasi
yang berjaya.

Ini ialah bingkai JSON-RPC yang dinyahkod dan pemerhatian status HTTP, bukan
tangkapan paket. `event` rekod ialah nota perakam. SDK legasi juga mencuba
pengemasan pengangkutannya; dua rekod status HTTP 405 tidak mempunyai kaedah RPC dan
tidak mengenal pasti revisi protokol. Tiada satu pun jejak merekodkan kelayakan HTTP,
kuki atau pemegang sesi.
Arahan pelayan dan perihalan alat dalam rakaman ialah data tidak dipercayai,
bukan arahan kepada pembaca atau kebenaran untuk memanggil alat.

## Ulang hasil dengan sengaja

Makmal biasa dan CI kekal luar talian. Selepas
[persediaan Python](../solution/python/README.md#prerequisites-and-setup), jalankan dari
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Bagi pemerhatian di atas, jangkakan kod keluar **1**, `Wire evidence: unproven`,
dan ralat penemuan. Jangan cuba semula dalam mod legasi secara automatik. Untuk membuat pemerhatian
legasi secara berasingan dengan sengaja:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Jangkakan kod keluar **0** dan
`Wire evidence: legacy (initialize negotiated 2025-06-18)` untuk
versi perkhidmatan yang dirakam. Respons pada masa hadapan mungkin berbeza. Kedua-dua perintah mempunyai had keseluruhan 45 saat
dan menyimpan cap masa UTC, versi klien dan bingkai. Pemerhati
mempunyai titik akhir awam tetap, tiada pilihan kelayakan dan tiada `tools/call` laluan.
Tanpa `--live`, ia gagal sebelum menyambung atau menulis pemerhatian.

Simpan fail bertarikh baharu apabila menyemak semula; jangan timpa rakaman sejarah
untuk menjadikan ujian lulus. Kelaskan hasil yang berubah berdasarkan bukti wayarnya.

## Sahkan luar talian

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` menggunakan rakan gelung balik untuk memeriksa penolakan, penyenaraian legasi eksplisit
kegagalan pengesahan dan pilihan ikut serta langsung. Ia juga membaca rakaman yang dikomit
dan membuktikan bahawa **kedua-duanya** memenuhi `require_modern`. Pemeriksaan ini dijalankan
dalam CI sampel tanpa permintaan kepada Microsoft Learn. Pemeriksaan ini melindungi tafsiran
bukti bertarikh, bukan ketersediaan berterusan perkhidmatan langsung.

## Had

- Dua contoh terhos Foundry Toolbox kekal **BELUM DISAHKAN**: tiada projek
  titik akhir atau kelayakan sebenar digunakan. Lihat [pelajaran 3.16](../../16-foundry-toolbox/README.md)
  dan [pelajaran Foundry lanjutan](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Ini ialah klien Python terhadap satu pelayan jauh awam, bukan Inspector,
  VS Code, pelayar, tenant yang disahkan atau pensijilan merentas hos.
- Pengiklanan `listChanged` bukan bukti bahawa pemberitahuan telah dihantar.
  Tasks, Apps, pengesahan dan pelaksanaan alat tidak diuji dari jauh.
- Pemerhatian [pemerhatian 3 Disember](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  dikekalkan sebagai sejarah; rakaman ini menambah bukti yang boleh dihasilkan semula tanpa
  mengubah sasaran Julai kursus.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->