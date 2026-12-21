# Konteks eksplisit dan pemegang yang dikeluarkan oleh pelayan

Pelajaran ini ditujukan kepada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh ini menggunakan Python **3.13.17** serta yang rasmi `mcp` SDK **2.3.0**.

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
dan sediakan [persekitaran ujian tempatan](../README.md#run-and-validate).
Handle ialah pengecam legap yang digunakan untuk merujuk kepada keadaan yang disimpan di sisi pelayan. OS bermaksud
sistem pengendalian.

## Objektif pembelajaran

- Salurkan konteks secara eksplisit melalui argumen alat dan URI sumber.
- Bezakan pemilihan konteks daripada kebenaran untuk mengakses data.
- Cipta, gunakan, luputkan dan batalkan pemegang konteks legap.
- Reka bentuk keadaan merentas panggilan tanpa sesi protokol.

## Mengapa ini menggantikan Roots

Sesuatu aplikasi sering memerlukan beberapa panggilan untuk merujuk kepada dokumen yang sama. Itu
tidak memerlukan klien mengiklankan akar sistem fail atau pelayan mengingati
sambungan yang telah dimulakan. Pilih salah satu daripada tiga corak semasa:

| Keperluan | Corak |
| --- | --- |
| Konteks kecil | Hantarkan nama dokumen yang dibenarkan dalam senarai sebagai argumen |
| Kandungan yang boleh dialamatkan | Baca `lesson://documents/weather` |
| Keadaan merentas panggilan | Hantarkan pemegang legap yang dijana pelayan sebagai argumen |

URI mahupun handle bukanlah keputusan autorisasi. Laluan sistem fail yang dibekalkan
tidak memberikan kebenaran untuk membaca laluan tersebut.

## Jalankan contoh

Daripada `05-AdvancedTopics`, pasang [keperluan yang versinya dikunci](../../../../05-AdvancedTopics/requirements.txt)
dalam persekitaran maya, kemudian jalankan:

```powershell
python samples\advanced_client.py
```

Sistem [pelayan](../../../../05-AdvancedTopics/samples/advanced_server.py) menggunakan senarai kecil dokumen awam
yang dibenarkan dan bukannya menerima laluan sistem fail sewenang-wenangnya.
[Klien](../../../../05-AdvancedTopics/samples/advanced_client.py) membuka `weather`, menghantar pemegang yang dipulangkan
pemegang kepada `read_context`, dan menutupnya dalam satu `finally` blok. Ia menggunakan
`Client(..., mode="2026-07-28")`; tiada jabat tangan permulaan.

Mekanisme `ContextStore` mengaitkan setiap pemegang dengan prinsipal OS setempat dan menetapkan tempoh luputnya
selepas 60 saat, serta menyemak semula senarai dokumen yang dibenarkan pada setiap bacaan. Pembatalan
mengalih keluar pemegang itu. Pemegang yang tidak diketahui, luput, dimiliki oleh pemilik yang salah atau dibatalkan menghasilkan
ralat yang sama supaya pemanggil tidak dapat membezakan pemegang milik pengguna lain.

Ini ialah **contoh konteks stdio sahaja**. Pengikatan pengguna OS-nya sesuai
untuk subproses yang dilancarkan secara setempat, bukan pelayan HTTP jauh yang dikongsi. Versi yang digunakan
mesti mendapatkan prinsipal daripada perisian tengah pengesahan yang telah disahkan,
bukan daripada argumen alat, metadata klien atau pengepala permintaan sewenang-wenangnya.
Simpan pemegang dalam bahagian belakang kongsi yang dibenarkan jika berbilang replika memerlukannya.
Kekalkan tempoh luput dan semakan kebenaran bagi setiap operasi walaupun pemegang itu
sukar diramal secara kriptografi.

## Buktikan bahawa pemanggil B tidak dibenarkan menggunakan handle pemanggil A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` dalam
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) menjalankan dua klien dalam proses
klien pada satu `ContextStore`, dengan prinsipal `alice` dan `bob`,
serta merundingkan `2026-07-28`. Alice membuka konteks dan mendapatkan handle. Bob
menggunakan semula handle yang tepat itu dan menerima `Context unavailable` ralat yang sama seperti
handle palsu, jadi ralat itu tidak mendedahkan bahawa handle itu wujud. Percubaan Bob
`close_context` juga gagal, dan Alice masih boleh membaca selepas itu. Buang
`entry.principal != principal` semakan dalam `ContextStore.read` dan ujian ini
gagal. Handle menamakan keadaan; ia tidak pernah memberikan kebenaran kepada pemanggil.

## MRTR bukan sesi

kembalikan satu `InputRequiredResult`
dan biarkan klien mencuba semula operasi asal dengan `inputResponses`.
Panduan [protokol](../mcp-protocol-features/README.md) menguji aliran tersebut.
Jika anda menggunakan `requestState`, ikat keadaan yang dilindungi integritinya pada prinsipal,
operasi, parameter dan tempoh luput yang singkat; kuatkuasakan penggunaan sekali sahaja pada bahagian pelayan apabila
operasi memerlukannya. Contoh ini tidak memerlukan `requestState` kerana
pilihan khalayaknya hanya mempengaruhi ringkasan baca sahaja.

## Latihan

Jalankan ujian konteks, kemudian tambahkan dokumen ketiga ke senarai dibenarkan pelayan.
Sahkan bahawa nama yang tidak diketahui, rentetan traversal, pemilik yang salah, pemegang yang telah tamat tempoh,
dan pemegang yang telah ditutup gagal. Terangkan tempat pengesahan akan membekalkan identiti dalam
penggunaan jauh.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Sejarah: cara Roots berfungsi dahulu

> [!NOTE]
> Sebelum `2026-07-28`, pelayan boleh, tanpa diminta, menghantar `roots/list` permintaan
> untuk mengetahui direktori yang didedahkan oleh klien. Roots telah ditandai sebagai usang dalam
> `2026-07-28` dan layak untuk dialih keluar pada atau selepas 2027-07-28; tarikh itu
> bukan jaminan bahawa ia akan dialih keluar. Pelayan yang masih memerlukan roots untuk
> keserasian meminta roots di dalam hasil MRTR, bukan sebagai `input_required` permintaan
> yang dimulakan oleh pelayan. Roots tidak pernah menjadi sempadan kawalan akses:
> klien tidak menguatkuasakannya, jadi pelayan masih membenarkan setiap laluan.
> Sebaliknya, ajarkan penggunaan argumen eksplisit, URI sumber dan pemegang yang dijana oleh pelayan,
> seperti yang dilakukan oleh pelajaran ini.

## Semak dan imbas kembali

Adakah pemilikan handle membuktikan bahawa pemanggil boleh membaca dokumen? Tidak. Pihak
pelayan mesti menyemak pemanggil dan tempoh luput pada setiap pembacaan. Contoh setempat ini mengikat
handle kepada pengguna sistem pengendalian; perkhidmatan kongsi memerlukan identiti yang telah disahkan
dan storan kongsi yang sesuai.

## Rujukan

- [Ciri yang tidak digunakan lagi dan penggantinya](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Kitar hayat tanpa keadaan](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Permintaan berbilang perjalanan pergi balik](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Apa seterusnya

**Sebelumnya:** [kandungan multimodal](../mcp-multi-modality/README.md) ·
**Seterusnya:** [penghalaan](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->