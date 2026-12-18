# Men-debug dengan MCP Inspector

Pelajaran ini mengacu pada [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula. **Perkiraan waktu:** 30–45 menit, tidak termasuk penyiapan.
**Prasyarat:** [Server pertama Anda](../01-first-server/README.md) dan
[HTTP yang Dapat Dialirkan](../06-http-streaming/README.md).

**Perjalanan:** [Sebelumnya: HTTP yang Dapat Dialirkan](../06-http-streaming/README.md) |
[Berikutnya: keamanan MCP](../../02-Security/README.md).

> [!NOTE]
> Contoh jaringan dalam panduan ini menggunakan **HTTP yang Dapat Dialirkan** sebagai transport
> (`--transport http`) dan `/mcp` endpoint. HTTP+SSE lama
> sebagai transport (`/sse` endpoint) telah ditandai usang dalam spesifikasi MCP `2025-03-26`; gunakan
> `--transport sse` hanya untuk menguji server lama yang belum bermigrasi.

MCP Inspector **MCP Inspector** adalah alat penelusuran kesalahan penting yang memungkinkan Anda menguji dan memecahkan masalah server MCP secara interaktif tanpa memerlukan aplikasi host AI lengkap. Anggap saja sebagai "Postman untuk MCP" - alat ini menyediakan antarmuka visual untuk mengirim permintaan, melihat respons, dan memahami perilaku server Anda.

## Yang akan Anda pelajari

Hubungkan Inspector ke server, periksa alat dan responsnya, serta gunakan detail
kesalahan untuk memecahkan masalah permintaan.

## Mengapa Menggunakan MCP Inspector?

Saat membangun server MCP, Anda sering menghadapi tantangan berikut:

- **"Apakah server saya benar-benar berjalan?"** - Inspector menampilkan status koneksi
- **"Apakah alat saya terdaftar dengan benar?"** - Inspector mencantumkan semua alat yang tersedia
- **"Bagaimana format responsnya?"** - Inspector menampilkan respons JSON lengkap
- **"Mengapa alat ini tidak berfungsi?"** - Inspector menampilkan pesan kesalahan terperinci

## Prasyarat

- Node.js 26.14.0 LTS (digunakan untuk pemeriksaan baris perintah)
- npm (disertakan bersama Node.js)
- Server MCP untuk diuji (lihat [Modul 3.1 - Server Pertama](../01-first-server/README.md))

## Instalasi

Inspector 2.17.0 terdampak oleh [advisori keamanan upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Gunakan rilis 2.18.0 yang telah ditambal.

Perintah ini memerlukan Inspector 2.18.0 yang tersedia di registri npm Anda.
Jika registri tidak menemukan versi tersebut, gunakan
[petunjuk membangun dari sumber](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
sebagai alternatif khusus CLI, bukan menggantinya dengan versi yang lebih lama.

### Opsi 1: Jalankan dengan npx (Direkomendasikan untuk Pengujian Cepat)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Opsi 2: Instal Secara Global

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Opsi 3: Tambahkan ke Proyek Anda

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Tambahkan ke `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Menghubungkan ke Server Anda

Pilih era protokol **modern** di UI. Perintah CLI harus menyertakan
`--protocol-era modern`; nilai default untuk target ad hoc bisa berupa legacy.
Alternatif membangun dari sumber di atas hanya berlaku untuk CLI, bukan UI web.

Untuk contoh lokal lengkap, ikuti
[panduan server pertama TypeScript](../01-first-server/solution/typescript/README.md):
instal dan bangun, lalu gunakan perintah CLI Inspector untuk mencantumkan `add`
alat. Perintah di bawah menggunakan jalur server contoh; ganti dengan jalur
untuk server Anda sendiri.

### Server stdio (Proses Lokal)

Untuk server yang berkomunikasi melalui input standar/dan output:

Inspector memulai server dengan lingkungan minimal, sehingga variabel shell
tidak diteruskan secara otomatis. Gunakan `-e` hanya untuk nilai yang tidak sensitif.
Untuk server yang memerlukan kredensial, gunakan mekanisme kredensial aman
yang sesuai dengan lingkungan Anda, bukan menaruh rahasia dalam argumen.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumen perintah dapat muncul dalam daftar proses dan riwayat shell. Jangan
menaruh kredensial sungguhan di baris perintah.

### Server HTTP yang Dapat Dialirkan (Jaringan)

Untuk server yang berjalan sebagai layanan HTTP:

1. Mulai server Anda terlebih dahulu:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Jalankan Inspector dan hubungkan:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Ikhtisar Antarmuka Inspector

Diagram konseptual berikut mengilustrasikan sesi Inspector; ini bukan
tangkapan layar persis dari UI saat ini:

```
┌─────────────────────────────────────────────────────────────┐
│  MCP Inspector                              [Connected ✅]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │   🔧 Tools  │  │ 📄 Resources│  │ 💬 Prompts  │         │
│  │    (3)      │  │    (2)      │  │    (1)      │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                             │
│  ┌───────────────────────────────────────────────────────┐ │
│  │  📋 Message Log (example ordering)                    │ │
│  │  ─────────────────────────────────────────────────── │ │
│  │  → server/discover                                    │ │
│  │  ← supported versions and capabilities                │ │
│  │  → tools/list                                         │ │
│  │  ← tools (3 tools)                                    │ │
│  └───────────────────────────────────────────────────────┘ │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Menguji Alat

### Mencantumkan Alat yang Tersedia

Skema input menjelaskan parameter yang diterima oleh suatu alat.

1. Klik tab **Alat** di
2. Inspector secara otomatis memanggil `tools/list`
3. Anda akan melihat semua alat yang terdaftar beserta:
   - Nama alat
   - Deskripsi
   - Skema input (parameter)

### Memanggil Alat

1. Pilih alat dari daftar
2. Isi parameter yang diperlukan pada formulir
3. Klik **Jalankan Alat**
4. Lihat respons di panel hasil

**Contoh: Menguji alat kalkulator**

Ini adalah hasil ilustratif; teks persisnya bergantung pada server.

```
Tool: add
Parameters:
  a: 25
  b: 17

Response:
{
  "content": [
    {
      "type": "text",
      "text": "42"
    }
  ]
}
```

### Menelusuri Kesalahan Alat

Saat alat gagal, Inspector menampilkan:

Berikut ini adalah contoh kesalahan protokol. Sebagian kegagalan alat justru
mengembalikan hasil alat dengan `isError: true`.

```
Error Response:
{
  "error": {
    "code": -32602,
    "message": "Invalid params: 'b' is required"
  }
}
```

Kode kesalahan umum:
| Kode | Arti |
|------|---------|
| -32700 | Kesalahan penguraian (JSON tidak valid) |
| -32600 | Permintaan tidak valid |
| -32601 | Metode tidak ditemukan |
| -32602 | Parameter tidak valid |
| -32603 | Kesalahan internal |

---

## Menguji Sumber Daya

### Mencantumkan Sumber Daya

URI mengidentifikasi sumber daya; jenis MIME-nya menjelaskan jenis konten yang
dikembalikan, seperti `application/json`.

1. Klik tab **Sumber Daya** di
2. Inspector memanggil `resources/list`
3. Anda akan melihat:
   - URI sumber daya
   - Nama dan deskripsi
   - Jenis MIME

### Membaca Sumber Daya

1. Pilih sumber daya
2. Klik **Baca Sumber Daya**
3. Lihat konten yang dikembalikan

**Keluaran ilustratif:** Sumber daya dan konten server Anda akan berbeda.

```
Resource: file:///config/settings.json
Content-Type: application/json

{
  "config": {
    "debug": true,
    "maxConnections": 10
  }
}
```

---

## Menguji Prompt

### Mencantumkan Prompt

1. Klik tab **Prompt** di
2. Inspector memanggil `prompts/list`
3. Lihat templat prompt yang tersedia

### Mendapatkan Prompt

1. Pilih prompt
2. Isi argumen yang diperlukan
3. Klik **Dapatkan Prompt**
4. Lihat pesan prompt yang dirender

---

## Analisis Log Pesan

Log pesan menampilkan pesan protokol MCP. `2026-07-28` tidak memiliki
`initialize` jabat tangan, dan tidak ada permintaan yang harus dikirim lebih dahulu. Setiap server WAJIB
mengimplementasikan `server/discover`; klien BOLEH memanggilnya, atau BOLEH mengirim
permintaan biasa terlebih dahulu, karena setiap permintaan membawa versi dan kapabilitasnya sendiri
di dalam `_meta`.

Dua transkrip di bawah ini adalah **contoh dua urutan yang valid**, bukan aturan
yang diikuti Inspector atau klien lainnya. Transkrip ini disingkat: metadata permintaan wajib dan konten dihilangkan demi kemudahan pembacaan. Gunakan
yang lengkap
[contoh HTTP manual](../08-testing/README.md#manual-testing) untuk permintaan mentah.

**Contoh A: klien ini melakukan penemuan terlebih dahulu.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Contoh B: klien ini melewati penemuan.** `tools/list` adalah permintaan modern pertama
dan berhasil:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Langkah `first-request-without-discovery` dalam transkrip wire bersama
[3.17](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) memeriksa
Contoh B terhadap server nyata. Jalankan dengan
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Hal yang Perlu Diperhatikan

- **Permintaan/pasangan respons**: Setiap `→` harus memiliki pasangan yang cocok `←`
- **Pesan kesalahan**: Cari `"error"` dalam respons
- **Waktu**: Jeda yang lama mungkin menunjukkan masalah kinerja
- **Versi protokol**: Setiap permintaan `_meta` menyatakan versi dari server di dalam `supportedVersions`; versi yang tidak didukung akan menghasilkan kesalahan `-32022`

---

## Integrasi VS Code

Anda dapat menjalankan Inspector langsung dari VS Code:

### Menggunakan launch.json

Buka contoh [server pertama TypeScript yang telah dibangun](../01-first-server/solution/typescript/README.md)
sebagai ruang kerja VS Code. Konfigurasi berikut menggunakan
`build/index.js`; bangun contoh terlebih dahulu.

Pertama, buat token acak baru `MCP_INSPECTOR_API_TOKEN` di lingkungan
yang digunakan untuk memulai VS Code. Misalnya, di shell yang menyediakan Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Mulai VS Code dari lingkungan tersebut agar tugas dan konfigurasi peluncurannya
mewarisi nilai yang sama. Jangan bagikan token.

Tambahkan ke `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Debug with MCP Inspector",
      "type": "node",
      "request": "launch",
      "runtimeExecutable": "npx",
      "runtimeArgs": [
        "@modelcontextprotocol/inspector@2.18.0",
        "node",
        "${workspaceFolder}/build/index.js"
      ],
      "console": "integratedTerminal"
    },
    {
      "name": "Open MCP Inspector",
      "type": "chrome",
      "request": "launch",
      "url": "http://localhost:6274/?MCP_INSPECTOR_API_TOKEN=${env:MCP_INSPECTOR_API_TOKEN}",
      "preLaunchTask": "Start MCP Inspector"
    }
  ]
}
```

### Menggunakan Tugas

Tambahkan ke `.vscode/tasks.json`:

```json
{
  "version": "2.0.0",
  "tasks": [
    {
      "label": "Start MCP Inspector",
      "type": "shell",
      "command": "npx @modelcontextprotocol/inspector@2.18.0 node ${workspaceFolder}/build/index.js",
      "options": {
        "env": {
          "MCP_INSPECTOR_API_TOKEN": "${env:MCP_INSPECTOR_API_TOKEN}",
          "MCP_AUTO_OPEN_ENABLED": "false"
        }
      },
      "isBackground": true,
      "problemMatcher": {
        "pattern": {
          "regexp": "^$"
        },
        "background": {
          "activeOnStart": true,
          "beginsPattern": "Starting MCP inspector",
          "endsPattern": "is up and running"
        }
      }
    }
  ]
}
```

Tugas dan browser menggunakan token yang sama, yang disediakan melalui lingkungan. Tugas menonaktifkan
jendela browser Inspector sendiri; tugas `endsPattern` menunggu pesan siap dari layanan
. Rahasiakan token dan URL lokal.

---

## Skenario Penelusuran Kesalahan Umum

### Skenario 1: Server Tidak Mau Terhubung

**Gejala:** Inspector menampilkan "Terputus" atau macet pada "Menghubungkan..."

**Daftar periksa:**
1. ✅ Apakah perintah server sudah benar?
2. ✅ Apakah semua dependensi sudah terpasang?
3. ✅ Apakah jalur server absolut atau relatif terhadap direktori saat ini?
4. ✅ Apakah variabel lingkungan yang diperlukan sudah diatur?

**Langkah penelusuran kesalahan:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Skenario 2: Alat Tidak Muncul

**Gejala:** Tab Alat menampilkan daftar kosong

**Kemungkinan penyebab:**
1. Alat tidak terdaftar selama inisialisasi server
2. Server mengalami crash setelah dimulai
3. `tools/list` handler mengembalikan array kosong

**Langkah penelusuran kesalahan:**
1. Periksa log pesan untuk mengetahui respons `tools/list` respons
2. Tambahkan pencatatan ke kode pendaftaran alat
3. Pastikan `@mcp.tool()` dekorator tersedia (Python)

### Skenario 3: Alat Mengembalikan Kesalahan

**Gejala:** Pemanggilan alat mengembalikan respons kesalahan

**Pendekatan penelusuran kesalahan:**
1. Baca pesan kesalahan dengan saksama
2. Pastikan jenis parameter cocok dengan skema
3. Tambahkan try/catch dengan pesan kesalahan terperinci
4. Periksa log server untuk jejak tumpukan

**Contoh penanganan kesalahan yang ditingkatkan:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Skenario 4: Konten Sumber Daya Kosong

**Gejala:** Sumber daya dikembalikan, tetapi kontennya kosong atau null

**Daftar periksa:**
1. ✅ Jalur berkas atau URI sudah benar
2. ✅ Server memiliki izin untuk membaca sumber daya
3. ✅ Konten sumber daya dikembalikan dengan benar

---

## Fitur Inspector Lanjutan

### Header Khusus (HTTP dan SSE)

Perintah ini menggunakan token contoh. Hindari memberikan kredensial sungguhan di
baris perintah, karena proses lain atau riwayat shell dapat mengeksposnya.

```bash
# Web UI, preconfigured for an SSE server
npx @modelcontextprotocol/inspector@2.18.0 \
  --transport sse \
  --server-url http://localhost:8080/sse \
  --header "Authorization: Bearer your-token"

# CLI mode against a Streamable HTTP server
npx @modelcontextprotocol/inspector@2.18.0 --cli http://localhost:8080/mcp \
  --transport http \
  --header "Authorization: Bearer your-token" \
  --protocol-era modern \
  --method tools/list
```

### Jejak Tumpukan untuk Kesalahan Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (atau `DEBUG`) membuat Inspector mencetak jejak tumpukan lengkap saat terjadi kegagalan. Untuk melihat aktivitas server Anda, periksa keluaran stderr-nya, yang ditampilkan Inspector di UI web, serta pesan di panel riwayat.

### Merekam Sesi

Inspector dapat mengekspor log pesan untuk dianalisis nanti:
1. Klik **Ekspor Log** di panel pesan
2. Simpan berkas JSON
3. Sebelum membagikannya, hapus kredensial, token, data pribadi, dan informasi
   sensitif lainnya dari log.

---

## Praktik Terbaik

1. **Uji sejak awal dan sesering mungkin** - Gunakan Inspector selama pengembangan, bukan hanya saat terjadi masalah
2. **Mulai dari yang sederhana** - Uji konektivitas dasar sebelum pemanggilan alat yang rumit
3. **Periksa skema** - Banyak kesalahan disebabkan oleh ketidakcocokan jenis parameter
4. **Baca pesan kesalahan** - Kesalahan MCP biasanya memberikan penjelasan
5. **Biarkan Inspector tetap terbuka** - Alat ini membantu menemukan masalah selama Anda mengembangkan

---

## Ringkasan

Inspector membantu Anda menemukan dan memanggil fitur server serta menyelidiki
respons. Gunakan mode protokol modern untuk contoh dalam pelajaran ini.

## Uji pemahaman Anda

1. Apa yang ditampilkan Inspector saat Anda mencantumkan alat?
2. Apakah pemanggilan alat lokal yang berhasil membuktikan bahwa penerapan jarak jauh aman?

Daftar alat menjelaskan alat yang tersedia di server. Pemanggilan yang berhasil membantu
memeriksa perilaku, tetapi tidak memastikan keamanan penerapan jarak jauh.

## Berikutnya

Lanjutkan ke [keamanan MCP](../../02-Security/README.md). Kemudian pelajari
[autentikasi sederhana](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), dan
[keamanan Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Setelah itu, kembali ke [pengujian](../08-testing/README.md) dan
[penerapan](../09-deployment/README.md).

---

## Sumber Daya Tambahan

- [Repositori GitHub MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Spesifikasi MCP - Pesan Protokol](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Spesifikasi JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->