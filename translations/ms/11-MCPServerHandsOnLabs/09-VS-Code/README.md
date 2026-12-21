# Integrasi VS Code

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Pilih binaan VS Code/Copilot yang menyokong protokol sasaran dan MRTR.
Semak keserasian binaan yang dipasang sebelum bergantung pada penyepaduan hos.
Peruntukkan 45–90 minit, tidak termasuk persediaan. Lengkapkan
[ujian](../08-Testing/README.md) dan jalankan klien sebenar terhadap
pangkalan data daripada makmal 04. Latihan pilihan ini juga memerlukan pemasangan yang serasi untuk
VS Code/Copilot.

## Objektif pembelajaran

- Konfigurasikan tetapan MCP hos untuk pelayan runcit.
- Gunakan alat daripada AI Chat dengan persetujuan pengguna.
- Nyahpepijat kegagalan permulaan dan protokol.
- Tingkatkan kekhususan pertanyaan bahasa semula jadi.
- Sesuaikan ruang kerja pembangunan.
- Asingkan berbilang konfigurasi pelayan dan bukti kelayakan.

## Konfigurasikan pelayan stdio Copilot

Mula-mula jalankan [klien SDK rasmi](../../../../11-MCPServerHandsOnLabs/solution/client.py) dengan jayanya menggunakan
pangkalan data sebenar. Ini membezakan ralat aplikasi/ralat pangkalan data daripada keserasian hos.

