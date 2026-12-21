# Pengenalan kepada integrasi pangkalan data MCP

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, SDK Python rasmi **mcp 2.3.0**, dan pilihan
Inspector **2.18.0**. Mulakan dengan [penyelesaian dikongsi](../solution/README.md).
Makmal lanjutan ini mengambil masa 45–90 minit, tidak termasuk persediaan dan muat turun. Sebelum
memulakan, lengkapkan [modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
atau dapatkan pengalaman setara dengan klien MCP/pelayan. Asas Python dan SQL membantu.

## Objektif pembelajaran

- Takrifkan MCP dan manfaatnya untuk integrasi pangkalan data.
- Kenal pasti komponen pelayan MCP yang disokong pangkalan data.
- Fahami keperluan perniagaan Zava Retail yang direka-reka.
- Kenali corak capaian data yang selamat dan boleh diskalakan.
- Kenal pasti alat dan teknologi yang digunakan dalam laluan pembelajaran.

## Mengapa sambungkan pembantu kepada pangkalan data?

Data latihan model tidak mengandungi jualan kedai hari ini. Hos MCP boleh
menawarkan alat yang disokong oleh sistem langsung kepada model, meminta pengguna meluluskan penggunaannya,
dan memaparkan hasilnya. Hos **mengandungi** klien MCP **yang menemui** alat dan memanggil
pelayan **Sambutan bahasa semula jadi ialah hasil kerja model**. hos;/pelayan pangkalan data memulangkan fakta berstruktur, bukannya ejen tanpa sekatan.
Zava Retail ialah rangkaian fiksyen yang mempunyai pengurus kedai, pengurus wilayah dan

kedai dalam talian. Pengurus kedai memerlukan data jualan dan inventori kedai mereka sendiri. Pengurus wilayah
mungkin dibenarkan mengakses beberapa kedai. Tiada satu pun peranan patut mendapat akses hanya
dengan menyebut kedai lain dalam gesaan.
Gunakan soalan ini sepanjang makmal:

Produk manakah yang menjana hasil di Seattle dalam tempoh masa yang ditetapkan?

1. Produk yang dibenarkan manakah yang menyerupai "pakaian kalis air untuk kerja berkebun"?
1. Bolehkah prinsipal yang hanya dibenarkan mengakses Seattle membaca data Redmond, termasuk selepas pertanyaan gagal?
1. Istilah untuk makmal

## Sesuatu

prinsipal **ialah identiti atau konfigurasi dipercayai yang kebenarannya** disemak. Sesuatu
peranan pangkalan data **ialah identiti atau kumpulan PostgreSQL yang mempunyai** keistimewaan khusus. Kumpulan
sambungan **menggunakan semula sejumlah terhad sambungan pangkalan data** ; setiap operasi masih memerlukan kebenarannya sendiri.
Input standard
**output/stdio (menyambungkan proses melalui strim input dan output)** . JSON-RPC ialah format mesej yang digunakan untuk permintaan dan respons MCP.
Sesuatu

pembenaman **ialah senarai nombor yang mewakili kandungan untuk perbandingan** keserupaan.
pgvector **menambahkan penyimpanan dan perbandingan vektor pada PostgreSQL.** Penjanaan diperkukuh pengambilan
RAG (menggunakan data yang diperoleh untuk membumikan) respons model. Microsoft Entra ID ialah perkhidmatan identiti yang digunakan untuk mendapatkan
kelayakan berasingan bagi penyedia Azure OpenAI pilihan.
Jejaki satu permintaan

## Keselamatan peringkat baris

**RLS (ialah ciri PostgreSQL yang menapis baris menggunakan)** dasar pangkalan data. Sesuatu
penyewa **ialah kumpulan data yang dilindungi secara berasingan; dalam** sampel ini, setiap kedai ialah penyewa. Permintaan berbilang perjalanan pergi balik
MRTR **membolehkan (pelayan meminta input yang tiada dan klien mencuba semula operasi dengannya.)** Konsep ini diterokai dalam makmal seterusnya.
Klien menghantar
, kemudian

bersama metadata semasa bagi setiap permintaan `server/discover`. `tools/call` mengesahkan tarikh dan menyemak kedai yang diminta berbanding prinsipal
yang dipercayai. Repositori mendapatkan sambungan daripada kumpulan, membuka `sales_summary` transaksi baca sahaja dan menetapkan konteks RLS setempat transaksi. PostgreSQL menjalankan
agregat berparameter yang tetap lalu menggunakan dasar-dasarnya. Pelayan memulangkan
satu
hasil yang mengandungi baris berstruktur.
Permintaan seterusnya mesti membawa hujah dan kebenarannya sendiri. Penemuan `complete` bukan log masuk, dan pilihan kedai terdahulu bukan kuasa yang tersedia secara automatik. Protokol semasa

tidak mempunyai jabat tangan pemulaan atau sesi MCP berterusan untuk digunakan sebagai
stor identiti.
Untuk carian produk, penyesuai penyedia mendapatkan
token

Microsoft Entra **yang berasingan dan meminta pembenaman daripada penggunaan Azure OpenAI pengendali.** PostgreSQL membandingkan vektor itu dengan vektor produk yang disimpan. Perihalan produk yang
diperoleh ialah kandungan tidak dipercayai, bukannya arahan kepada pembantu.
Fahami sempadan
Lapisan

## Tanggungjawab

| Bukan pengganti untuk | SDK MCP | Penghalaan, skema, metadata permintaan, hasil |
| --- | --- | --- |
| Kebenaran perniagaan | Aplikasi | Senarai dibenarkan kedai dan operasi yang dihadkan |
| Kebenaran pangkalan data | PostgreSQL | Peranan baca sahaja, kunci komposit, RLS, tamat masa |
| Mengesahkan token capaian luaran | Penyesuai penyedia | Titik akhir yang dinyatakan secara jelas |
| penggunaan dan kelayakan berasingan | Kebenaran untuk mendedahkan data pengguna kepada penyedia/Hos | Persetujuan penggunaan alat dan pemaparan hasil |
| Pengasingan penyewa dalam pelayan | Aplikasi boleh dijalankan sebagai | proses stdio setempat |

yang dikonfigurasikan oleh pengendalinya. **Pemboleh ubah persekitarannya** ialah konfigurasi proses yang dipercayai,
bukannya skema pengesahan HTTP. Makmal `ALLOWED_STORES` keselamatan
menerangkan sempadan tambahan yang diperlukan untuk penggunaan HTTP berbilang pengguna. [Pilihan teknologi](../02-Security/README.md)
Gunakan asyncpg untuk capaian PostgreSQL berkumpulan dan pgvector untuk keserupaan kosinus.

## Gunakan Azure OpenAI dalam Microsoft Foundry untuk pembenaman sebenar, dengan nama penggunaan

yang dibekalkan oleh pengendali. Ketersediaan model, harga, latensi atau dimensi vektor tidak
disimpulkan daripada nama penggunaan.
Skema minimum mengandungi kedai, produk
inventori, pelanggan, jualan,

butiran baris dan pembenaman produk. Rekod benih adalah sintetik. Profil pelanggan/sensitif dan data pembayaran tidak diperlukan untuk mengajar pelajaran ini.
Latihan
Baca

## peta pelajaran

Bagi setiap soalan perniagaan, kenal pasti alat, semakan kebenaran, pertanyaan SQL [dan bukti yang akan membuktikan ketepatannya. Jelaskan mengapa mock luar talian](../README.md#choose-your-next-lab).
tidak dapat membuktikan bahawa PostgreSQL menguatkuasakan RLS.
Semak jawapan anda:
menyemak senarai kedai yang dibenarkan sebelum menjalankan

pertanyaan jualan tetap. Hanya ujian terhadap PostgreSQL dapat membuktikan bahawa dasar RLS `sales_summary` sebenarnya menguatkuasakan pengasingan.
Perkara yang dipelajari
MCP menyeragamkan capaian kepada alat, bukannya kebenaran untuk mengakses setiap baris. Hujah yang dinyatakan secara jelas,

## kebenaran aplikasi dan pengasingan pangkalan data berfungsi bersama.

Sebelumnya: modul 10
Seterusnya: seni bina
[Sebelumnya: modul 10](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) |
[Seterusnya: seni bina](../01-Architecture/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->