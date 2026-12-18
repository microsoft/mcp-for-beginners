# Penemuan tidak sama dengan kepercayaan di Python

> Pelajaran ini menargetkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validasi daftar registri lokal, tetapkan definisi alat yang disetujui seseorang,
dan perlakukan keluaran alat sebagai data yang dikutip. Baca [ringkasan lab](../../README.md)
terlebih dahulu.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya. Satu-satunya
pin adalah MCP SDK 2.3.0. Pemeriksaan skema menggunakan `jsonschema`, yang sudah
dipasang oleh SDK.

## Jalankan

```powershell
python -W error client.py
```

Klien memvalidasi tiga daftar di `fixtures`, memulai `server.py` melalui
stdio sebanyak tiga kali, dan mencetak laporan JSON. Bandingkan dengan
[keluaran yang diharapkan](../../README.md#run-the-lab).

Elektif ini adalah Beta dan opsional. Setiap proses menjalankan fixture pada
`127.0.0.1` port yang bebas, lalu menghentikannya:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Berkas

| Berkas | Tujuan |
| --- | --- |
| `trust_gate.py` | Validasi daftar, rekonsiliasi paket, daftar izin berbasis asal, hashing definisi, gerbang alat, dan keluaran yang dikutip |
| `server.py` | Fixture `MCPServer` Jalankan dengan `--variant trusted` atau `--variant changed` melalui stdio. Untuk elektif, `loopback_http` menyajikannya di `127.0.0.1` dengan AI Catalog dan Server Card. |
| `client.py` | Panduan tiga proses |
| `server_card.py` | Pengambilan card elektif Beta, validasi, dan perbandingan dengan `server/discover` |
| `server_card_elective.py` | Menjalankan elektif untuk satu varian card |
| `skill_gate.py` | Gerbang sisi host untuk elektif Skills: pemeriksaan manifest, persetujuan yang terikat pada asal, pembacaan terverifikasi secara malas, dan `allowed-tools` pemberian izin |
| `fixtures/skills.json` | Tiga snapshot yang direkam `skills/list` snapshot: tepercaya, dengan file tambahan, dan dengan deskripsi yang diubah |
| `test_discover_vs_trust.py` | 37 pengujian offline |
| `fixtures/` | Daftar valid, daftar tidak valid, daftar dengan namespace yang salah, serta metadata paket lokal dengan `mcp-name` penandanya |
| `schema/` | Skema registri dan Server Card yang dipatok, lisensinya, dan [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) dengan URL, commit, dan hash SHA-256 |

## Verifikasi

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Harapkan 37 pengujian lulus. Anda juga dapat menjalankannya dengan
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Pengujian tidak menggunakan jaringan selain `127.0.0.1` dan tidak memerlukan kredensial, dan fixture
tidak pernah menulis di mana pun. Sebagian besar terhubung ke server dalam proses. Pengujian elektif
menjalankan fixture HTTP pada port loopback yang bebas, dan pengujian skrip terdokumentasi
menjalankan `client.py` dan `server_card_elective.py` sebagai subprocess dengan
peringatan diperlakukan sebagai kesalahan.

| Kelas pengujian | Yang dibuktikan |
| --- | --- |
| `ListingTests` | Daftar valid lolos. Daftar tidak valid gagal pada skema yang dipatok, dan daftar dengan namespace yang salah gagal karena namespace dan kepemilikan. Namespace yang menyerupai, ketidakcocokan paket, penanda npm atau OCI yang salah, rentang versi, dan byte skema yang berubah ditolak. |
| `DiscoveryIsNotPermissionTests` | Alat yang ditemukan tidak dapat dipanggil sampai masuk dalam daftar izin. `readOnlyHint` tidak memberikan persetujuan. Persetujuan mengikuti asal yang dikonfigurasi, bukan `serverInfo`. |
| `ToolPoisoningTests` | Definisi yang tidak berubah lolos. Deskripsi yang berubah, alat baru, atau perubahan yang hanya pada anotasi diblokir sampai seseorang menyetujuinya. Keluaran yang berubah dan teks yang disisipkan tetap menjadi data yang dikutip beserta asalnya. |
| `ServerCardElectiveTests` | Elektif Beta: card yang akurat cocok dengan `server/discover` dan tidak memberikan izin apa pun, card yang menyimpang kalah dibandingkan `server/discover`, card yang tidak valid gagal pada skema, HTTP biasa di luar loopback ditolak, dan entri katalog memerlukan tepat satu dari `url` atau `data`. |
| `DocumentedScriptsTests` | Kedua skrip berjalan dengan `-W error`, tidak menulis apa pun ke stderr, dan mencetak hasil utama. |

Kembali ke [ringkasan lab](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->