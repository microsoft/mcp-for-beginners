# Sambungkan model kepada alat MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sambungkan model kepada kalkulator MCP setempat melalui klien Python.

## Perkara yang akan anda pelajari

Biarkan model memilih alat dan mengembalikan hasilnya untuk jawapan akhir.

## Prasyarat

Gunakan CPython **3.13.17**, **mcp==2.3.0**, dan **openai==3.44.0**.
Anda memerlukan penyedia yang serasi dengan OpenAI dan model yang telah dikonfigurasikan.
Semak [contoh klien Python](../../../02-client/solution/python/README.md)
untuk penemuan dan stdio (input dan output standard).

## Sediakan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Pada macOS atau Linux, gunakan `source .venv/bin/activate` dan
`[ -e .env ] || cp .env.example .env`. Langkah penyalinan mengekalkan fail sedia ada
`.env` fail.
Isikan `OPENAI_BASE_URL`, `OPENAI_API_KEY`, dan `OPENAI_MODEL` dalam `.env`.
Gunakan titik akhir yang serasi dengan OpenAI, seperti titik akhir sumber Azure OpenAI anda
`https://<resource>.openai.azure.com/openai/v1/`, dan nama model yang anda gunakan.
Jangan sekali-kali masukkan `.env` atau hantar bukti kelayakan penyedia kepada pelayan MCP.
Pastikan fail itu sulit; permintaan kepada penyedia mungkin dikenakan caj.
Penyedia menerima gesaan, perihalan alat dan hasil alat. Gunakan
contoh yang tidak sensitif dan semak dasar pengendalian data penyedia anda.

```powershell
python client.py
```

Semak nama dan argumen alat yang dicadangkan, kemudian masukkan `y` untuk meluluskan
panggilan itu. Penolakan atau input bukan interaktif akan gagal secara selamat tanpa memanggil
alat itu. Klien mencetak jawapan akhir model ke `Add 2 to 20`. Jawapan
aritmetik yang betul ialah `22`, tetapi ungkapan dan tingkah laku model mungkin berbeza-beza.

Klien memulakan `server.py` melalui stdio, menemui pelayan moden secara eksplisit
dan mengiklankan skema alatnya kepada model, meminta pengesahan sebelum melaksanakan MCP yang dipilih
alat, dan mengembalikan hasil alat kepada penyedia untuk jawapan akhir.
Nama alat yang tidak diketahui dan argumen JSON yang cacat akan menghasilkan kegagalan secara eksplisit.

## Penyelesaian masalah

Jika `OPENAI_` pemboleh ubah yang diperlukan tiada, pastikan `.env` berada dalam
direktori ini dan mengandungi titik akhir, kunci API dan nama model yang digunakan. Jika
penyedia menolak permintaan, semak nilai tersebut dan
ketersediaan penggunaan itu tanpa berkongsi kunci anda.

## Perkara yang anda pelajari dan sahkan

Model memilih alat; klien MCP melaksanakannya. Skema alat menerangkan
parameter inputnya. Mengekalkan panggilan alat asal pembantu dan
`tool_call_id` (pengecam yang memautkan hasil kepada panggilan itu) dalam
perbualan dengan penyedia membolehkan model menggunakan hasil tersebut dan bukannya meneka.

Jalankan [ujian Python bersama](../../../tests/python/README.md) dari
akar repositori. Olokan penyedia luar talian membuat permintaan `add(2, 20)` melalui
klien SDK sebenar dan mengesahkan bahawa `22` dikembalikan kepada penyedia.
Pelaksanaan awan langsung memerlukan bukti kelayakan penyedia dan model yang digunakan.

Corak sumber: [klien SDK rasmi](https://py.sdk.modelcontextprotocol.io/client/).

## Uji kefahaman anda

Siapakah yang melaksanakan alat yang dipilih oleh model? Klien MCP memanggil pelayan MCP,
kemudian mengembalikan hasilnya kepada model.

## Ringkasan

Klien melaksanakan alat yang dipilih oleh model dan mengembalikan hasilnya kepada model.

## Seterusnya

Teruskan dengan [menggunakan pelayan dalam VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->