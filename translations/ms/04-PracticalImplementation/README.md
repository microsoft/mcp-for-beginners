# Pelaksanaan praktikal

[![Bina, uji dan gunakan aplikasi MCP](../../../translated_images/ms/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Gunakan sumber berversi di bawah apabila video menunjukkan sintaks SDK yang lebih lama.

Bab ini mengubah konsep MCP menjadi alat, sumber, gesaan dan
klien yang berfungsi. Mulakan dengan contoh setempat, uji tingkah laku protokolnya, kemudian
pertimbangkan kawalan tambahan yang diperlukan untuk penggunaan jarak jauh.

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran masa latihan:** 60–120 minit,
tidak termasuk persediaan, muat turun dan penyediaan sumber awan.

## Sebelum bermula

Selesaikan pelajaran [pengujian](../03-GettingStarted/08-testing/README.md) dan
[penggunaan](../03-GettingStarted/09-deployment/README.md) terlebih dahulu.
Anda sepatutnya boleh menjalankan pelayan setempat, menggunakan klien untuk memanggil alat dan
menerangkan sebab akses jarak jauh memerlukan pengesahan dan kebenaran. Pilih
satu bahasa yang boleh anda baca; anda tidak perlu memasang setiap persekitaran masa jalan.

SDK **SDK** (kit pembangunan perisian) ialah set pustaka untuk membina
perisian. **stdio** (input standard/output) membolehkan klien bertukar-tukar mesej
dengan proses yang dimulakannya. Cache **cache** menyimpan hasil untuk kemungkinan penggunaan semula;
metadata cache memberitahu klien sama ada dan berapa lama hasil itu boleh digunakan semula. Gerbang
**gerbang** berada di antara klien dengan pelayan dan boleh menyemak atau menghala permintaan
rangkaian.

## Objektif pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Melaksanakan ciri MCP menggunakan SDK rasmi.
- Menyahpepijat dan menguji interaksi klien-pelayan sebenar.
- Membina alat, sumber dan gesaan yang boleh digunakan semula.
- Mereka bentuk aliran kerja yang menggabungkan beberapa alat.
- Menerangkan penomboran halaman, pengendalian kegagalan dan batas penggunaan jarak jauh.

## Latihan: pilih satu contoh

1. Pilih satu baris dan ikuti arahan persediaan serta pengujiannya. Python ialah
   permulaan yang baik jika anda mahu melihat pelayan dan klien bersama-sama.
2. Cari satu alat berdaftar dan jejaki inputnya melalui panggilan klien
   dan hasilnya. Kemudian cari sumber atau gesaan, jika contoh itu menyediakannya.
3. Jalankan semakan input tidak sah dalam ujian contoh itu. Kenal pasti sama ada
   kegagalan itu ralat pengesahan, ralat alat atau masalah sambungan.
4. Kembali ke sini untuk latihan dan semakan pengetahuan di bawah.

README contoh menggunakan arahan PowerShell; jalankannya dari direktori yang dinyatakan.
Persediaan dan kebergantungan berbeza mengikut bahasa.

| Contoh | Sasaran SDK | Sasaran masa jalan | Fokus |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | SDK .NET `10.0.404` | Pelayan HTTP dan pengaturan tempatan Aspire |
| [Java](samples/java/containerapp/README.md) | SDK Java `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Integrasi Spring dan sempadan penyedia |
| [JavaScript](samples/javascript/README.md) | Pelayan modular/klien `2.4.0` | Node.js `26.14.0` | Alat pelengkapan, templat sumber, peristiwa |
| [TypeScript](samples/typescript/README.md) | Pelayan modular/klien `2.4.0` | Node.js `26.14.0` | Padanan bertip dan ujian protokol bersama |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Alat, sumber, gesaan, klien lengkap |
| [Penomboran halaman](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Halaman katalog terhad dan kursor yang disahkan |
| [Penyimpanan cache](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | `ttlMs` dan `cacheScope` petunjuk, mod cache, stor kongsi |

Ini ialah sasaran pengesahan, bukannya jaminan bahawa setiap hos atau
perkhidmatan luaran menyokong semakan ini. Keluaran SDK dan semakan protokol ialah
nombor versi yang berbeza. Ikuti persediaan dan bukti setiap contoh.

Alat pelengkapan Node dan Python menggunakan `demo-model` serta respons simulasi.
Alat tersebut tidak memanggil penyedia atau membuktikan kualiti, kependaman atau penggunaan token
model sebenar. Ujian menyuntik sempadan penyedia apabila berkenaan; panggilan awan langsung
kekal sebagai semakan berasingan.

Rujukan rasmi:

- [Gambaran keseluruhan SDK](https://modelcontextprotocol.io/docs/sdk)
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Spesifikasi semasa](https://modelcontextprotocol.io/specification/2026-07-28/)

## Laksanakan primitif pelayan

**Sumber** mendedahkan konteks melalui URI. Senaraikan sumber atau templat sumber,
kemudian baca URI tertentu. Contoh Python mendedahkan `models://` dan
`greeting://{name}` templat. Akses sumber masih memerlukan kebenaran apabila
data itu bukan untuk umum.

**Gesaan** menyediakan mesej boleh guna semula yang boleh dipersembahkan oleh aplikasi kepada
model. Gesaan Python `review_code` menyisipkan kod yang diberikan ke dalam permintaan
semakan; ia tidak menjalankan kod atau melakukan semakan itu sendiri.

**Alat** mendedahkan operasi yang boleh dipanggil berserta skema input. Model boleh mencadangkan
panggilan, tetapi hos mengawal pelaksanaan, kelulusan pengguna dan akses. Sahkan
argumen, beri kebenaran untuk operasi yang diminta dan pulangkan ralat yang jelas apabila
berlaku kegagalan. Pengesahan skema sahaja tidak memberikan kebenaran untuk tindakan.

Baca sumber yang dipautkan dan bukannya menyalin `.tool(...)`yang lebih lama, pemulaan,
atau fragmen panggil balik pelayan-ke-klien. Contoh Node menggunakan pendaftaran SDK
modular dan titik masuk `serveStdio` moden. Klien Python menetapkan
semakan itu dan menghantar penemuan secara jelas, bagi mengelakkan cache penemuan tersemat SDK yang
ditetapkan versinya.

## Uji tingkah laku protokol

Protokol moden tidak menggunakan `initialize`,
`notifications/initialized`, atau `Mcp-Session-Id`. Setiap permintaan membawa
versi dan metadata kliennya. Pelayan melaksanakan `server/discover`, memulangkan
metadata pelayan dan menolak semakan yang tidak disokong.

Ujian memulakan klien dan pelayan sebenar. Sesetengahnya bertukar-tukar mesej antara
proses melalui stdio; yang lain menghantar permintaan HTTP ke alamat gelung balik, yang
kekal pada mesin anda sendiri. Sesetengah ujian turut memeriksa mesej asal,
termasuk jenis hasil dan metadata cache, dan bukannya hanya paparan berformat Inspector.
sahaja.

Suite kongsi Node memasang kedua-dua varian bahasa, membina TypeScript,
dan berjalan sekali daripada JavaScript. Suite Python turut melancarkan program penomboran halaman
dan penyimpanan cache. Ikuti README masing-masing untuk arahan tepat.

Jauhkan log daripada stdout untuk pelayan stdio. Diagnosis kegagalan sebelum mencuba semula;
mencuba semula operasi tulis tanpa kunci operasi aplikasi dan penyelarasan boleh
mengulangi kesan sampingannya. Kunci operasi ialah pengecam yang digunakan aplikasi
untuk mengenali percubaan semula bagi operasi tulis yang sama; pelayan mesti menyemak dan merekodkannya
agar perlindungan itu berfungsi. Penyelarasan bermaksud menyemak sama ada operasi tulis
telah pun berkuat kuasa sebelum memutuskan tindakan seterusnya. Untuk senarai yang lebih besar,
ikuti latihan [penomboran halaman](pagination/README.md).

## Persediaan CLI Inspector

Inspector ialah alat pilihan untuk menghantar permintaan kepada pelayan MCP;
ujian contoh tidak memerlukannya. Ikuti arahan [binaan daripada sumber](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
untuk membina Inspector `2.18.0`, kemudian tetapkan laluan CLI dalam PowerShell:

```powershell
$env:INSPECTOR_CLI = $inspector
```

Kembali ke direktori contoh yang dipilih dan jalankan arahan CLI yang didokumenkan.
Sentiasa nyatakan `--protocol-era modern`: arahan ad hoc sebaliknya akan menggunakan lalai
legasi. `--connect-timeout 15000` mengambil masa dalam milisaat. Gunakan satu pilihan
`--tool-arg` variadik untuk beberapa `key=value` argumen.

Ini membina CLI, bukan aplikasi web interaktif. Gunakan hanya
data contoh yang tidak sensitif dan semak kebergantungan sebelum menggunakan data peribadi.

## Lindungi penggunaan jarak jauh

Contoh stdio setempat bergantung pada pelancaran proses yang dipercayai. Meletakkannya di belakang
pendengar rangkaian tidak secara automatik menambah pengesahan atau kebenaran.
Untuk HTTP Boleh Strim, setiap permintaan memerlukan `Mcp-Method` yang sepadan dan, jika
diperlukan, pengepala `Mcp-Name` . Gerbang mesti mengekalkan isi dan
metadata yang diperlukan, mengesahkan atau meneruskan cabaran pengesahan yang sesuai, dan
tidak memperkenalkan semula ID sesi yang telah dibuang atau aliran `/sse` legasi.

Azure API Management ialah salah satu contoh gerbang. Ia boleh menggunakan dasar dan
mengehadkan kadar permintaan, tetapi pelayan masih perlu menyemak bahawa token dikeluarkan
untuknya dan bahawa pemanggil dibenarkan melakukan operasi yang diminta. Jangan hantarkan
terus token yang ditujukan kepada sumber lain kepada perkhidmatan hiliran.
Buang kelayakan dan isi permintaan sensitif daripada log.

Gunakan latihan penggunaan ini selepas contoh setempat berjaya:

1. Pilih contoh HTTP dan dokumentasikan port, titik akhir serta masa jalan sebenar.
2. Pakejkan sumber semasa, bukan templat luaran legasi yang dianggap
   serasi dengan protokol. Simpan rahsia dalam stor rahsia platform.
3. Konfigurasikan HTTPS dan kebenaran sebelum membuka akses awam. Semak bahawa
   token itu ditujukan kepada pelayan ini dan hanya memberikan keizinan yang
   diperlukan oleh pemanggil.
4. Konfigurasikan pengendalian pengepala/permintaan gerbang dan saiz permintaan yang terhad,
   masa pelaksanaan dan kadar.
5. Daripada klien SDK sebenar, sahkan penemuan dan operasi yang dibenarkan melalui
   gerbang. Sahkan juga bahawa token yang tiada, khalayak yang salah, keizinan yang tidak mencukupi
   dan pengepala nama kaedah yang bercanggah/akan gagal.
6. Uji pembersihan, penggiliran kelayakan dan kebolehcerapan tanpa merekodkan
   token atau kandungan peribadi mentah.

Contoh setempat tidak mengkonfigurasikan penggunaan jarak jauh, penyedia identiti
atau dasar gerbang. Sahkan setiap satunya secara berasingan sebelum mendedahkan perkhidmatan.
Penyediaan sumber mungkin dikenakan kos; gunakan langganan ujian dan bersihkan
sumber.

Lihat [spesifikasi kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
dan [pelajaran keselamatan](../02-Security/README.md) sebelum penggunaan.

## Latihan

Reka aliran kerja untuk masalah dalam bidang anda:

1. Kenal pasti tiga atau empat operasi berguna serta keizinan yang diperlukan.
2. Lukiskan cara hos, penyedia model, klien MCP dan pelayan berinteraksi.
3. Laksanakan satu operasi menggunakan corak SDK sebenar daripada contoh yang boleh dijalankan.
4. Tambah gesaan yang menerangkan cara menggunakannya tanpa memberikan kuasa tambahan.
5. Uji pelaksanaan yang berjaya, input tidak sah, penolakan dan permintaan berulang.
6. Tentukan keadaan yang memerlukan pemegang, tamat tempoh atau kunci operasi yang jelas.

## Uji pemahaman anda

1. Apakah perbezaan antara alat, sumber dan gesaan?
2. Mengapakah pengesahan skema sahaja tidak memberikan kebenaran untuk panggilan alat?
3. Apakah yang mesti dilakukan oleh klien dengan kursor penomboran halaman?

**Semakan:** Alat melaksanakan operasi, sumber membekalkan konteks dan
gesaan membekalkan mesej boleh guna semula. Kebenaran secara berasingan menentukan sama ada
pemanggil boleh melaksanakan operasi. Hantar semula kursor tanpa mengubahnya sehingga
pelayan tidak lagi memulangkan kursor seterusnya.

## Ringkasan dan langkah seterusnya

Anda telah menjejaki operasi MCP setempat dan mempertimbangkan perubahan pada sempadan
rangkaian. Teruskan dengan [penomboran halaman](pagination/README.md) dan
[penyimpanan cache](caching/README.md) untuk latihan pilihan yang lebih tertumpu, kemudian gunakan perkara yang
telah anda pelajari dalam
[amalan terbaik](../08-BestPractices/README.md) dan
[kajian kes](../09-CaseStudy/README.md). Untuk cabang pilihan yang lebih mendalam, lihat
[topik lanjutan](../05-AdvancedTopics/README.md).

**Pelajaran terdahulu:** [Menggunakan pelayan MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->