# Panggil model secara langsung

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, dan
`azure-identity` **1.27.1**, yang dipinkan dalam [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Penyedia model membekalkan perkhidmatan yang menjana respons model.
Responses API ialah antara muka penyedia yang digunakan di sini untuk meminta penjanaan.

## Objektif pembelajaran

- Pilih parameter penjanaan untuk pengekstrakan, penerangan dan sumbang saran.
- Hadkan saiz input, saiz output, kependaman dan kos.
- Bersepadu secara langsung dengan penyedia dan bukannya MCP Sampling yang telah dinyahgunakan.
- Bezakan matlamat kebolehulangan daripada jaminan yang tidak diberikan oleh perkhidmatan model.
- Pastikan kelulusan manusia dan kelayakan penyedia tidak disertakan dalam input model yang tidak dipercayai.

## Seni bina

Pelayan [penjanaan](../../../../05-AdvancedTopics/samples/generation_server.py) mendedahkan satu `generate`
alat melalui MCP SDK rasmi. Alat ini memanggil
deployment model Microsoft Foundry yang dikonfigurasikan melalui Responses API yang serasi dengan OpenAI. MCP mengangkut
permintaan dan hasil alat; MCP tidak memilih atau menjalankan model.

| Tugas | Usaha penaakulan | Token output maksimum |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Ini ialah pratetap aplikasi, bukannya medan MCP atau parameter model yang
disokong secara universal. Contoh ini menggunakan usaha penaakulan GPT-5 melalui Responses API;
pilih deployment yang menyokong kedua-duanya. Usaha yang lebih tinggi boleh meningkatkan kependaman dan
penggunaan token penaakulan. Had `max_output_tokens` merangkumi penaakulan dan
output yang kelihatan, jadi respons mungkin tidak lengkap jika bajet terlalu kecil.
Parameter yang tidak disokong mesti gagal dengan jelas; jangan cuba semula secara senyap menggunakan
model lain atau membuang kawalan.

Usaha penaakulan mengawal sejauh mana model membuat penaakulan; ia bukan
kawalan rawak dan **tidak menjamin output deterministik**. Versi penyedia
perubahan, infrastruktur dan operasi tidak deterministik boleh mengubah respons.
Pinkan versi deployment jika disokong, rekodkan input penilaian dan pengecam penyedia,
serta bandingkan metrik kualiti dan bukannya menjanjikan
penghasilan semula yang serupa bait demi bait.

## Jalankan dengan deployment anda

Memanggil model yang dikonfigurasikan boleh dikenakan caj; gunakan deployment yang dibenarkan
dan tetapkan bajet.

Daripada `05-AdvancedTopics`, pasang kebergantungan yang dipinkan, log masuk dengan
`az login`, dan tetapkan titik akhir serta **nama deployment sebenar anda**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Titik akhir mesti menggunakan HTTPS dan berakhir dengan `/openai/v1/`. `DefaultAzureCredential`
mendapatkan token untuk perkhidmatan Foundry; tiada kunci API atau token akses pengguna
diletakkan dalam argumen alat. Berikan hanya peranan yang diperlukan untuk pemanggilan model.
Jalankan proses stdio ini daripada hos MCP, atau konfigurasikan hos untuk melancarkannya.
Jangan hantar gesaan bebas yang mengandungi kelayakan atau data peribadi.

Pelayan mengesahkan panjang input dan enum tugas, menghantar deployment yang dinyatakan secara jelas serta pratetap yang dihadkan, dan menolak respons penyedia yang tidak lengkap atau kosong.
Respons penyedia yang tidak lengkap atau kosong ditolak. Kegagalan penyedia menjadi kegagalan alat MCP dan bukannya jawapan yang direka-reka.
Semak dasar ralat dan percubaan semula sebelum menambah percubaan semula automatik pada
operasi berbayar.
operasi berbayar.

## Uji tanpa akses awan

```powershell
python -m pytest tests\test_providers.py -q
```

Ujian menggunakan penyedia olok-olok dan mengesahkan parameter permintaan SDK sebenar,
pengendalian respons tidak lengkap dan penyebaran ralat. Ujian ini tidak menguji penjanaan Foundry secara langsung,
yang memerlukan deployment dan kelayakan yang dikonfigurasikan.
Ujian olok-olok tidak membuktikan ketersediaan serantau, sokongan model atau
kebenaran akses langsung.

## Kawalan manusia

Tetapan penjanaan bukan persetujuan, dan panggilan model bukan percuma. Asingkan tiga
perkara ini:

| Perkara | Tempat ia diajar |
| --- | --- |
| **Kos**: hadkan token, kependaman, keserentakan dan perbelanjaan penyedia | [Penskalaan: had kos penyedia](../mcp-scaling/README.md) dan pratetap di atas |
| **Persetujuan**: luluskan sebelum alat menghantar mesej, membelanjakan wang atau mengubah data | [Amalan keselamatan: nilai permintaan alat](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Input tiada**: pelayan memerlukan nilai tidak sensitif daripada pengguna | [permintaan berbilang pusingan 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Gunakan 3.18 hanya untuk mendapatkan input yang tiada. Pelayan memulangkan
`resultType: "input_required"` bersama permintaan elisitasi, dan klien
mencuba semula panggilan asal dengan jawapan pengguna. Jawapan itu ialah input, bukannya
kelulusan untuk membelanjakan wang, dan ia bukan MCP Sampling: pelajaran ini memanggil
penyedia model itu sendiri.
Gunakan stderr atau OpenTelemetry untuk log operasi; jika mengekalkan log
protokol, patuhi tetapan pemanggil bagi setiap permintaan
`io.modelcontextprotocol/logLevel` dan jangan keluarkan log protokol tanpanya.

## Latihan

Tambahkan pratetap ringkasan yang diuji dengan bajet output yang lebih kecil. Nilai
pratetap itu menggunakan input yang sama seperti `explain`, ukur kependaman dan kualiti jawapan, serta
rekodkan versi deployment. Terangkan sebab perubahan usaha penaakulan bukan
jaminan ketepatan atau determinisme.

## Nota legasi

MCP Sampling telah dinyahgunakan dalam `2026-07-28`; pelaksanaan baharu sepatutnya memanggil
API penyedia secara langsung. Semasa penyelenggaraan keserasian, permintaan sampling
menggunakan MRTR dan bukannya panggilan `sampling/createMessage` tanpa diminta. Jangan tambahkan keupayaan
sampling pada contoh ini.

## Semak dan rumuskan

Adakah menetapkan usaha penaakulan kepada `none` menjamin jawapan yang sama setiap kali?
Tidak. Deployment dan penyedia masih boleh menghasilkan variasi. MCP membawa
permintaan alat; penyedia yang dikonfigurasikan melakukan penjanaan dan mesti menguatkuasakan
kawalan akses dan kosnya sendiri.

## Rujukan

- [Ciri yang dinyahgunakan](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Titik akhir Foundry yang serasi dengan OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Apa seterusnya

**Sebelumnya:** [penghalaan](../mcp-routing/README.md) ·
**Seterusnya:** [penskalaan](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->