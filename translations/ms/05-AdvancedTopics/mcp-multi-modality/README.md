# Pulangkan kandungan MCP multimodal

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0**, dipinkan dalam
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md),
kemudian sediakan [persekitaran ujian setempat](../README.md#run-and-validate).
Kandungan multimodal menggabungkan format seperti teks, imej dan audio.
Jenis MIME mengenal pasti format kandungan, seperti `image/png`.
Pemalsuan permintaan sisi pelayan (SSRF) menyebabkan pelayan mengambil
destinasi rangkaian yang tidak dimaksudkan.
Modulasi kod denyut (PCM) mewakili bunyi sebagai siri sampel digital.

## Objektif pembelajaran

- Bezakan pengangkutan imej/dan audio daripada analisis atau penjanaan oleh model.
- Pulangkan berbilang blok kandungan bertip daripada satu alat.
- Kekalkan jenis MIME serta sahkan saiz dan asal usul muatan.
- Reka alternatif teks yang boleh diakses untuk output bukan teks.

## Jalankan contoh

Alat `media_preview` dalam [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
memulangkan objek sebenar `CallToolResult` yang mengandungi teks, PNG berkod base64 dan
WAV PCM pendek. SDK mensirikan `mimeType` serta medan
`resultType: "complete"` yang diperlukan.

Media ini secara jelas **sintetik**: imej satu piksel dan 0.1 saat
senyap. Ini bukan dakwaan tentang pemahaman imej, pengecaman pertuturan atau
penjanaan langsung oleh penyedia. Teks yang disertakan menerangkan dengan tepat perkara yang dipulangkan.

Daripada `05-AdvancedTopics`, jalankan:

```powershell
python -m pytest tests\test_advanced.py -q
```

Klien SDK rasmi memanggil alat; ujian menyahkod imej dan WAV yang dipulangkan
serta menyemak tandatangan PNG dan membaca bilangan bingkai audio. Untuk meneroka
pelayan secara interaktif, konfigurasikan hos MCP anda untuk melancarkan
`samples\advanced_server.py` dengan persekitaran Python yang sama.
Jangkakan ringkasan lulus/gagal pytest; ujian yang lulus mengesahkan muatan
fixture ini, bukannya kefahaman model terhadapnya. Jika `mcp` tidak dapat diimport,
aktifkan persekitaran dalam [persediaan modul](../README.md#run-and-validate).

## Batas analisis dan penjanaan

Blok kandungan MCP mengangkut data bertip. Penyedia masih perlu melakukan analisis
imej, transkripsi atau sintesis. Gunakan penggunaan terkonfigurasi yang
menyokong modaliti tersebut serta API yang didokumenkan. Jangan anggap bahawa mana-mana model chat atau
Responses menyokong penjanaan audio atau imej.

Pelajaran [penyedia langsung](../mcp-sampling/README.md) menunjukkan pengasingan kelayakan
dan suntikan penyedia dengan alat penjanaan teks yang telah diuji. Gunakan
batas tersebut semasa menambah penyedia media: uji bentuk permintaan yang tepat,
model/keupayaan penggunaan, penukaran respons dan laluan ralat. Contoh setempat
tidak menguji analisis dan penjanaan imej atau audio secara langsung; perkara tersebut
memerlukan penyedia yang dikonfigurasikan.

## Keselamatan dan kebolehgunaan

Benarkan jenis MIME yang disokong sahaja dan nyahkod serta/sahkan muatan sebelum pemprosesan.
Tetapkan had untuk saiz berkod, dimensi yang dinyahkod, tempoh audio dan kos
penyedia. Jangan muatkan laluan sewenang-wenangnya atau ikuti URL media yang dibekalkan model tanpa
kebenaran dan kawalan SSRF. Imbas atau asingkan codec yang tidak dipercayai seperti yang diperlukan
oleh penggunaan anda.

Anggap teks terbenam dan pertuturan yang ditranskripsikan sebagai input yang tidak dipercayai. Kandungan tersebut boleh membawa
arahan, tetapi arahan itu tidak mengatasi dasar aplikasi.
Jangan masukkan media sensitif dalam log dan dapatkan persetujuan sebelum menghantarnya kepada
penyedia luaran. Pulangkan alternatif teks yang bermakna dan kekalkan atribusi sumber
serta cap masa jika berkenaan.

## Latihan

Gantikan imej sintetik dengan fail fixture setempat yang dibenarkan. Tambahkan had saiz
dan ujian untuk muatan serta jenis MIME yang tidak sah. Kemudian reka alat transkripsi yang
disokong penyedia dengan keperluan pengekalan data dan kelulusan yang jelas;
jangan tandakannya sebagai disahkan sehingga anda menguji API langsung.

## Semak dan imbas kembali

Adakah penerimaan blok kandungan PNG bermakna model telah mentafsir imej itu? Tidak.
MCP mengangkut kandungan bertip; model atau penyedia yang berasingan melakukan
analisis. Fixture ini mengandungi satu piksel sintetik, senyap dan alternatif teks
yang menerangkannya.

## Seterusnya

**Sebelumnya:** [penyepaduan](../mcp-integration/README.md) ·
**Seterusnya:** [konteks eksplisit](../mcp-root-contexts/README.md).
Untuk mengulang kaji tentang kebenaran, rujuk semula [pelajaran OAuth Peringkat 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->