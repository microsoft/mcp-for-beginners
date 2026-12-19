# Bukti pengesahan Modul 07

**Disemak:** 2026-12-03. **Skop:** sumber bahasa Inggeris dan Python setempat baharu
sahaja di bawah `07-LessonsfromEarlyAdoption` sahaja. Rekod ini tidak mengesahkan
modul lain, salinan terjemahan, pelayan luaran atau penggunaan produksi.

## Keputusan

Pelayan dan klien Python pengganti berjalan menggunakan
`mcp==2.3.0` rasmi. **Sembilan ujian integrasi lulus** selepas memulihkan
kebergantungan langsung yang dipinkan ke persekitaran baharu. Ujian ini menggunakan
subproses stdio sebenar dan permintaan moden mentah, bukannya SDK olokan.

Tiga senario perniagaan itu bersifat ilustrasi. Hasil pelanggan dan
jaminan pematuhan yang pernah dinyatakan sebelum ini tidak disokong oleh bukti dalam
artikel dan telah dibuang. Hasil sebenar pelanggan kekal **BELUM DISAHKAN**.

## Bukti bagi dapatan dan penggantian

Pautan sumber asal di bawah dipinkan pada garis dasar yang disemak,
`216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`dan bukannya pada cabang yang sentiasa berubah.

