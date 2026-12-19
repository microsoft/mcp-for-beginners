# Hubungkan model ke alat MCP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Hubungkan model ke kalkulator MCP lokal melalui klien Python.

## Yang akan Anda pelajari

Biarkan model memilih alat dan mengembalikan hasilnya untuk jawaban akhir.

## Prasyarat

Gunakan CPython **3.13.17**, **mcp==2.3.0**, dan **openai==3.44.0**.
Anda memerlukan penyedia yang kompatibel dengan OpenAI dan model yang telah dikonfigurasi.
Tinjau [contoh klien Python](../../../02-client/solution/python/README.md)
untuk penemuan dan stdio (input dan output standar).

## Siapkan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Di macOS atau Linux, gunakan `source .venv/bin/activate` dan
`[ -e .env ] || cp .env.example .env`. Langkah penyalinan mempertahankan
`.env` file yang sudah ada.
Isi `OPENAI_BASE_URL`, `OPENAI_API_KEY`, dan `OPENAI_MODEL` di `.env`.
Gunakan endpoint yang kompatibel dengan OpenAI, seperti endpoint resource Azure OpenAI Anda
`https://<resource>.openai.azure.com/openai/v1/`, dan nama model yang Anda deploy.
Jangan pernah commit `.env` atau mengirim kredensial penyedia ke server MCP.
Jaga kerahasiaan file; permintaan ke penyedia dapat dikenai biaya.
Penyedia menerima prompt, deskripsi alat, dan hasil alat. Gunakan
contoh yang tidak sensitif dan tinjau kebijakan penanganan data penyedia Anda.

```powershell
python client.py
```

Tinjau nama alat dan argumen yang diusulkan, lalu masukkan `y` untuk menyetujui
pemanggilan tersebut. Penolakan atau input noninteraktif akan gagal secara tertutup tanpa memanggil
alat. Klien mencetak jawaban akhir model ke `Add 2 to 20`. Hasil
perhitungan yang benar adalah `22`, tetapi pilihan kata dan perilaku model dapat bervariasi.

Klien memulai `server.py` melalui stdio, secara eksplisit menemukan
server modern, mengiklankan skema alatnya kepada model, meminta persetujuan sebelum menjalankan alat MCP yang dipilih
alat, lalu mengembalikan hasil alat ke penyedia untuk jawaban akhir.
Nama alat yang tidak dikenal dan argumen JSON yang formatnya salah akan menghasilkan kegagalan secara eksplisit.

## Pemecahan masalah

Jika `OPENAI_` variabel yang diperlukan tidak ada, periksa apakah `.env` ada di
direktori ini dan berisi endpoint, kunci API, serta nama model yang di-deploy. Jika
penyedia menolak permintaan, periksa nilai-nilai tersebut dan ketersediaan
deployment tanpa membagikan kunci Anda.

## Hal yang dipelajari dan diverifikasi

Model memilih alat; klien MCP yang menjalankannya. Skema alat menjelaskan
parameter inputnya. Pertahankan panggilan alat asisten asli dan
`tool_call_id` (pengenal yang menghubungkan hasil dengan panggilan) dalam percakapan dengan penyedia
agar model dapat menggunakan hasilnya, alih-alih menebaknya.

Jalankan [pengujian Python bersama](../../../tests/python/README.md) dari
akar repositori. Mock penyedia luring meminta `add(2, 20)` melalui
klien SDK sungguhan dan memverifikasi bahwa `22` dikembalikan ke penyedia.
Eksekusi cloud langsung memerlukan kredensial penyedia dan model yang di-deploy.

Pola sumber: [klien SDK resmi](https://py.sdk.modelcontextprotocol.io/client/).

## Uji pemahaman Anda

Siapa yang menjalankan alat yang dipilih model? Klien MCP memanggil server MCP,
lalu mengembalikan hasilnya ke model.

## Ringkasan

Klien menjalankan alat yang dipilih model dan mengembalikan hasilnya ke model.

## Berikutnya

Lanjutkan dengan [menggunakan server di VS Code.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->