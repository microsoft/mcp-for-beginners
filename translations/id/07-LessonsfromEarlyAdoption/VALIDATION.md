# Bukti validasi Modul 07

**Diperiksa:** 2026-12-03. **Cakupan:** sumber berbahasa Inggris dan Python lokal baru
hanya di bawah `07-LessonsfromEarlyAdoption` Ini. Catatan ini tidak mengesahkan
modul lain, salinan terjemahan, server eksternal, atau penerapan produksi.

## Hasil

Server dan klien Python pengganti berjalan menggunakan
`mcp==2.3.0` package. **Sembilan pengujian integrasi berhasil** setelah memulihkan
dependensi langsung yang dipatok ke versi tertentu ke lingkungan baru. Pengujian ini mencakup
subproses stdio nyata dan permintaan modern mentah, bukan SDK tiruan.

Tiga skenario bisnis hanya ilustrasi. Hasil pelanggan yang sebelumnya diklaim
dan jaminan kepatuhan tidak didukung bukti dalam
artikel dan telah dihapus. Hasil pelanggan sebenarnya tetap **BELUM TERVERIFIKASI**.

## Bukti untuk temuan dan penggantian

Tautan sumber asli di bawah dipatok ke baseline yang ditinjau,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`, bukan ke cabang yang terus berubah.

| Temuan | Bukti asli | Penyelesaian dan bukti |
| --- | --- | --- |
| 07-01: Pengguna dan hasil numerik tanpa sumber | [Klaim hasil dukungan](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) menyebut pengurangan biaya 30% dan peningkatan konsistensi 45%; [klaim hasil keuangan](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) menyebut penerapan 40% lebih cepat. Tidak ada studi, atribusi pelanggan, set data, atau metode pengukuran yang menyertai angka-angka tersebut. | **BELUM TERVERIFIKASI**, bukan hasil pengukuran. [README.md](README.md) kini mengidentifikasi skenario rekaan, mempertahankan pelajaran domainnya, dan menjelaskan cara mengukur hasilnya. Tidak ada angka kinerja pengganti yang diklaim. |
| 07-02: Cuplikan Python bukan contoh SDK resmi yang dapat dijalankan | [Impor dan handler asli](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) menggunakan `modelcontextprotocol.create_server`, `ServerConfig`, serta handler aplikasi yang tidak didefinisikan. Di lingkungan SDK resmi yang bersih, `find_spec("modelcontextprotocol")` berhasil `None`; `mcp.server.mcpserver.MCPServer` diimpor. | Diganti dengan [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) dan [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), yang didasarkan pada [contoh registrasi resmi](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), serta pengujian stdio nyata. |
| 07-03: Cuplikan layanan kesehatan dan jaminan kepatuhan tidak memiliki dasar yang dapat dijalankan | [Cuplikan C# asli](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) menggunakan `MCPHostClient`, `EncryptionLevel.Medical`, dan `HIPAACompliantAuthProvider` tanpa implementasi proyek/package, lalu mengklaim kepatuhan HIPAA penuh. | Diganti dengan alat referensi layanan kesehatan sintetis yang telah dijalankan. Kegunaan klinis dan kepatuhan tetap **BELUM TERVERIFIKASI**; tidak ada penilaian klinis atau hukum yang dilakukan. Tidak ada klaim bahwa cuplikan yang dihapus telah dikompilasi. |
| 07-04: Cuplikan keuangan tidak memiliki implementasi yang dapat dijalankan | [Cuplikan Java asli](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) merujuk ke `org.mcp`, `SOCCompliantAccessControl`, dan penyedia khusus aplikasi tanpa kode sumber atau manifes build. | Diganti dengan aritmetika desimal terbatas melalui MCP. Pengujian mencakup hasil yang diketahui, probabilitas nol/dan penuh serta pemulihan, eksposur maksimum, pembulatan setengah sen, dan masukan tidak valid. Kompilasi Java atas cuplikan lama **BELUM TERVERIFIKASI**; tidak ada proyek Java lengkap di modul ini. |
| 07-05: Contoh Playwright dan Azure hasil rekonstruksi bukan implementasi penerbit yang dapat dieksekusi | [Kode browser asli](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) menggunakan `createServer` dari `modelcontextprotocol`; [bagian Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) menyajikan hosting terkelola dan sebuah `mcp.microsoft.com/v1` sumber daya khusus tanpa implementasi. | Diganti dengan tautan sumber penerbit dan batas eksperimen konkret. Sumber [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) mengidentifikasi package sebenarnya. Sumber [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) membedakan alat layanan dari hosting jarak jauh. Tidak satu pun implementasi eksternal dijalankan. |
| 07-06: Petunjuk penyiapan mencantumkan package yang tidak cocok dan panduan host yang sudah usang | [Panduan vendor asli](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) mengarahkan konfigurasi VS Code ke `settings.json`; baris 278, 319, dan 338 menyertakan nama package MarkItDown, Playwright, dan Dev Box versi lama. | [Panduan yang direvisi](microsoft-mcp-servers.md) menautkan ke panduan host terkini dan bukti penerbit yang dipatok versinya. Identitas terdokumentasi yang benar adalah Python `markitdown-mcp`, npm `@playwright/mcp`, dan yang tercantum dalam direktori `@microsoft/devbox-mcp`. Instalasi tetap **BELUM TERVERIFIKASI**; perintah sekali klik tanpa versi yang dipatok dihapus alih-alih diam-diam diganti. |
| 07-07: Perintah Foundry lama bukan panduan untuk layanan saat ini | [Penyiapan Foundry asli](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) memasang implementasi eksperimental berbasis Git. | Pemberitahuan [penerbit](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) secara eksplisit menandai informasi tersebut sudah usang dan mengarahkan pembaca ke pratinjau jarak jauh. Panduan kini mempertahankan pembedaan itu. Ketersediaan pratinjau dan dukungan protokol tetap **BELUM TERVERIFIKASI**. |
| 07-08: Deskripsi server eksternal melebih-lebihkan kompatibilitas dan hasil | [Ikhtisar asli](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) mengklaim dampak di dunia nyata tanpa pengukuran; [anekdot browser](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) mengklaim pengujian yang dibuat berhasil pada percobaan pertama tanpa artefak yang dapat dieksekusi. | Setiap integrasi eksternal kini memiliki batas **BELUM TERVERIFIKASI** eksekusi/yang dinyatakan secara eksplisit. Deskripsi sumber bukan hasil penemuan, sertifikasi keamanan, atau bukti produktivitas terukur. Atribusi blog SQL yang tidak tersedia dan anekdot tanpa dukungan telah dihapus. |

Temuan ini berkaitan dengan dokumentasi dan keterulangan sampel. Catatan ini
tidak memublikasikan informasi kerentanan privat atau mengklaim sebagai
penilaian keamanan menyeluruh.

## Sumber dan pemeriksaan versi

URL spesifikasi [terbaru](https://modelcontextprotocol.io/specification/latest)
dialihkan ke `2026-07-28.md` selama peninjauan ini. Changelog
[berversi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
menjelaskan permintaan stateless, penemuan, metadata hasil, bidang cache, dan
perubahan kode kesalahan yang digunakan oleh pengujian.

Tag SDK Python resmi `v2.3.0` ditemukan melalui API Git reference GitHub
menuju commit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Package yang terpasang melaporkan versi `2.3.0`. Tautan sumber untuk registrasi, prompt,
penemuan, dan adopsi tersedia di [README sampel](samples/python/README.md).
Fixture domain dan rumus adalah kode ajar orisinal.

Deskripsi kapabilitas eksternal diperiksa berdasarkan sumber penerbit berikut:

| Repositori penerbit | Revisi yang ditinjau | Sumber |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Direktori](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) dan [README Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Pemberitahuan penghentian](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Deskripsi Dev Box, SQL, dan Microsoft 365 Agents Toolkit diatribusikan kepada
direktori Microsoft, bukan hasil pemeriksaan implementasinya.
Tidak ada klaim bahwa salah satu dari sepuluh integrasi eksternal telah dijalankan.

## Reproduksi pemeriksaan lokal

Dari akar repositori di PowerShell:

```powershell
python -m venv 07-LessonsfromEarlyAdoption\samples\python\.venv
$python = ".\07-LessonsfromEarlyAdoption\samples\python\.venv\Scripts\python.exe"
& $python -m pip install -r 07-LessonsfromEarlyAdoption\samples\python\requirements-test.txt
& $python -m pip check
& $python -m compileall -q `
  07-LessonsfromEarlyAdoption\samples\python\server.py `
  07-LessonsfromEarlyAdoption\samples\python\client.py `
  07-LessonsfromEarlyAdoption\samples\python\tests
& $python -m pytest 07-LessonsfromEarlyAdoption\samples\python\tests -q
& $python 07-LessonsfromEarlyAdoption\samples\python\client.py
npx --yes markdownlint-cli2 "07-LessonsfromEarlyAdoption/**/*.md"
```

