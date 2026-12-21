# Latihan pilihan: carian kod setempat melalui stdio

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan CPython **3.13.17** dan **mcp==2.3.0**, seperti dalam
[persediaan klien Python](../README.md). Anda juga memerlukan Git.

Cipta repositori Git sementara, pilih repositori itu secara jelas, dan gunakan klien
MCP untuk menemui dan memanggil alat carian setempat. Akaun awan tidak diperlukan.
Selepas memasang kebergantungan yang ditetapkan versinya, latihan ini tidak memerlukan akses rangkaian.

## Sediakan repositori sementara

Daripada direktori ini, pilih satu **baharu dan kosong** folder. Contoh ini mencipta satu
folder bernama `lookup-fixture` di dalam direktori sementara sistem anda dan menyalin
hanya contoh terbina dalam ke dalamnya. Jika laluan itu sudah wujud, pilih yang lain.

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

Klien melancarkan `server.py` dengan direktori yang dipilih, menghantar permintaan sebenar
`server/discover`, menyenaraikan `find_symbol`, dan memanggilnya untuk `parse_config`.
Hasilnya mengenal pasti takrifannya pada baris 1 dan panggilan pada baris 6 di dalam
`load_config`Cuba sunting repositori sementara `example.py` dan jalankan semula klien.
Setelah selesai, alih keluar hanya folder sementara yang anda cipta.

## Fahami batasannya

- Memilih folder bukanlah pengasingan kotak pasir. Proses pelayan mempunyai kebenaran sistem
  pengendalian bagi pengguna yang melancarkannya. Gunakan folder sementara,
  periksa mana-mana pelayan sebelum menjalankannya, dan gunakan pengasingan pada peringkat OS jika perlu.
- Fixture ini hanya membaca `example.py` dan tidak mencipta indeks atau cache.
  Pelayan carian kod setempat yang lain mungkin menulis indeks atau cache. `git init`
  sendiri menulis direktori `.git` .
- Klien ini tidak bersambung kepada model. Klien yang bersambung kepada model mungkin menghantar
  baris sumber yang dikembalikan kepada penyedianya. Semak data dan kebenaran sebelum
  mendayakan penyepaduan sedemikian; jangan hantar rahsia.
- Alat ini menghurai sintaks Python tanpa melaksanakan fail tersebut. Alat ini melaporkan panggilan nama secara langsung,
  bukannya graf panggilan yang lengkap atau disahkan: alias, kaedah,
  panggilan dinamik, import dan tingkah laku masa jalan memerlukan analisis berasingan.
  Panggilan dalam penghias fungsi dan nilai lalai dikaitkan dengan fungsi yang mengandunginya,
  atau dengan skop modul jika tiada fungsi sedemikian. Alat ini membaca paling banyak 64 KiB
  dan menolak laluan pautan simbolik `example.py`.

Jalankan [ujian Python Modul 03 yang dikongsi](../../../../tests/python/README.md)
untuk menguji penemuan, panggilan dan pengendalian ralat. Sebagai contoh komuniti,
[Sem](https://github.com/Ataraxy-Labs/sem) ialah pelayan carian kod sumber terbuka
yang menerapkan idea berkaitan pada repositori sebenar. Latihan ini tidak memerlukannya dan tidak
memberikan pengesahan kepadanya.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->