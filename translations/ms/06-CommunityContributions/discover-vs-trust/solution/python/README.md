# Penemuan tidak sama dengan kepercayaan dalam Python

> Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sahkan penyenaraian pendaftaran setempat, tetapkan versi definisi alat yang diluluskan seseorang,
dan kekalkan output alat sebagai data petikan. Baca [gambaran keseluruhan makmal](../../README.md)
dahulu.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya. Satu-satunya
pin ialah MCP SDK 2.3.0. Semakan skema menggunakan `jsonschema`, yang SDK
sudah pasang.

## Jalankan

```powershell
python -W error client.py
```

Klien mengesahkan tiga penyenaraian dalam `fixtures`, memulakan `server.py` melalui
stdio sebanyak tiga kali, dan mencetak laporan JSON. Bandingkannya dengan
[output yang dijangka](../../README.md#run-the-lab).

Pilihan elektif ialah Beta dan bersifat pilihan. Setiap pelaksanaan memulakan fixture pada port yang tersedia
`127.0.0.1` , kemudian menghentikannya:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Fail

| Fail | Tujuan |
| --- | --- |
| `trust_gate.py` | Pengesahan penyenaraian, penyelarasan pakej, senarai benarkan berkunci asal, pencincangan definisi, gerbang alat dan output petikan |
| `server.py` | Yang `MCPServer` fixture. Jalankannya dengan `--variant trusted` atau `--variant changed` melalui stdio. Untuk pilihan elektif, `loopback_http` menyediakannya pada `127.0.0.1` dengan Katalog AI dan Kad Pelayan. |
| `client.py` | Panduan tiga pelaksanaan |
| `server_card.py` | Pengambilan kad pilihan elektif Beta, pengesahan dan perbandingannya dengan `server/discover` |
| `server_card_elective.py` | Menjalankan pilihan elektif untuk satu varian kad |
| `skill_gate.py` | Gerbang pada hos bagi pilihan elektif Skills: semakan manifes, kelulusan yang terikat pada asal, pembacaan malas yang disahkan dan `allowed-tools` pemberian |
| `fixtures/skills.json` | Tiga `skills/list` syot kilat yang direkodkan: dipercayai, fail tambahan dan perihalan yang diubah |
| `test_discover_vs_trust.py` | 37 ujian luar talian |
| `fixtures/` | Penyenaraian yang sah, yang tidak sah, yang menggunakan ruang nama salah dan metadata pakej setempat dengan `mcp-name` penandanya |
| `schema/` | Skema pendaftaran dan Kad Pelayan yang dipinkan, lesennya dan [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) dengan URL, komit dan cincangan SHA-256 |

## Pengesahan

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Jangkakan 37 ujian lulus. Anda juga boleh menjalankannya dengan
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Ujian ini tidak menggunakan rangkaian selain `127.0.0.1` dan tiada kelayakan, dan fixture
tidak pernah menulis di mana-mana. Kebanyakannya bersambung ke pelayan dalam proses. Ujian elektif
memulakan fixture HTTP pada port gelung balik yang tersedia, dan ujian skrip yang didokumenkan
menjalankan `client.py` dan `server_card_elective.py` sebagai subproses dengan
amaran dianggap sebagai ralat.

| Kelas ujian | Perkara yang dibuktikan |
| --- | --- |
| `ListingTests` | Penyenaraian yang sah lulus. Penyenaraian yang tidak sah gagal pada skema yang dipinkan, manakala penyenaraian yang menggunakan ruang nama salah gagal pada ruang nama dan pemilikan. Ruang nama yang menyerupai, ketidakpadanan pakej, penanda npm atau OCI yang salah, julat versi dan bait skema yang berubah akan ditolak. |
| `DiscoveryIsNotPermissionTests` | Alat yang ditemui tidak boleh dipanggil sehingga ditambahkan pada senarai benarkan. `readOnlyHint` tidak memberikan kelulusan. Kelulusan mengikut asal yang dikonfigurasikan, bukan `serverInfo`. |
| `ToolPoisoningTests` | Definisi yang tidak berubah lulus. Perihalan yang berubah, alat baharu atau perubahan anotasi disekat sehingga seseorang meluluskannya. Output yang berubah dan teks yang disuntik kekal sebagai data petikan bersama asalnya. |
| `ServerCardElectiveTests` | Pilihan elektif Beta: kad yang tepat sepadan dengan `server/discover` dan tidak memberikan apa-apa, kad yang menyimpang ditolak berbanding `server/discover`, kad yang tidak sah gagal pada skema, HTTP biasa di luar gelung balik ditolak, dan entri katalog memerlukan tepat satu daripada `url` atau `data`. |
| `DocumentedScriptsTests` | Kedua-dua skrip dijalankan dengan `-W error`, tidak menulis apa-apa ke stderr dan mencetak hasil utama. |

Kembali ke [gambaran keseluruhan makmal](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->