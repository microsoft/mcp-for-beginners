# Sahkan sampel Python Modul 03

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17** dan MCP Python SDK **2.3.0**.

## Perkara yang akan dipelajari

Gunakan rujukan peringkat pertengahan pilihan ini bersama
[Pengujian dan penyahpepijatan](../../08-testing/README.md).
Ia sebahagian daripada anggaran 45–90 minit pelajaran itu, tidak termasuk persediaan.
Anda akan menjalankan pemeriksaan sampel Python dan membezakan trafik MCP sebenar daripada
respons penyedia simulasi.

## Prasyarat

Lengkapkan [Pelayan pertama Python](../../01-first-server/solution/python/README.md)
dan baca [Modul 02](../../../02-Security/README.md) sebelum
contoh kebenaran. Untuk mengulang kaji klien, alat dan pengangkutan, lihat
[Konsep teras](../../../01-CoreConcepts/README.md). Mulakan di
akar repositori dengan persekitaran maya daripada pelajaran pelayan pertama diaktifkan. Jalankan
`python --version` untuk mengesahkan penterjemah.

## Cara pemeriksaan berfungsi

Satu *fixture* menyediakan ujian dan membuat pembersihan selepasnya. Fixture ini memulakan
pelayan pada mesin setempat dan menjana kunci tandatangan sementara. Model
penyedia disimulasikan; permintaan kepada pelayan MCP adalah sebenar. Anda tidak memerlukan
akaun awan atau token akses.

## Jalankan suite

### Langkah 1: Pasang pakej pengujian

Dalam persekitaran aktif anda, jalankan:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Langkah 2: Jalankan kedua-dua set ujian

Berikan kedua-dua direktori kepada pytest supaya anda menguji sampel dan kalkulator:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Larian yang berjaya berakhir dengan kiraan pytest `passed` dan tiada kegagalan. Jika
pytest tidak dapat mengimport pakej, gunakan `python -m pip --version` untuk memeriksa
persekitaran sebelum mengulangi langkah 1. Jika ujian gagal, jalankan semula langkah 2 dengan
`-x` untuk berhenti pada kegagalan pertama dan melihat namanya.

## Liputan mengikut akar sampel

Semua laluan di bawah adalah relatif kepada `03-GettingStarted`. Untuk istilah token
(JWT dan kunci awam yang digunakan untuk mengesahkan token tersebut), lihat
[Pengesahan ringkas](../../11-simple-auth/README.md).
MRTR bermaksud [permintaan berbilang perjalanan pergi-balik][mrtr]:
pelayan boleh meminta kliennya memberikan lebih banyak input.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Akar sampel | Liputan |
| --- | --- |
| `01-first-server/solution/python` | Penemuan, kedua-dua alat dan templat |
| `02-client/solution/python` | Klien dilancarkan di luar direktorinya sendiri; carian kod pilihan melalui stdio |
| `03-llm-client/solution/python` | Hasil alat dipulangkan kepada model simulasi |
| `05-stdio-server/solution/python` | Empat alat dan argumen tidak sah |
| `06-http-streaming/solution/python` | Kemajuan, penghalaan dan pengepala HTTP |
| `10-advanced/code/python` | Takrif alat, pengesahan dan klien |
| `11-simple-auth/code/basic/python` | Pengesahan token dan `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Penandatanganan token; tiada pelayan MCP |
| `11-simple-auth/solution/python` | Pengesahan token dan `Admin.Write` |
| `16-foundry-toolbox/python` | Pengepala Bearer, penyenaraian alat dan metadata kelulusan terhadap pengganti setempat; tiada Azure |
| `samples/python` | Alat kalkulator, pembahagian dengan sifar dan klien |

Sesetengah contoh berkongsi pembantu: kedua-dua sampel pengesahan menggunakan
pemeriksaan token yang sama.
Jalankan kedua-dua laluan dalam langkah 2 supaya anda menguji kod kongsi serta
kalkulator. Suite ini juga menyusun coretan Python daripada pelajaran terpilih
dan menjalankan contoh pengujian serta kalkulator Toolkit di luar talian.

## Pemeriksaan protokol dan keselamatan

Penemuan meminta pelayan menyatakan perkara yang disokongnya. Klien menetapkan secara tetap `mode="2026-07-28"`,
menghantar satu `server/discover` sebenar dengan
`client.session.send_discover("2026-07-28")`, mengesahkan `DiscoverResult`, dan
menerimanya. Dalam SDK ini, `session.discover()` sahaja memulangkan hasil sintetik
yang dicache dan dipasang oleh mod berpemataran. Pengunduran automatik kepada kaedah legasi dan hasil
sintetik bukan bukti sokongan moden.
Ujian lain memeriksa mesej secara langsung. Ujian ini menyemak jenis hasil,
sama ada hasil boleh digunakan semula, sama ada senarai alat berulang kekal dalam
susunan yang sama, dan sama ada versi yang tidak disokong memulangkan `-32022`.
Ujian menguji alat, sumber dan templat sumber. Pelayan ini
tidak menawarkan prompt.

Pemeriksaan HTTP memerlukan POST dengan versi, kaedah dan/nama/metadata yang sepadan serta tanpa
pemulaan legasi, pengepala sesi atau strim GET kendiri.
Ujian kebenaran membezakan kelayakan yang tiada atau tidak sah (401)
daripada kelayakan tanpa kebenaran untuk operasi tersebut (403). Ujian ini juga
menyemak tandatangan, tempoh luput serta penerbit dan penerima yang dimaksudkan bagi token.
Ujian MRTR menggunakan [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), iaitu pelayan
permintaan kelulusan untuk ujian sahaja, bukannya contoh Sampling yang telah dialih keluar. Ujian ini menjalankan
panggilan stdio dan HTTP sebenar, kelulusan/penolakan/pembatalan, pengusikan, tempoh luput,
argumen yang berubah, penolakan sambungan silang alat dan silang pemanggil, serta
main semula yang serupa. Ujian subjek yang disahkan masih menggunakan pengesah JWT sebenar
daripada penyelesaian pengesahan.

## Had

Suite ini tidak menguji penyedia model sebenar, log masuk atau penggunaan.
Fixture ujian menyimpan rekod dalam memori; mula semula akan kehilangan data itu.
Keadaan termeterai tidak menghalang main semula yang serupa daripada menghasilkan rekod
lain. Mutasi produksi memerlukan idempotensi tahan lama yang terikat pada pemanggil dan
kebenaran bagi setiap operasi. Fixture ini bukan sampel penggunaan.

Bacaan lanjut: [Pengujian SDK rasmi](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
dan [kebenaran](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Semak pemahaman anda

Jika ujian klien-model lulus, laluan manakah yang diuji? Model simulasi
boleh meminta alat dan menerima hasilnya melalui klien dan pelayan MCP sebenar.
Ujian itu tidak menguji akaun penyedia langsung anda.

## Ringkasan dan langkah seterusnya

Anda boleh menggunakan pemeriksaan setempat untuk menguji alat, pengangkutan dan kebenaran
tanpa menghantar data kepada penyedia. Kembali ke
[Pengujian dan penyahpepijatan](../../08-testing/README.md) untuk mereka bentuk pemeriksaan anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->