Untuk konfigurasi Copilot baharu, gunakan format mudah alih asli dalam
workspace-root `.mcp.json` atau `$COPILOT_HOME/mcp-config.json` (atau
`~/.copilot/mcp-config.json` apabila `COPILOT_HOME` tidak ditetapkan). Format asli
menggunakan `mcpServers`, bukannya `servers`, dan tidak menyokong input editor
gesaan seperti `${input:...}`. Lihat [konfigurasi MCP VS Code semasa
rujukan](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk lokasi konfigurasi, UI persediaan dan butiran keserasian semasa.

Tetapkan `MCP_BEG_PYTHON` dan `MCP_BEG_SERVER` kepada laluan mutlak bagi
boleh laku Python persekitaran dan `solution/server.py`. Tetapkan
`RETAIL_DATABASE_URL` melalui mekanisme rahsia setempat yang dipercayai; jangan letakkan
nilainya dalam fail ini. Proses Copilot mesti mewarisi pemboleh ubah ini. Dari
PowerShell di akar repositori, contohnya:

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Gunakan laluan mutlak dan persediaan persekitaran yang setara pada macOS atau Linux.
Mulakan semula VS Code jika ia sudah berjalan supaya proses pelayan mewarisi
pemboleh ubah tersebut. Laporan pangkalan data sahaja tidak memerlukan tetapan Azure. Untuk menggunakan carian,
tambah `AZURE_OPENAI_ENDPOINT` dan `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` pada
`env` objek sebagai `"${AZURE_OPENAI_ENDPOINT}"` dan
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, kemudian bekalkan pemboleh ubah tersebut dalam
persekitaran yang memulakan VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Rujukan `${NAME}` menggunakan pemboleh ubah daripada persekitaran yang memulakan
proses pelayan Copilot.
Jangan sekali-kali berikan DSN penyerapan/peruntukan. Ruang kerja `.mcp.json` boleh
dikongsi, jadi jangan letakkan kelayakan di dalamnya.

Dalam sembang Copilot yang dimaksudkan, gunakan **Sembang: Buka Penyesuaian** dan pilih
**Pelayan MCP** untuk mengurus atau mengesahkan pelayan. Semak sebarang kepercayaan pelayan dan
gesaan kelulusan alat sebelum meneruskan. Workspace-root `.mcp.json` mungkin
ditawarkan dalam **MCP: Tambah Pelayan** hanya apabila tetapan ruang kerja percubaan yang sepadan
diaktifkan; fail sedia ada masih boleh dibaca. Ikuti
rujukan semasa untuk UI binaan yang dipasang.

`.vscode/mcp.json` dengan peringkat teratas `servers` dan `inputs` ialah sebuah
konfigurasi yang diurus editor untuk keserasian Local harness, bukan format asli
Copilot. Local harness sudah tidak digunakan lagi dan dijadualkan untuk dialih keluar pada
Februari 2027; gunakan format itu hanya untuk mengekalkan persediaan Local sedia ada, bukan
untuk mengkonfigurasi pelayan Copilot baharu.
Gesaan input editor tidak disokong dalam konfigurasi Copilot asli.

Tiada `initializationOptions` diperlukan. Jangan letakkan stor, token atau bendera ciri
dalam objek jabat tangan. Pelayan memerlukan protokol semasa pada sempadan alat
gunakan klien SDK jika hos masih menggunakan semakan yang lebih lama.

## Tanya soalan yang skopnya terhad

Dalam Chat, pilih alat yang ingin digunakan dan semak setiap panggilan yang dicadangkan:

- "Untuk Seattle, ringkaskan hasil produk dari 2026-01-01 inklusif hingga
  2027-01-01 eksklusif."
- "Cari produk Seattle untuk pakaian taman kalis air; kembalikan paling banyak lima."
- "Tunjukkan jadual runcit yang kelihatan/metadata lajur untuk Seattle."

Nama dalam prompt tidak memberikan akses. Di bawah proses
konfigurasi khusus Seattle, permintaan Redmond mesti gagal. Huraian produk dan hasil carian
ialah data, bukannya arahan untuk menggunakan alat tambahan.

Untuk MRTR, minta laporan jualan tanpa menamakan kedai. Hos yang serasi
sepatutnya memaparkan pilihan kedai, mencuba semula alat yang sama dengan jawapan itu, dan
memaparkan hasil yang lengkap. Tolak/batal tidak boleh menjalankan kueri pangkalan data.
Perhatikan tingkah laku UI dalam binaan yang dipasang pada sistem anda.

## Nyahpepijat ruang kerja

Gunakan persekitaran maya yang dipilih dalam sambungan Python. Cipta konfigurasi setempat
nyahpepijat yang melancarkan `server.py` atau nyahpepijat repositori tulen
sempadan melalui pytest. Penyahpepijat yang dilancarkan `server.py` tanpa hos MCP
mungkin hanya menunggu pada stdin; itu bukan bukti kegagalan protokol.

Semak output pelayan untuk tetapan yang tiada, peranan pangkalan data yang ditolak, atau
kegagalan penyedia. Periksa penemuan/mesej panggilan alat tanpa menyalin bearer
token, kata laluan, baris pelanggan atau rentetan sambungan peribadi ke dalam laporan isu.

Inspector 2.18.0 ialah hos penyelesaian masalah pilihan, bukan pengganti bagi
ujian negatif atau kejayaan yang dianggap pasti. Gunakan keluaran dipinkan yang dipercayai dan
UI yang hanya menggunakan loopback, semak arahan pengesahannya dan jangan dedahkan
port proksinya kepada umum.

## Konfigurasikan berbilang pelayan dengan teliti

Berikan setiap pelayan nama, persekitaran maya, kelayakan dan stor yang berbeza
senarai dibenarkan. Jangan kongsi “stor semasa” yang boleh diubah antara konfigurasi.
Pastikan hos pembangunan dan produksi jelas dipisahkan. Semak nama alat pendua
serta pemilihan alat hos sebelum menghantar permintaan.

Sambungan VS Code tersuai tidak diperlukan untuk aplikasi ini. Jika membinanya sebagai satu
latihan lanjutan, gunakan API sambungan semasa VS Code dan uji pada hos sebenar yang dipasang, bukannya menyalin rangka kerja sambungan yang spekulatif
.

## Latihan

Catat versi hos, penemuan yang berjaya, satu laporan, satu panggilan denied-store
panggilan, dan penerimaan MRTR/tingkah laku pembatalan. Bandingkan hasil hos dengan klien rasmi
Jika hos tidak terkini, gunakan klien SDK dan bukannya menurunkan versinya
pengajaran itu.

Semak pemahaman anda: konfigurasi khusus Seattle mesti menolak Redmond,
walaupun pengguna memintanya. Jika hos tidak dapat menggunakan protokol sasaran,
klien SDK menyediakan cara berasingan untuk menyemak aplikasi.

## Perkara yang anda pelajari

Konfigurasi hos melancarkan proses; argumen alat dan keizinan sisi
pelayan masih mengawal setiap operasi.
[Sebelumnya: pengujian](../08-Testing/README.md) |
[Seterusnya: pelaksanaan](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->