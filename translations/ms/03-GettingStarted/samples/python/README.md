# Contoh MCP kalkulator Python

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

Contoh pilihan ini mengiringi [pelajaran pelayan pertama anda](../../01-first-server/README.md).
Contoh ini menyediakan empat alat aritmetik melalui sambungan stdio setempat; ia tidak
memerlukan perkhidmatan AI atau kunci API.

## Perkara yang akan anda pelajari

Jalankan kalkulator setempat dan kenal pasti cara ia melaporkan pembahagian yang tidak sah.

## Prasyarat

Semak pelajaran pelayan pertama di atas dan gunakan CPython 3.13.17 dengan MCP
Python SDK.

## Persediaan dan pelaksanaan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Pada macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Pelayan menunggu JSON-RPC pada stdin. Konfigurasikan hos MCP moden dengan
boleh laku Python persekitaran ini dan laluan skrip mutlak.
Proses yang menunggu klien dan bukannya memaparkan halaman web adalah perkara biasa.
Tekan Ctrl+C untuk menghentikannya.

## Perkara yang anda pelajari dan sahkan

SDK menjana skema untuk `add`, `subtract`, `multiply`, dan `divide`.
Setiap skema menerangkan input yang dijangka oleh alat tersebut. Stdio bermaksud klien dan
pelayan berkomunikasi melalui input dan output standard.
Pembahagian dengan sifar menghasilkan `isError: true`; ia bukan rentetan yang kelihatan seperti kejayaan.
Contoh ini menggunakan penemuan dan metadata natif SDK, bukannya pembalut strim
tersuai yang menyuntik versi atau menulis semula respons ralat.

Dari akar repositori:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Lihat [matriks ujian bersama](../../tests/python/README.md) untuk liputan protokol
dan batasan. `test_calculator.py` juga boleh dijalankan secara berasingan dengan pytest.

## Penyelesaian masalah

Jika Python tidak dapat mengimport `mcp`, aktifkan persekitaran maya dan pasang
`requirements.txt` daripada direktori contoh ini. Jika `pytest` tiada, pasang
keperluan ujian yang ditunjukkan di atas. Hos sepatutnya memulakan pelayan sebagai
subproses stdio dan bukannya menyambung ke port HTTP.

Corak sumber: [alat SDK rasmi](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Semak pemahaman anda

Apakah yang berlaku apabila pembahagi ialah sifar? Alat ini memulangkan hasil ralat.

## Ringkasan

Pelayan setempat menyediakan empat alat aritmetik dan menolak pembahagian dengan sifar.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->