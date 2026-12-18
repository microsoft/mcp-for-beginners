# Teras tanpa keadaan dalam Python

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Pelajari penemuan, metadata bagi setiap panggilan, pemegang eksplisit dan kebenaran merentas replika
kebenaran. Baca [pelajaran dan amaran identiti setempat sahaja](../../README.md)
sebelum menjalankan mod HTTP.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini, cipta dan aktifkan persekitaran maya,
kemudian pasang versi pin yang tepat:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya.
Versi pin ialah MCP SDK 2.3.0, Uvicorn 0.54.0 dan httpx2 2.17.0.
Versi minimum sokongan SDK ialah 2.0.0; 2.3.0 ialah sasaran repositori.

## Jalankan

```powershell
python -W error client.py
```

Jangkakan penemuan `2026-07-28`, penolakan
versi (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, dan
`Documents: guide`. Kedua-dua panggilan STDIO melaporkan replika `stdio`.

Untuk HTTP, biarkan pelayan ini terus berjalan:

```powershell
python -W error server.py --http
```

Dalam terminal lain dengan persekitaran yang sama:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Jangkakan replika yang berbeza bagi penciptaan dan penyambungan, serta `Documents: guide`.
Hentikan pelayan dengan Ctrl+C.

Gerbang memajukan cebisan respons dengan serta-merta, termasuk pengesahan
langganan. Hanya `subscriptions/listen` tidak mempunyai tamat masa baca; panggilan biasa
mengekalkan tamat masa huluan lima saat. Ia menutup respons huluan
apabila strim hiliran berakhir. Lihat [pelajaran 3.19](../../../19-subscriptions/README.md)
untuk peristiwa perubahan dan mendengar semula; katalog bakul ini tidak berubah.
Versi pelayan yang dinyatakan membekalkan metadata identiti respons yang disyorkan
. Identiti itu tidak pernah menggantikan kelayakan pengajaran.

## Sahkan

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Jangkakan lima ujian lulus dan dua alat disenaraikan. Ujian tersebut melancarkan dan menghentikan pelayan masing-masing.
Asal usul API dan had bukti diterangkan dalam [pelajaran](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->