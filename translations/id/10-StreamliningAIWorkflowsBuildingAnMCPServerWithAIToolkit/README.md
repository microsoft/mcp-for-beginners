# Membangun alur kerja MCP dengan Microsoft Foundry Toolkit

Pelajaran sebelumnya: [Modul 07: Pelajaran dari penerapan awal](../07-LessonsfromEarlyAdoption/README.md).
Terapkan konsep MCP-nya pada agen browser, server cuaca, dan alur kerja
Git yang diotorisasi/editor.
Pelajaran ini ditujukan untuk [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini adalah ekstensi **tingkat menengah** dari jalur pemula. Selesaikan
pelajaran sebelumnya tentang klien, server, dan alat MCP terlebih dahulu. Setiap lab memerlukan
**45–90 menit**, di luar penyiapan perangkat lunak, unduhan, dan penyediaan sumber daya
cloud. Lab-lab ini saling berkaitan; halaman Inspector merupakan
referensi opsional yang digunakan di Lab 2–4.

Sebuah **agen** adalah aplikasi yang menggunakan model dan alat untuk menjalankan suatu
tugas. **host** menjalankan agen, klien MCP **klien** menghubungkannya ke sebuah
**server**, dan server menyediakan kapabilitas seperti alat. Alat menjalankan
operasi; sumber daya menyediakan data; prompt menyediakan templat pesan yang dapat digunakan kembali.
Sebuah **deployment** adalah instans model bernama yang disediakan oleh penyedia Anda.
Misalnya, agen Python di lab browser berperan sebagai host, `mcp.Client` berperan sebagai
klien, dan adaptor browser berperan sebagai server.
**stdio** menghubungkan klien dan server lokal melalui input dan output standar.
Streamable HTTP menggunakan permintaan HTTP; `127.0.0.1` adalah alamat loopback
komputer saat ini, bukan alamat jaringan publik.

## Jalur pembelajaran

| Lab | Yang akan dipelajari | Contoh yang dapat dijalankan |
| --- | --- | --- |
| [1: Menjelajahi model dan agen](lab1/README.md) | Membandingkan deployment, merancang prompt, dan mengenali batas/klien/server dan host | Tidak ada server MCP dalam latihan yang hanya menggunakan UI ini |
| [2: Menghubungkan agen browser](lab2/README.md) | Menemukan alat, mengotomatiskan Chromium, dan menerjemahkan panggilan alat ke penyedia model | [Adaptor browser dan agen](lab2/code/README.md) |
| [3: Membangun server cuaca](lab3/README.md) | Menerbitkan alat, sumber daya, dan prompt bertipe; men-debug stdio dan HTTP | [Contoh cuaca](lab3/code/weather_mcp/README.md) |
| [4: Mengotomatiskan alur kerja pengembangan](lab4/README.md) | Mengotorisasi kloning GitHub dan peluncuran editor; menguji tanpa penulisan eksternal | [Contoh/editor Git](lab4/code/github_mcp_server/README.md) |

Video [lokakarya](https://youtu.be/r34Csn3rkeQ) asli dan tangkapan layarnya
dibuat sebelum migrasi ini. Gunakan kode dan perintah yang sudah disertakan, bukan
merekonstruksi berkas templat Toolkit lama.

## Versi dan prasyarat

Dasar yang dapat direproduksi menggunakan CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, serta Inspector opsional **2.18.0** dengan Node.js **26.14.0 LTS**.
Versi yang dipatok untuk penyedia model dan pustaka browser adalah versi yang
telah diuji ketersediaannya, bukan klaim bahwa itulah paket terbaru yang diterbitkan.

Pasang Python dan Git terlebih dahulu. Untuk latihan visual, pasang VS Code,
ekstensi Python dan Python Debugger, serta
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot bersifat opsional. Sumber daya atau kredensial Azure tidak diperlukan untuk alur
browser/dan cuaca default maupun pengujian otomatis.

**Microsoft Foundry** adalah nama produk saat ini. Label UI Toolkit dan
ketersediaan penyedia bergantung pada versi ekstensi dan akun. Nama deployment
model terkait dengan sumber daya Anda; jangan menggantinya dengan nama model dari
tangkapan layar lama. Agen opsional menggunakan
[Azure OpenAI di Microsoft Foundry Models melalui API v1](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
di `/openai/v1/`, bukan endpoint GitHub Models yang sudah dihentikan atau API pratinjau lama.

## Memasang dan menguji seluruh modul

Jalankan perintah PowerShell ini dari direktori ini. Jalur lingkungan virtual yang singkat
menghindari batas maksimum panjang jalur lama Windows pada `pywin32` dependensi.
Gunakan lingkungan baru, bukan interpreter milik proyek lain.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Hasil pengujian seharusnya menunjukkan jumlah pengujian bukan nol dan tanpa kegagalan. Eksekusi default agen akan meluncurkan
Chromium, membuka halaman yang disertakan, dan mencetak `resultType: "complete"` dengan
`structuredContent.title` yang sama dengan `MCP browser lesson`. Agen tidak memanggil model.
Di macOS/dan Linux, gunakan `python3`jalur singkat seperti `/tmp/mcp10-env`dan
lingkungan `bin/python`; prasyarat sistem Linux untuk Playwright mungkin memerlukan
`python -m playwright install --with-deps chromium`.

Berkas lock yang disertakan mencatat versi dependensi dan hash yang tepat. Sebagai
alternatif untuk pip, pasang uv **0.13.10** lalu jalankan:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Ini adalah pelajaran yang dijalankan langsung dari kode sumber, bukan distribusi Python yang terpasang. Jika suatu
host paket tidak tersedia, gunakan mirror yang disetujui atau atasi
masalah TLS; jangan nonaktifkan verifikasi sertifikat. Lihat
[Penyiapan Inspector](inspector/README.md) untuk cara opsional membangun dari sumber.

### Mengubah dependensi

Pastikan `pyproject.toml`, `uv.lock`, dan `requirements.lock` selaras. Setelah melakukan perubahan dependensi
yang disengaja, gunakan versi uv yang didokumentasikan untuk membuat ulang
kedua berkas lock dari direktori ini:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Perbarui dasar versi di atas bila perlu. Alur kerja validasi Sample
memeriksa kesesuaian manifes dengan `uv.lock` serta memastikan persyaratan yang diverifikasi dengan hash cocok dengan ekspor yang dibekukan. Selanjutnya, alur ini menguji kedua jalur instalasi yang didokumentasikan
dalam lingkungan bersih yang terpisah, termasuk pengujian klien HTTP lokal
dan pengujian/server
serta alur halaman lokal default agen browser. Pemeriksaan ini tidak
memverifikasi akses model langsung opsional, login Azure, atau penulisan eksternal ke GitHub.

## Memahami koneksi

Dalam contoh-contoh ini, penemuan memungkinkan klien mempelajari identitas server,
versi yang didukung, dan kapabilitas. Klien menggunakan
`Client(..., mode="2026-07-28")` diikuti oleh
`client.session.send_discover("2026-07-28")`, memvalidasi respons bertipe,
dan menggunakannya. Ini melewati tembolok penemuan sintetis yang diisi dalam
mode versi eksplisit. Langkah ini memeriksa versi yang diiklankan dan tidak pernah
menggunakan `initialize`sebagai fallback. SDK 2.3.0 menangani versi per permintaan, kapabilitas klien,
dan metadata identitas, header HTTP `Mcp-Method`/`Mcp-Name` header, identitas server,
petunjuk tembolok, dan `resultType`. Setiap permintaan HTTP berdiri sendiri;
contoh-contoh ini tidak menggunakan `Mcp-Session-Id`, SSE yang dapat dilanjutkan, atau status koneksi implisit.

Pengujian mencakup rute SDK untuk alat, sumber daya, dan prompt. Pengujian menggunakan
cuaca sintetis, repositori Git lokal sementara, pemanggilan editor yang ditangkap,
serta respons penyedia yang disimulasikan. Pengujian tidak membuat repositori GitHub,
membuka editor, melakukan deployment ke Azure, atau menimbulkan biaya model.

## Menghubungkan dan melakukan deployment dengan aman

Utamakan stdio untuk alat desktop. HTTP hanya terikat ke `127.0.0.1`; daftar izin Host/Origin
diaktifkan. Agen yang di-host di cloud tidak dapat menjangkau alamat loopback
lokal Anda. Server HTTP di lab ini tidak memiliki autentikasi dan bukan
layanan produksi. Jangan mengeksposnya melalui tunnel publik atau mengubah alamat bind
menjadi `0.0.0.0` sebagai jalan pintas.

Untuk penggunaan produksi, terapkan TLS, otorisasi MCP dengan token yang terikat pada audiens,
izin alat per pengguna, daftar izin origin yang eksplisit, kuota, batas waktu,
dan worker yang terisolasi. Jangan teruskan kredensial penyedia ke server MCP atau
menganggap teks halaman/server sebagai otoritas untuk melakukan perubahan. Tinjau
[praktik terbaik keamanan MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
sebelum deployment.

## Pemecahan masalah

- Jika `python --version` bukan 3.13.17, pasang versi tersebut dan buat ulang lingkungan
  sebelum memasang berkas lock.
- Jika Chromium belum terpasang, jalankan kembali perintah `playwright install chromium` tersebut
  dengan `$python` interpreter yang sama dengan yang digunakan untuk menjalankan agen.
- Jika port 3001 sudah digunakan, hentikan server lain sebelum menjalankan
  server berikutnya, atau tetapkan `PORT` dan perbarui URL klien.
- Jika `server/discover` kehabisan waktu, periksa versi Python, lingkungan, dan
  kesalahan server. Eksekusi belum berhasil sampai penemuan selesai.
- Pengujian yang menggunakan fixture tidak membuktikan bahwa penyedia langsung, kloning GitHub,
  atau host desktop berfungsi. Ikuti langkah opsional langsung pada setiap lab secara terpisah.

## Langkah selanjutnya

Mulai dengan [Lab 1](lab1/README.md). Setelah Lab 4, lanjutkan ke
[Modul 11: Praktik langsung lab server MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->