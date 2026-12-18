# Latihan opsional: pencarian kode lokal melalui stdio

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17** dan **mcp==2.3.0**, seperti dalam
[penyiapan klien Python](../README.md). Anda juga memerlukan Git.

Buat repositori Git sementara, pilih secara eksplisit, lalu gunakan klien MCP
untuk menemukan dan memanggil alat pencarian lokal. Anda tidak memerlukan akun cloud.
Setelah memasang dependensi yang versinya ditetapkan, latihan ini tidak memerlukan akses jaringan.

## Siapkan repositori sementara

Dari direktori ini, pilih sebuah **folder baru yang** kosong. Contoh berikut membuat
folder bernama `lookup-fixture` di dalam direktori sementara sistem Anda dan menyalin
hanya contoh yang disertakan ke dalamnya. Jika jalur tersebut sudah ada, pilih jalur lain.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS atau Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klien menjalankan `server.py` dengan direktori yang dipilih, mengirim
`server/discover`, mencantumkan `find_symbol`, dan memanggilnya untuk `parse_config`.
Hasilnya menunjukkan definisinya di baris 1 dan pemanggilan di baris 6 di dalam
`load_config`Coba edit `example.py` sementara tersebut dan jalankan ulang klien.
Setelah selesai, hapus hanya folder sementara yang Anda buat.

## Pahami batasannya

- Memilih folder bukanlah sandbox. Proses server memiliki izin sistem operasi
  dari pengguna yang menjalankannya. Gunakan folder sementara,
  periksa server apa pun sebelum menjalankannya, dan terapkan isolasi tingkat OS jika diperlukan.
- Fixture ini hanya membaca `example.py` dan tidak membuat indeks atau cache.
  Server pencarian kode lokal lainnya mungkin menulis indeks atau cache. `git init`
  sendiri menulis sebuah `.git` direktori.
- Klien ini tidak terhubung ke model. Klien yang terhubung ke model mungkin mengirim
  baris kode sumber yang dikembalikan ke penyedianya. Tinjau data dan izin sebelum
  mengaktifkan integrasi semacam itu; jangan kirim rahasia.
- Alat ini mengurai sintaks Python tanpa menjalankan file. Alat ini melaporkan pemanggilan
  nama langsung, bukan graf pemanggilan yang lengkap atau terverifikasi: alias, metode,
  pemanggilan dinamis, impor, dan perilaku saat runtime memerlukan analisis terpisah.
  Pemanggilan di dekorator dan nilai bawaan fungsi diatribusikan ke fungsi yang melingkupinya,
  atau ke cakupan modul jika tidak ada fungsi. Alat ini membaca paling banyak 64 KiB
  dan menolak `example.py`.

Jalankan [pengujian Python Modul 03 bersama](../../../../tests/python/README.md)
untuk menguji penemuan, pemanggilan, dan penanganan kesalahan. Sebagai contoh komunitas,
[Sem](https://github.com/Ataraxy-Labs/sem) adalah server pencarian kode sumber terbuka
yang menerapkan gagasan serupa pada repositori nyata. Server ini tidak diwajibkan atau
didukung oleh latihan ini.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->