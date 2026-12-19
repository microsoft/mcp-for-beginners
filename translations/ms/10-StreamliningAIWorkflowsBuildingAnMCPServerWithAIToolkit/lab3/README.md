# Bengkel 3: Bina dan nyahpepijat pelayan cuaca

Terbitkan alat cuaca bertip, sumber dan gesaan dengan MCP SDK **2.3.0**,
kemudian periksa tingkah lakunya melalui stdio dan Streamable HTTP.
Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Tahap:** Pertengahan. **Masa:** 45–90 minit, tidak termasuk persediaan, muat turun,
dan penyediaan awan.

## Objektif pembelajaran

- Isytiharkan kekangan input dan output alat berstruktur.
- Bezakan ralat pelaksanaan alat daripada ralat protokol JSON-RPC.
- Dedahkan sumber dan gesaan selain alat.
- Nyahpepijat pelayan protokol semasa tanpa jabat tangan legasi.
- Sambungkan hos desktop yang serasi tanpa mengandaikan fail Toolkit yang dijana.

## Prasyarat

Lengkapkan [Bengkel 2](../lab2/README.md). Gunakan CPython **3.13.17**, pilihan
debugpy **1.8.22**, dan Inspector pilihan **2.18.0** dengan Node.js **26.14.0 LTS**.
Semua arahan pemasangan dan/pelaksanaan terdapat dalam [README sampel cuaca](code/weather_mcp/README.md).

## Periksa pelayan

MCP **alat** melaksanakan operasi, **sumber** membekalkan data yang dikenal pasti oleh
URI, dan **gesaan** ialah templat mesej boleh guna semula. Skema menerangkan
medan dan kekangan yang boleh diperiksa oleh klien sebelum memanggil alat.

Buka [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` ialah kelas pelayan aras tinggi dalam SDK 2.x; ia menggantikan
`FastMCP` nama dalam versi 1.x. Fungsi `get_weather` ini menerima lokasi yang tidak kosong dan mempunyai had
serta memulangkan model `Weather` Pydantic. SDK menjana skema input dan output serta menghasilkan
skema output dan menghasilkan `structuredContent`.

Alat ini memulangkan data pengajaran deterministik, bukannya ramalan cuaca rawak.
Medan `source` ini menyatakan bahawa hasilnya bukan cuaca langsung. Lokasi kosong atau yang hanya mengandungi ruang kosong
menyebabkan ralat; ralat tidak dipulangkan sebagai rentetan yang berjaya.

Sumber `weather://guide` mendokumenkan batasan ini. Gesaan `weather_report`
meminta model mendedahkannya. Senaraikan dan panggil ketiga-tiga jenis keupayaan
dengan Inspector; jangan kelirukan templat gesaan dengan arahan untuk menjalankan
alat secara automatik.

## Jalankan dan sambungkan

Ikuti [persediaan sampel](code/weather_mcp/README.md#install-and-run).
Titik masuk menyokong `stdio`, `http`, dan alias `streamable-http` tersebut.
HTTP mendengar pada `http://127.0.0.1:3001/mcp`, dengan pemeriksaan Host/dan Origin yang jelas,
respons JSON dan permintaan tanpa keadaan.

Dalam Toolkit Agent Builder yang menggunakan protokol semasa, tambahkan titik akhir ini sebagai pelayan MCP Streamable HTTP tersuai
dan pilih penggunaan model yang tersedia. Tanya:
`What does the Seattle weather fixture say, and is it a live forecast?`
Pastikan jawapan menyatakan bahawa data itu sintetik.

Jika anda tidak mempunyai penggunaan yang diluluskan, langkau Agent Builder dan gunakan
Inspector atau ujian automatik di bawah. Sampel ini tidak menyediakan profil
pelancaran Agent Builder automatik.

## Nyahpepijat dan sahkan

Gunakan [persediaan sumber dan arahan CLI Inspector](../inspector/README.md).
Temui pelayan, senaraikan alat,/sumber/dan gesaan, panggil `get_weather`alat itu, baca
`weather://guide`sumber itu, dan dapatkan `weather_report` gesaan dengan argumen lokasi.
Periksa kandungan alat berstruktur dan petunjuk cache yang tersedia. CLI Inspector
mungkin tidak menyertakan kandungan sampul wayar `resultType: "complete"`.
Bagi Seattle, jangkakan `temperature_c` 21, `condition` `Sunny`dan `source`
yang mengenal pasti hasil itu sebagai data contoh pengajaran. Nilai yang sama bukan
ramalan untuk mana-mana bandar.

Arahan [nyahpepijat sampel](code/weather_mcp/README.md#debug-and-test)
memulakan debugpy hanya pada gelung balik. Tetapkan titik henti dalam `get_weather`dan sambungkan
VS Code, kemudian panggilnya daripada klien anda. Proses penyahpepijat yang bermula bukan
bukti bahawa hos visual telah bersambung.

Daripada persekitaran pengesahan akar modul, jalankan:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Ini ialah laluan SDK sebenar, bukan sekadar panggilan kepada fungsi Python. Ujian meliputi
metadata semasa dan pengepala penghalaan, sumber/gesaan, input tidak sah,
ralat sumber tiada `-32602`, dan permintaan HTTP bebas tanpa
pemulaan atau ID sesi.

## Semak dan selesaikan masalah

Mengapa dedahkan alat dan sumber sekali gus? Alat memulangkan pemerhatian berstruktur
untuk sesuatu lokasi; sumber menerangkan cara mentafsirkannya. Gesaan
ialah templat dan tidak memanggil alat dengan sendirinya. Lokasi kosong ialah
ralat, bukannya ramalan.

Jika port HTTP sedang digunakan atau Inspector tidak dapat bersambung, hentikan pendengar yang lain
dan semak URL serta pengangkutan dalam
[panduan penyelesaian masalah sampel](code/weather_mcp/README.md#troubleshooting).

Anda telah meneroka ketiga-tiga jenis keupayaan dan batasannya. Kembali ke
[pelajaran sebelumnya: Bengkel 2](../lab2/README.md), atau teruskan ke
[Bengkel 4: Automatikkan aliran kerja pembangunan](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->