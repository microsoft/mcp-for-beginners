# Strim kemajuan MCP melalui HTTP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan dan klien HTTP setempat yang melaporkan kemajuan semasa panggilan alat.

## Perkara yang akan anda pelajari

Terima pemberitahuan kemajuan khusus permintaan melalui Streamable HTTP.
Pemberitahuan ini tergolong dalam permintaan alat yang mencetuskannya.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Sediakan dan jalankan

Daripada direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Pada macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Dalam terminal kedua menggunakan persekitaran yang sama, jalankan `python client.py`.
Titik akhir ialah `http://127.0.0.1:8000/mcp`.
Jangkakan laporan kemajuan yang semakin meningkat `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, diikuti
dengan nama fail yang diproses dan mesej `hello`.

## Perkara yang anda pelajari

`process_files` mensimulasikan kerja; ia tidak membaca fail daripada cakera.
`ctx.report_progress` menghantar pemberitahuan sebagai Peristiwa Dihantar Pelayan (SSE) dalam
respons HTTP POST. Laluan FastAPI biasa `/stream` bukan pelaksanaan MCP
dan tidak digunakan di sini. Yang lama `welcome.html` tidak disediakan oleh
contoh ini.

Pelayan ini tanpa keadaan: setiap permintaan membawa konteks protokolnya sendiri. Ia
hanya terikat pada antara muka gelung balik (mesin setempat) serta mengesahkan pengepala Host dan Origin
untuk mengehadkan alamat dan asal penyemak imbas yang diterimanya.
Klien menggunakan penemuan moden dan metadata bagi setiap permintaan. Ia tidak menghantar
`initialize`, menggunakan pengepala sesi atau membuka strim GET kendiri.
Jangan dayakan `json_response=True` apabila anda memerlukan kemajuan yang distrim.
Pelajaran setempat tanpa pengesahan ini bukan untuk penggunaan di internet; teruskan ke
pelajaran kebenaran sebelum mendedahkan titik akhir kepada pengguna lain.

Jalankan [ujian Python kongsi](../../../tests/python/README.md) dari
akar repositori. Ujian ini mengesahkan kemajuan HTTP sebenar, pengepala penghalaan, ralat versi
dan nilai Host/Origin yang ditolak.

Corak sumber: [kemajuan SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
dan [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Penyelesaian masalah

Jika klien tidak dapat menyambung, pastikan pelayan masih berjalan dalam
terminal pertama dan port 8000 belum digunakan. Jika import gagal,
aktifkan persekitaran tempat anda memasang keperluan.

## Uji pemahaman anda

Adakah `process_files` membaca fail daripada cakera? Tidak. Ia mensimulasikan kerja dan melaporkan
kemajuan untuk nama yang diberikan.

## Ringkasan

Klien menerima kemajuan khusus permintaan semasa pelayan HTTP setempat berjalan.

## Seterusnya

Teruskan dengan [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->