Dalam proses yang tercatat, lingkungan virtual ditempatkan di penyimpanan
artefak sesi, bukan di-commit ke repositori. Perintah menggunakan executable
Python absolut milik lingkungan tersebut; versi dengan jalur relatif di atas
merupakan alur kerja kontributor yang setara.

| Pemeriksaan | Hasil yang diamati |
| --- | --- |
| Runtime | Windows x64, CPython `3.13.17` |
| Pemulihan dependensi baru | Exit 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Exit 0; `No broken requirements found.` |
| Kompilasi Python | Exit 0 |
| Pytest | Exit 0; `9 passed` |
| Klien terdokumentasi | Exit 0; bidang yang diamati di bawah |
| Lint Markdown | Exit 0; CLI `0.24.2`, mesin `0.42.2` |

Bidang klien yang diamati (cuplikan, bukan keluaran lengkap):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Pengujian [integrasi](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) membuktikan:

- Penemuan langsung dari server dengan cache dinonaktifkan, diikuti pemeriksaan
  kapabilitas bertipe, alat, sumber daya, dan prompt.
- Kedua topik dukungan dan penanda tinjauan manusia, fixture layanan kesehatan
  tetap, serta hasil `"12.00"` kerugian yang diharapkan.
- Lima kasus batas keuangan, termasuk batas kerugian nol/dan penuh, eksposur maksimum,
  serta perilaku pembulatan half-up pada setengah sen.
