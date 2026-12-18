# Pelaksanaan pelayan MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Fail [sumber bersama](../../../../11-MCPServerHandsOnLabs/solution/server.py) menggunakan SDK rasmi
peringkat tinggi `MCPServer` kelas.
Luangkan 45–90 minit, tidak termasuk persediaan. Lengkapkan [makmal 04](../04-Database/README.md)
dan konfigurasikan log masuk pangkalan data terhad untuk menjalankan klien sebenar. Ujian
protokol luar talian hanya memerlukan [persediaan setempat](../solution/README.md#run-without-external-services).

## Objektif pembelajaran

- Bina pelayan MCP yang tersusun menggunakan SDK rasmi terkini.
- Sepadukan pengumpulan sambungan dan pengendalian ralat yang jelas.
- Cipta alat introspeksi skema dan pelaksanaan pertanyaan.
- Hadkan konteks RLS kepada satu operasi.
- Tambah pemeriksaan kesihatan dan kebolehcerapan.
- Uji secara setempat dan sambungkan hos VS Code yang serasi.

## Baca akar komposisi

Kilang [pelayan](../../../../11-MCPServerHandsOnLabs/solution/server.py) menerima `Repository`, satu
`Embedder`, dan satu yang dipercayai `Principal`Ia mendaftarkan lima alat mengikut susunan yang stabil.
Kod produksi `main` membina kebergantungan tersebut dalam kitar hayat SDK;
ujian menyuntik sempadan luaran tetapi masih menggunakan penghala SDK sebenar.

Dua import utama, disalin daripada sumber yang diuji, ialah:

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` berskop permintaan. Ia menyediakan metadata protokol semasa dan
respons input MRTR. Ia bukan tempat untuk menyimpan pilihan pengguna/stor untuk
panggilan akan datang, dan pembantu pemberitahuan log protokolnya telah ditamatkan dalam
2026-07-28; log melalui `logging` modul Python ke stderr sebagai ganti.

`dependencies` dalam [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) membuka dan menutup
pool, kelayakan Entra dan klien HTTP. Permulaan menolak peranan pengguna super dan
`BYPASSRLS` masa jalan. Ikuti [makmal 04](../04-Database/README.md) untuk memastikan
peranan itu juga bukan pemilik dan hanya mempunyai keizinan yang dimaksudkan.

## Lakukan penemuan sebelum memanggil alat

Jalankan [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py)bukannya urutan pemulaan legasi.
Ia menggunakan `Client(..., mode="2026-07-28")` dan menghantar secara eksplisit
`client.session.send_discover("2026-07-28")` sebelum `client.call_tool`.
Ia mengesahkan respons menggunakan `types.DiscoverResult.model_validate`, menerima pakai
hasil itu dan menyemak `client.session.protocol_version` ialah `2026-07-28`.
Dalam SDK 2.3.0, mod tetap memuatkan penemuan sintetik terlebih dahulu: panggilan
`client.session.discover()` sahaja boleh memulangkan cache itu tanpa menghubungi
pelayan. Menghantar permintaan secara eksplisit mengesahkan sokongan pelayan yang sebenar.

SDK membina metadata terpelihara bagi setiap permintaan dan menyerikan Python
snake_case medan kepada nama protokol. Respons wayar yang berjaya mengandungi
`resultType: "complete"`; respons MRTR mengandungi `resultType: "input_required"`.
Versi yang tidak disokong gagal dengan `-32022`, seperti yang diperhatikan oleh ujian wayar.

Jangan tambah pilihan pemulaan/sesi sambungan. Argumen stor dan tarikh
tergolong dalam setiap permintaan. Aplikasi ini sengaja menggunakan stdio untuk latihan setempat;
Streamable HTTP jauh memerlukan sempadan
[kebenaran](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Jalankan aplikasi

Lengkapkan [persediaan](../solution/README.md) dan sediakan pangkalan data terlebih dahulu.
Daripada `solution`, dengan nilai persekitaran yang dipercayai dibekalkan:

```powershell
.\.venv\Scripts\python.exe client.py
```

Ini melancarkan pelayan sebagai proses anak, membuat penemuan dan meminta laporan
Seattle untuk `[2026-01-01, 2027-01-01)`Dengan data benih sintetik,
laporan itu mengandungi jaket hujan, dua unit, hasil `"160.00"`Ralat menyebabkan
klien gagal dan bukannya memaparkan hasil kosong yang "berjaya".

Untuk membolehkan hos lain melancarkan proses itu, konfigurasikannya supaya menjalankan `server.py`
dengan persekitaran maya yang sama. Jangan cetak sepanduk atau data diagnostik secara manual
ke stdout; pengangkutan stdio mengendalikan stdout. Pengelogan menggunakan stderr.

## Periksa kesihatan dan kegagalan

`health(store_id)` mengesahkan stor dan memeriksa pangkalan data menggunakan laluan yang sama
yang berskop transaksi seperti alat data. Ini bukan titik akhir pentadbiran awam tanpa pengesahan.
titik akhir. `schema(store_id)` memulangkan metadata jadual/lajur
yang kelihatan kepada peranan terhad, bukan kandungan rekod pelanggan.

Jalankan ujian protokol luar talian sebelum menyambungkan perkhidmatan luaran:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Ujian ini menjalankan setiap alat melalui penghalaan SDK rasmi dan memeriksa protokol
stdio mentah secara berasingan. Ujian ini tidak mengesahkan kesiapsiagaan pangkalan data langsung.

## Latihan

Jejaki `sales_summary` penghias, skema, pengesahan argumen, pemeriksaan prinsipal
panggilan repositori dan hasil bersiri. Dari `solution`jalankan
ujian permintaan tidak sah yang sedia ada:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Periksa kes julat tarikhnya dan pastikan ujian mengesahkan bahawa tiada panggilan kebergantungan dibuat.
Bandingkan ralat alat dengan ralat protokol bagi semakan yang tidak disokong.

Uji pemahaman anda: julat tarikh yang tidak sah ialah ralat alat; versi protokol yang tidak disokong
ditolak pada sempadan protokol dengan `-32022`.

## Perkara yang anda pelajari

SDK menyediakan mekanik protokol; kod aplikasi menyediakan operasi yang terhad
serta kebenaran. [Sebelumnya: reka bentuk pangkalan data](../04-Database/README.md) |
[Seterusnya: pembangunan alat](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->