| Dapatan | Bukti asal | Penyelesaian dan bukti |
| --- | --- | --- |
| 07-01: Pengguna dan hasil berangka tanpa sumber | [Dakwaan hasil](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L28-L99) menyebut pengurangan kos sebanyak 30% dan peningkatan konsistensi sebanyak 45%; [dakwaan hasil kewangan](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L178-L219) menyebut penggunaan yang 40% lebih pantas. Tiada kajian, atribusi pelanggan, set data atau kaedah pengukuran disertakan bersama angka tersebut. | **BELUM DISAHKAN**, bukan hasil yang diukur. [README.md](README.md) kini mengenal pasti senario rekaan, mengekalkan pengajaran domainnya dan menjelaskan cara hasil boleh diukur. Tiada angka prestasi gantian dinyatakan. |
| 07-02: Petikan Python bukan contoh SDK rasmi yang boleh dijalankan | [Import dan pengendali asal](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L38-L97) menggunakan `modelcontextprotocol.create_server`, `ServerConfig`, serta pengendali aplikasi yang tidak ditakrifkan. Dalam persekitaran SDK rasmi yang bersih, `find_spec("modelcontextprotocol")` berjaya `None`; `mcp.server.mcpserver.MCPServer` diimport. | Digantikan dengan [server.py](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) dan [client.py](../../../07-LessonsfromEarlyAdoption/samples/python/client.py), berdasarkan [contoh pendaftaran rasmi](https://github.com/modelcontextprotocol/python-sdk/blob/2118f14f8a19bc158d8a1cf90af58d85d187f849/docs_src/index/tutorial001.py), serta ujian stdio sebenar. |
| 07-03: Petikan penjagaan kesihatan dan jaminan pematuhan tidak mempunyai asas yang boleh dijalankan | [Petikan C asal# asal](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L112-L176) menggunakan `MCPHostClient`, `EncryptionLevel.Medical`, dan `HIPAACompliantAuthProvider` tanpa pelaksanaan projek pakej, kemudian mendakwa pematuhan HIPAA sepenuhnya./Digantikan dengan alat rujukan penjagaan kesihatan sintetik yang telah dijalankan. Kegunaan klinikal dan pematuhan kekal | Digantikan dengan alat rujukan penjagaan kesihatan sintetik yang telah dijalankan. Kegunaan klinikal dan pematuhan kekal **BELUM DISAHKAN**; tiada penilaian klinikal atau undang-undang dijalankan. Tiada dakwaan dibuat bahawa petikan yang dibuang itu telah dikompil. |
| 07-04: Petikan kewangan tidak mempunyai pelaksanaan yang boleh dijalankan | [Petikan Java asal](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L186-L217) merujuk kepada `org.mcp`, `SOCCompliantAccessControl`, dan pembekal khusus aplikasi tanpa sumber atau manifes binaan. | Digantikan dengan aritmetik perpuluhan terhad melalui MCP. Ujian merangkumi hasil yang diketahui, kebarangkalian sifar/dan penuh serta pemulihan, pendedahan maksimum, pembundaran setengah sen dan input tidak sah. Pengkompilan Java bagi petikan lama **BELUM DISAHKAN**; tiada projek Java lengkap dalam modul ini. |
| 07-05: Contoh Playwright dan Azure yang dibina semula bukan pelaksanaan penerbit yang boleh dijalankan | [Kod pelayar asal](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L236-L270) menggunakan `createServer` daripada `modelcontextprotocol`; [bahagian Azure](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/README.md#L280-L328) menyediakan pengehosan terurus dan `mcp.microsoft.com/v1` sumber tersuai tanpa pelaksanaan. | Digantikan dengan pautan sumber penerbit dan sempadan eksperimen yang konkrit. Sumber [Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) mengenal pasti pakej sebenarnya. Sumber [Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) membezakan alat perkhidmatan daripada pengehosan jauh. Kedua-dua pelaksanaan luaran tidak dijalankan. |
| 07-06: Arahan persediaan merangkumi pakej yang tidak sepadan dan panduan hos yang lapuk | [Panduan vendor asal](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L140-L146) mengarahkan konfigurasi VS Code kepada `settings.json`; baris 278, 319 dan 338 menyertakan nama pakej MarkItDown, Playwright dan Dev Box yang lama. | [Panduan yang disemak](microsoft-mcp-servers.md) memautkan panduan hos semasa dan bukti penerbit yang dipinkan. Identiti yang didokumenkan dengan betul ialah Python `markitdown-mcp`, npm `@playwright/mcp`dan yang disenaraikan dalam direktori `@microsoft/devbox-mcp`. Pemasangan kekal **BELUM DISAHKAN**; arahan satu klik yang tidak dipinkan dibuang dan bukannya digantikan secara senyap. |
| 07-07: Perintah Foundry lama bukan panduan perkhidmatan semasa | [Persediaan Foundry asal](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L348-L380) memasang pelaksanaan berasaskan Git yang bersifat percubaan. | Notis [penerbit](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) secara jelas menandakan maklumat itu sebagai lapuk dan mengarahkan pembaca kepada pratonton jauh. Panduan kini mengekalkan perbezaan itu. Ketersediaan pratonton dan sokongan protokol kekal **BELUM DISAHKAN**. |
| 07-08: Huraian pelayan luaran melebih-lebihkan keserasian dan hasil | [Gambaran keseluruhan asal](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L1-L20) mendakwa impak dunia sebenar tanpa pengukuran; [anekdot pelayar](https://github.com/microsoft/mcp-for-beginners/blob/216c2875c2d0a25e51d9d7e7b8b3ad262d34559b/07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md#L321-L333) mendakwa ujian yang dijana lulus pada percubaan pertamanya tanpa artifak boleh laksana. | Setiap integrasi luaran kini mempunyai sempadan pelaksanaan protokol yang jelas, iaitu **BELUM DISAHKAN** protokol/Huraian sumber bukan hasil penemuan, pensijilan keselamatan atau bukti produktiviti yang diukur. Atribusi blog SQL yang tidak tersedia dan anekdot tanpa sokongan telah dibuang. |

Ini ialah dapatan dokumentasi dan kebolehulangan sampel. Rekod ini
tidak menerbitkan maklumat kerentanan peribadi atau mendakwa penilaian keselamatan yang menyeluruh.
penilaian keselamatan.

## Sumber dan semakan versi

URL [spesifikasi terkini](https://modelcontextprotocol.io/specification/latest)
menghala semula ke `2026-07-28.md` semasa semakan ini. Log perubahan berversi
[log perubahan berversi](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
mentakrifkan permintaan tanpa keadaan, penemuan, metadata hasil, medan cache dan
perubahan kod ralat yang digunakan oleh ujian.

Tag SDK Python rasmi `v2.3.0` diselesaikan melalui API Git Reference GitHub
kepada komit `2118f14f8a19bc158d8a1cf90af58d85d187f849`.
Pakej yang dipasang melaporkan versi `2.3.0`. Pautan sumber pendaftaran, gesaan,
penemuan dan penggunaan terdapat dalam [README sampel](samples/python/README.md).
Lekapan domain dan formula ialah kod pengajaran asal.

Huraian keupayaan luaran disemak berdasarkan sumber penerbit berikut:

| Repositori penerbit | Semakan yang disemak | Sumber |
| --- | --- | --- |
| `MicrosoftDocs/mcp` | `f0a9478a954c9b3a7c6525a5183466902ca60731` | [README.md](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md) |
| `microsoft/mcp` | `8806958dde090bd85d11f4a27c3bb5f2bed37db6` | [Direktori](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md) dan [README Azure](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md) |
| `github/github-mcp-server` | `9b7b2007fe2062f6ecc4e39b25404eac60f5f5da` | [README.md](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md) |
| `microsoft/azure-devops-mcp` | `cc9970b50cb57b10be9d9424480433ba72529594` | [README.md](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md) |
| `microsoft/markitdown` | `71e81487f3ee23ac68026153e58ee102cc9d1ab7` | [README MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md) |
| `microsoft/playwright-mcp` | `1c3292069e5e04b6f206734eaa64464c6fc10cea` | [README.md](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md) |
| `microsoft-foundry/mcp-foundry` | `93bc2600ad0e65f6aac4de319347236be8bed580` | [Notis penamatan](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md) |
| `nlweb-ai/NLWeb` | `b423f15d9aeaa023ce75993ac9deed2354597043` | [README.md](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md) |

Huraian Dev Box, SQL dan Microsoft 365 Agents Toolkit dikaitkan dengan
direktori Microsoft, bukannya pemeriksaan terhadap pelaksanaannya.
Tiada dakwaan dibuat bahawa mana-mana daripada sepuluh integrasi luaran telah dijalankan.

## Menghasilkan semula semakan setempat

Daripada akar repositori dalam PowerShell:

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

Dalam larian yang direkodkan, persekitaran maya diletakkan dalam storan artifak sesi
dan bukannya dikomitkan ke repositori. Perintah menggunakan boleh laksana Python mutlak
persekitaran itu; versi laluan relatif di atas ialah
aliran kerja penyumbang yang setara.

| Semakan | Hasil yang diperhatikan |
| --- | --- |
| Masa jalan | Windows x64, CPython `3.13.17` |
| Pemulihan kebergantungan baharu | Keluar 0; `mcp==2.3.0`, `pytest==9.2.0` |
| `pip check` | Keluar 0; `No broken requirements found.` |
| Pengkompilan Python | Keluar 0 |
| Pytest | Keluar 0; `9 passed` |
| Klien yang didokumenkan | Keluar 0; medan yang diperhatikan di bawah |
| Lint Markdown | Keluar 0; CLI `0.24.2`, enjin `0.42.2` |

Medan klien yang diperhatikan (petikan, bukan output lengkap):

```json
{
  "protocol_version": "2026-07-28",
  "supported_versions": ["2026-07-28"],
  "support": {"article_id": "KB-DEMO-001", "synthetic": true},
  "healthcare": {"case_id": "DEMO-001", "synthetic": true},
  "finance": {"expected_loss_usd": "12.00", "formula_version": "demo-el-v1"}
}
```

Ujian [integrasi](../../../07-LessonsfromEarlyAdoption/samples/python/tests/test_scenarios.py) mengesahkan:

- Penemuan sebenar daripada pelayan dengan cache dilumpuhkan, diikuti pemeriksaan keupayaan bertip, alat, sumber dan gesaan.
  Pemeriksaan keupayaan bertip, alat, sumber dan gesaan.
- Kedua-dua topik sokongan dan penanda semakan manusia, lekapan penjagaan kesihatan tetap,
  serta hasil `"12.00"` kerugian jangkaan.
- Lima kes sempadan kewangan, termasuk sifar/dan had kerugian penuh, maksimum
  pendedahan dan tingkah laku pembundaran separuh ke atas pada setengah sen.
- Ralat jelas untuk/argumen lekapan yang tiada dan empat belas nilai kewangan tidak sah, termasuk nilai bukan terhingga, negatif, di luar julat,
  ketepatan berlebihan, jenis yang salah, notasi saintifik dan input
  dengan baris baharu di hujung.
- JSON-RPC sumber yang tiada `-32602`.
- Klien lengkap yang didokumenkan sebagai proses berasingan.
- Penemuan dan penyenaraian stdio mentah **tanpa pemulaan**, medan hasil yang diperlukan
  serta cache, metadata identiti pelayan dan versi yang tidak disokong `-32022`.

Permintaan mentah tidak bergantung pada pensirian klien peringkat tinggi.
Ini bukan ujian pematuhan protokol yang menyeluruh.

## Semakan CLI Inspector bebas

Pada 2026-12-03, CLI Inspector rasmi melaporkan versi `2.17.0` dan
berjaya menyenaraikan dan memanggil alat pelayan baharu dalam **moden** mod.
Daftar keluar sumber baca sahaja telah disahkan pada
[`2069a1a4d8c777360621f4c90c04017012bd5fae`](https://github.com/modelcontextprotocol/inspector/tree/2069a1a4d8c777360621f4c90c04017012bd5fae).
Node.js melaporkan `v26.14.0`. Ini ialah bukti bagi **CLI yang dibina daripada sumber**,
dan bukannya pakej npm yang diterbitkan, UI pelayar atau audit pepohon Inspector.

Kedua-dua pemanggilan keluar dengan kod sifar. `tools/list` mengembalikan tiga alat:
`lookup_support_article`, `get_training_case`, dan `estimate_demo_expected_loss`.
Pemanggilan `estimate_demo_expected_loss` mengembalikan `isError=false`,
`expected_loss_usd="12.00"`, `synthetic=true`, dan `formula_version="demo-el-v1"`.

Perintah di bawah menggunakan persekitaran Python yang sama seperti di atas. Tetapkan `$node` kepada
boleh laksana Node, `$inspector` kepada
`clients\cli\build\index.js`binaan sumber, dan `$artifacts` kepada direktori calar peribadi sedia ada
yang mengandungi `inspector-client.json` dengan `{}`. Konfigurasi dan keadaan kekal
dalam direktori calar itu, bukannya dalam konfigurasi Inspector pengguna lain.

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

`--tool-args-json` mengekalkan input perpuluhan sebagai rentetan dan bukannya bergantung pada
kekunci/pemaksaan nilai. Setiap perintah melancarkan proses pelayan stdio tersendiri.
Larian yang direkodkan menyimpan fail JSON hasil lengkap berserta yang sepadan
`module07-inspector-tools.stdout.log`, `module07-inspector-tools.stderr.log`,
`module07-inspector-loss.stdout.log`, dan
`module07-inspector-loss.stderr.log` dalam storan artifak sesi. Hasil
yang dihuraikan disemak untuk memastikan tepat tiga alat dan hasil kerugian jangkaan sintetik yang berjaya, iaitu
Hasil kerugian jangkaan sintetik sebanyak `"12.00"`.

Ini menambah bukti merentas klien untuk pelayan setempat sahaja. Ia tidak mengesahkan
integrasi luaran, HTTP, aliran kerja UI atau pematuhan protokol penuh.

## Had dan pengesahan berterusan

**BELUM DISAHKAN:** Pengangkutan dan pengepala HTTP,/kebenaran OAuth jauh, penggunaan awan
dan aliran kerja pelayar, integrasi EHR/pangkalan data, panggilan pembekal,
keberkesanan klinikal, kesahan model risiko, pematuhan, semakan luaran pelayan,
pelaksanaan bukan Windows dan versi masa jalan selain CPython
`3.13.17`. Tiada perkara ini diperlukan atau diuji dalam ujian lekapan setempat.

Kebergantungan dipinkan mengikut versi langsung, bukannya fail kunci transitif yang lengkap.
Ketersediaan pakej pada masa hadapan dan pemulihan bersih pada masa hadapan memerlukan bukti baharu.
Lulus semakan ini tidak membuktikan kesegaran atau keselamatan pada masa hadapan.

Kontrak pengesahan terdiri daripada `requirements-test.txt`, arahan pytest
di atas dan arahan klien yang didokumenkan. Kontrak ini diserahkan kepada pemilik CI akar yang menyelaras; perubahan modul sahaja ini tidak mengedit aliran kerja akar
atau mendakwa bahawa aliran kerja tersebut telah dijalankan.
atau mendakwa bahawa aliran kerja tersebut telah dijalankan.

Perubahan bahasa Inggeris yang memerlukan penterjemahan semula automatik biasa:
`07-LessonsfromEarlyAdoption/README.md`,
`07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`,
`07-LessonsfromEarlyAdoption/VALIDATION.md`, dan
`07-LessonsfromEarlyAdoption/samples/python/README.md`.
Tiada fail di bawah `translations/` atau `translated_images/` telah diubah.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->