- Kesalahan eksplisit untuk/argumen fixture yang tidak ada dan empat belas nilai keuangan tidak valid,
  termasuk nilai non-finite, negatif, di luar rentang,
  presisi berlebih, tipe salah, notasi ilmiah, dan masukan dengan baris baru di akhir.
- JSON-RPC untuk sumber daya yang tidak ditemukan `-32602`.
- Klien terdokumentasi lengkap sebagai proses terpisah.
- Penemuan dan daftar stdio mentah **tanpa inisialisasi**, bidang hasil yang diwajibkan
  dan cache, metadata identitas server, serta versi yang tidak didukung `-32022`.

Permintaan mentah tidak bergantung pada serialisasi klien tingkat tinggi.
Ini bukan pengujian kesesuaian protokol yang menyeluruh.

## Pemeriksaan CLI Inspector independen

Pada 2026-12-03, CLI Inspector resmi melaporkan versi `2.17.0` dan
berhasil mencantumkan serta memanggil alat server baru dalam **mode** modern.
Checkout sumber hanya-baca diverifikasi pada
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js melaporkan `v26.14.0`. Ini merupakan bukti untuk **CLI yang dibangun dari sumber tersebut,**,
bukan package npm yang dipublikasikan, UI browser, atau audit atas pohon sumber Inspector.

Kedua pemanggilan berakhir dengan kode nol. `tools/list` mengembalikan tiga alat:
`lookup_support_article`, `get_training_case`, dan `estimate_demo_expected_loss`.
Pemanggilan `estimate_demo_expected_loss` mengembalikan `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, dan `formula_version="demo-el-v1"`.

Perintah di bawah menggunakan lingkungan Python yang sama seperti di atas. Atur `$node` ke
executable Node, `$inspector` ke
`clients\cli\build\index.js`build sumber, dan `$artifacts` ke direktori sementara privat yang sudah ada
dan berisi `inspector-client.json` dengan `{}`. Konfigurasi dan status tetap
berada di direktori sementara tersebut, bukan di konfigurasi Inspector milik pengguna lain.

```powershell
$env:XDG_CONFIG_HOME = "$artifacts\inspector-config"
$env:XDG_STATE_HOME = "$artifacts\inspector-state"
$server = (Resolve-Path `
  "07-LessonsfromEarlyAdoption\samples\python\server.py").Path
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/list --output "$artifacts\module07-inspector-tools.json" `
  -- $python $server
$arguments = '{"exposure_usd":"1000.00",' +
  '"default_probability":"0.02","recovery_rate":"0.40"}'
& $node $inspector --protocol-era modern --connect-timeout 15000 `
  --client-config "$artifacts\inspector-client.json" `
  --method tools/call --tool-name estimate_demo_expected_loss `
  --tool-args-json $arguments `
  --output "$artifacts\module07-inspector-loss.json" -- $python $server
```

`--tool-args-json` mempertahankan masukan desimal sebagai string, alih-alih mengandalkan
konversi nilai/. Setiap perintah meluncurkan proses server stdio tersendiri.
Proses yang tercatat menyimpan file JSON hasil lengkap beserta file terkait
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, dan
`module07-inspector-loss.stderr.log` di penyimpanan artefak sesi. Hasil yang diurai
diperiksa untuk memastikan tepat tiga alat dan hasil
kerugian yang diharapkan sintetis yang berhasil, sebesar `"12.00"`.

Ini menambahkan bukti lintas klien hanya untuk server lokal. Ini tidak memverifikasi
integrasi eksternal, HTTP, alur kerja UI, atau kesesuaian protokol penuh.

## Batasan dan validasi berkelanjutan

**BELUM TERVERIFIKASI:** Transport HTTP dan header, otorisasi OAuth jarak jauh,/penerapan cloud,
alur kerja browser, integrasi EHR,/basis data, pemanggilan penyedia,
efektivitas klinis, validitas model risiko, kepatuhan, revisi server eksternal,
eksekusi non-Windows, dan versi runtime selain CPython
`3.13.17`. Tidak satu pun diperlukan atau diuji dalam pengujian fixture lokal.

Dependensi dipatok langsung ke versi, bukan berupa file kunci transitif lengkap.
Ketersediaan package di masa mendatang dan pemulihan bersih berikutnya memerlukan bukti baru.
Lolosnya pemeriksaan ini tidak membuktikan kebaruan atau keamanan di masa mendatang.

Kontrak validasi terdiri atas `requirements-test.txt`, perintah pytest
di atas, dan perintah klien terdokumentasi. Kontrak ini diserahkan kepada
pemilik CI root yang mengoordinasikan; perubahan khusus modul ini tidak mengedit alur kerja root
atau mengklaim bahwa alur kerja tersebut telah dijalankan.

Perubahan berbahasa Inggris yang memerlukan penerjemahan ulang otomatis seperti biasa:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, dan
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Tidak ada file di bawah `translations/` atau `translated_images/` yang diubah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->