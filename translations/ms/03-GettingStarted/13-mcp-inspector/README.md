# Penyahpepijatan dengan MCP Inspector

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula. **Anggaran masa:** 30–45 minit, tidak termasuk persediaan.
**Prasyarat:** [Pelayan pertama anda](../01-first-server/README.md) dan
[HTTP Boleh Strim](../06-http-streaming/README.md).

**Perjalanan:** [Sebelumnya: HTTP Boleh Strim](../06-http-streaming/README.md) |
[Seterusnya: keselamatan MCP](../../02-Security/README.md).

> [!NOTE]
> Contoh rangkaian dalam panduan ini menggunakan pengangkutan **HTTP Boleh Strim** dan titik akhir
> (`--transport http`) pelayan `/mcp` . Pengangkutan HTTP+SSE yang lebih lama
> titik akhir (`/sse` titik akhir) telah ditamatkan dalam spesifikasi MCP `2025-03-26`; gunakan
> `--transport sse` hanya untuk menguji pelayan legasi yang belum berhijrah.

Alat **MCP Inspector** ialah alat penyahpepijatan penting yang membolehkan anda menguji dan menyelesaikan masalah pelayan MCP secara interaktif tanpa memerlukan aplikasi hos AI yang lengkap. Anggapnya sebagai “Postman untuk MCP” — ia menyediakan antara muka visual untuk menghantar permintaan, melihat respons dan memahami tingkah laku pelayan anda.

## Perkara yang akan anda pelajari

Sambungkan Inspector kepada pelayan, periksa alat dan responsnya, serta gunakan butiran ralat
untuk menyelesaikan masalah permintaan.

## Mengapa Menggunakan MCP Inspector?

Semasa membina pelayan MCP, anda mungkin menghadapi cabaran berikut:

- **"Adakah pelayan saya sebenarnya sedang berjalan?"** — Inspector menunjukkan status sambungan
- **"Adakah alat saya didaftarkan dengan betul?"** — Inspector menyenaraikan semua alat yang tersedia
- **"Apakah format responsnya?"** — Inspector memaparkan respons JSON penuh
- **"Mengapa alat ini tidak berfungsi?"** — Inspector menunjukkan mesej ralat terperinci

## Prasyarat

- Node.js 26.14.0 LTS (digunakan untuk pemeriksaan baris perintah)
- npm (disertakan bersama Node.js)
- Pelayan MCP untuk diuji (lihat [Modul 3.1 - Pelayan Pertama](../01-first-server/README.md))

## Pemasangan

Inspector 2.17.0 terjejas oleh [nasihat keselamatan huluan](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
Sebaliknya, gunakan keluaran 2.18.0 yang telah ditampal.

Arahan ini memerlukan Inspector 2.18.0 tersedia daripada daftar npm anda.
Jika daftar tidak menemui versi itu, gunakan
[arahan binaan daripada sumber](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
sebagai alternatif CLI sahaja, bukannya menggantikannya dengan versi yang lebih lama.

### Pilihan 1: Jalankan dengan npx (Disyorkan untuk Ujian Pantas)

```bash
npx @modelcontextprotocol/inspector@2.18.0
```

### Pilihan 2: Pasang Secara Global

```bash
npm install -g @modelcontextprotocol/inspector@2.18.0
mcp-inspector
```

### Pilihan 3: Tambahkan pada Projek Anda

```bash
cd your-mcp-server-project
npm install --save-dev @modelcontextprotocol/inspector@2.18.0
```

Tambahkan pada `package.json`:
```json
{
  "scripts": {
    "inspector": "mcp-inspector"
  }
}
```

---

## Menyambung kepada Pelayan Anda

Pilih era protokol **moden** dalam UI. Perintah CLI mesti menyertakan
`--protocol-era modern`; sasaran ad hoc menggunakan legasi secara lalai.
Alternatif binaan daripada sumber di atas meliputi CLI, bukan UI web.

Untuk contoh setempat yang lengkap, ikuti
[panduan pelayan pertama TypeScript](../01-first-server/solution/typescript/README.md):
pasang dan binanya, kemudian gunakan perintah CLI Inspector untuk menyenaraikan `add`
alat tersebut. Arahan di bawah menggunakan laluan pelayan pemegang tempat; gantikannya dengan laluan
untuk pelayan anda sendiri.

### Pelayan stdio (Proses Setempat)

Untuk pelayan yang berkomunikasi melalui input standard/output:

Inspector memulakan pelayan dengan persekitaran minimum, jadi pemboleh ubah shell
tidak dimajukan secara automatik. Gunakan `-e` hanya untuk nilai yang tidak sensitif.
Bagi pelayan yang memerlukan kelayakan, gunakan mekanisme kelayakan selamat
yang sesuai dengan persekitaran anda, bukannya meletakkan rahsia dalam argumen.

```bash
# Python server
npx @modelcontextprotocol/inspector@2.18.0 python -m your_server_module

# Node.js server
npx @modelcontextprotocol/inspector@2.18.0 node ./build/index.js

# With a non-sensitive environment variable for the server (-e is repeatable)
npx @modelcontextprotocol/inspector@2.18.0 -e LOG_LEVEL=info python server.py
```

Argumen perintah mungkin kelihatan dalam senarai proses dan sejarah shell. Jangan
letakkan kelayakan sebenar pada baris perintah.

### Pelayan HTTP Boleh Strim (Rangkaian)

Untuk pelayan yang berjalan sebagai perkhidmatan HTTP:

1. Mulakan pelayan anda dahulu:
   ```bash
   python server.py  # Streamable HTTP endpoint at http://localhost:8080/mcp
   ```

2. Lancarkan Inspector dan sambung:
   ```bash
   # Streamable HTTP server
   npx @modelcontextprotocol/inspector@2.18.0 --transport http --server-url http://localhost:8080/mcp

   # Legacy HTTP+SSE server (only exposes /sse)
   npx @modelcontextprotocol/inspector@2.18.0 --transport sse --server-url http://localhost:8080/sse
   ```

---

## Gambaran Keseluruhan Antara Muka Inspector

Rajah konseptual berikut menggambarkan sesi Inspector; ia bukan
tangkapan skrin tepat bagi UI semasa:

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

### Menyenaraikan Alat yang Tersedia

Skema input menerangkan parameter yang diterima oleh sesuatu alat.

1. Klik tab **Alat** tab
2. Inspector memanggil secara automatik `tools/list`
3. Anda akan melihat semua alat yang didaftarkan berserta:
   - Nama alat
   - Penerangan
   - Skema input (parameter)

### Memanggil Alat

1. Pilih alat daripada senarai
2. Isi parameter yang diperlukan dalam borang
3. Klik **Jalankan Alat**
4. Lihat respons dalam panel hasil

**Contoh: Menguji alat kalkulator**

Ini ialah hasil ilustrasi; teks tepatnya bergantung pada pelayan.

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

### Menyahpepijat Ralat Alat

Apabila alat gagal, Inspector menunjukkan:

Berikut ialah ralat protokol ilustrasi. Sesetengah kegagalan alat sebaliknya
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

Kod ralat lazim:
| Kod | Maksud |
|------|---------|
| -32700 | Ralat penghuraian (JSON tidak sah) |
| -32600 | Permintaan tidak sah |
| -32601 | Kaedah tidak ditemui |
| -32602 | Parameter tidak sah |
| -32603 | Ralat dalaman |

---

## Menguji Sumber

### Menyenaraikan Sumber

URI mengenal pasti sumber; jenis MIME-nya menerangkan jenis kandungan yang
dikembalikan, seperti `application/json`.

1. Klik tab **Sumber** tab
2. Inspector memanggil `resources/list`
3. Anda akan melihat:
   - URI sumber
   - Nama dan penerangan
   - Jenis MIME

### Membaca Sumber

1. Pilih sumber
2. Klik **Baca Sumber**
3. Lihat kandungan yang dikembalikan

**Output ilustrasi:** Sumber dan kandungan pelayan anda mungkin berbeza.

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

## Menguji Gesaan

### Menyenaraikan Gesaan

1. Klik tab **Gesaan** tab
2. Inspector memanggil `prompts/list`
3. Lihat templat gesaan yang tersedia

### Mendapatkan Gesaan

1. Pilih gesaan
2. Isi apa-apa argumen yang diperlukan
3. Klik **Dapatkan Gesaan**
4. Lihat mesej gesaan yang dipaparkan

---

## Analisis Log Mesej

Log mesej menunjukkan mesej protokol MCP. `2026-07-28` tidak mempunyai
`initialize` jabat tangan, dan tiada permintaan perlu dibuat terlebih dahulu. Setiap pelayan MESTI
melaksanakan `server/discover`; klien BOLEH memanggilnya atau BOLEH menghantar permintaan biasa
terlebih dahulu, kerana setiap permintaan membawa versi dan keupayaannya sendiri
dalam `_meta`.

Kedua-dua transkrip di bawah ialah **contoh dua susunan yang sah**, bukan peraturan
yang dipatuhi oleh Inspector atau mana-mana klien lain. Transkrip ini diringkaskan: metadata permintaan dan kandungan wajib digugurkan demi kebolehbacaan.
Gunakan contoh HTTP manual yang lengkap
[manual HTTP](../08-testing/README.md#manual-testing) untuk permintaan mentah.

**Contoh A: klien ini membuat penemuan dahulu.**

```
14:32:01 → {"jsonrpc":"2.0","id":1,"method":"server/discover",...}
14:32:01 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","supportedVersions":["2026-07-28"],...}}
14:32:02 → {"jsonrpc":"2.0","id":2,"method":"tools/list",...}
14:32:02 ← {"jsonrpc":"2.0","id":2,"result":{"resultType":"complete","tools":[...],...}}
14:32:05 → {"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add",...}}
14:32:05 ← {"jsonrpc":"2.0","id":3,"result":{"resultType":"complete","content":[...]}}
```

**Contoh B: klien ini melangkau penemuan.** `tools/list` ialah permintaan moden pertama
dan ia berjaya:

```text
14:40:10 → {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{}}}}
14:40:10 ← {"jsonrpc":"2.0","id":1,"result":{"resultType":"complete","tools":[...]}}
```

Langkah `first-request-without-discovery` dalam
[transkrip wayar 3.17 yang dikongsi](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) menyemak
Contoh B terhadap pelayan sebenar. Jalankannya dengan
`python 03-GettingStarted/17-stateless-core/test_transcript.py -- python 03-GettingStarted/17-stateless-core/solution/python/server.py`.

### Perkara yang Perlu Diperhatikan

- **Permintaan/pasangan respons**: Setiap `→` sepatutnya mempunyai padanan `←`
- **Mesej ralat**: Cari `"error"` dalam respons
- **Masa**: Jurang yang besar mungkin menunjukkan masalah prestasi
- **Versi protokol**: Medan `_meta` setiap permintaan mengisytiharkan versi daripada pelayan `supportedVersions`; versi yang tidak disokong mengembalikan ralat `-32022`

---

## Integrasi VS Code

Anda boleh menjalankan Inspector terus daripada VS Code:

### Menggunakan launch.json

Buka sampel [pelayan pertama TypeScript](../01-first-server/solution/typescript/README.md)
sebagai ruang kerja VS Code. Konfigurasi berikut menggunakan
`build/index.js`; bina sampel itu terlebih dahulu.

Mula-mula, jana `MCP_INSPECTOR_API_TOKEN` rawak yang baharu dalam persekitaran
yang digunakan untuk memulakan VS Code. Contohnya, dalam shell yang menyediakan Node.js:

```sh
export MCP_INSPECTOR_API_TOKEN="$(node -e 'console.log(require("crypto").randomBytes(32).toString("hex"))')"
```

Mulakan VS Code daripada persekitaran itu supaya tugas dan konfigurasi pelancarannya
mewarisi nilai yang sama. Jangan kongsi token tersebut.

Tambahkan pada `.vscode/launch.json`:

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

Tambahkan pada `.vscode/tasks.json`:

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

Tugas dan pelayar menggunakan token sama yang dibekalkan oleh persekitaran. Tugas itu mematikan
tetingkap pelayar Inspector sendiri; ia `endsPattern` menunggu perkhidmatan web
memaparkan mesej sedia. Pastikan token dan URL setempat dirahsiakan.

---

## Senario Penyahpepijatan Lazim

### Senario 1: Pelayan Tidak Dapat Disambungkan

**Gejala:** Inspector menunjukkan “Terputus sambungan” atau tersekat pada “Menyambung...”

**Senarai semak:**
1. ✅ Adakah perintah pelayan betul?
2. ✅ Adakah semua kebergantungan dipasang?
3. ✅ Adakah laluan pelayan mutlak atau relatif kepada direktori semasa?
4. ✅ Adakah pemboleh ubah persekitaran yang diperlukan telah ditetapkan?

**Langkah penyahpepijatan:**
```bash
# Test server manually first
python -c "import your_server_module; print('OK')"

# Start the server and check for import errors; stop it with Ctrl+C
python -m your_server_module

# Verify MCP SDK is installed
pip show mcp
```

### Senario 2: Alat Tidak Dipaparkan

**Gejala:** Tab Alat menunjukkan senarai kosong

**Kemungkinan punca:**
1. Alat tidak didaftarkan semasa pemulaan pelayan
2. Pelayan ranap selepas dimulakan
3. `tools/list` pengendali memulangkan tatasusunan kosong

**Langkah penyahpepijatan:**
1. Semak log mesej untuk `tools/list` respons
2. Tambahkan pengelogan pada kod pendaftaran alat anda
3. Sahkan bahawa `@mcp.tool()` penghias telah disertakan (Python)

### Senario 3: Alat Mengembalikan Ralat

**Gejala:** Panggilan alat mengembalikan respons ralat

**Pendekatan penyahpepijatan:**
1. Baca mesej ralat dengan teliti
2. Semak sama ada jenis parameter sepadan dengan skema
3. Tambahkan try/catch dengan mesej ralat terperinci
4. Semak log pelayan untuk jejak tindanan

**Contoh pengendalian ralat yang dipertingkatkan:**

```python
from mcp.server.mcpserver.exceptions import ToolError

@mcp.tool()
def divide(a: float, b: float) -> float:
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b
```

### Senario 4: Kandungan Sumber Kosong

**Gejala:** Sumber dikembalikan tetapi kandungannya kosong atau null

**Senarai semak:**
1. ✅ Laluan fail atau URI betul
2. ✅ Pelayan mempunyai kebenaran untuk membaca sumber
3. ✅ Kandungan sumber dikembalikan dengan betul

---

## Ciri Inspector Lanjutan

### Pengepala Tersuai (HTTP dan SSE)

Arahan ini menggunakan token pemegang tempat. Elakkan menghantar kelayakan sebenar pada
baris perintah, tempat proses lain atau sejarah shell mungkin mendedahkannya.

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

### Jejak Tindanan untuk Ralat Inspector

```bash
MCP_DEBUG=1 npx @modelcontextprotocol/inspector@2.18.0 python server.py
```

`MCP_DEBUG` (atau `DEBUG`) menyebabkan Inspector mencetak jejak tindanan penuh apabila gagal. Untuk melihat tindakan pelayan anda, perhatikan output stderr-nya, yang dipaparkan oleh Inspector dalam UI web, serta mesej dalam panel sejarah.

### Merakam Sesi

Inspector boleh mengeksport log mesej untuk analisis kemudian:
1. Klik **Eksport Log** dalam panel mesej
2. Simpan fail JSON
3. Sebelum berkongsi, buang kelayakan, token, data peribadi dan maklumat
   sensitif lain daripada log.

---

## Amalan Terbaik

1. **Uji lebih awal dan dengan kerap** — Gunakan Inspector semasa pembangunan, bukan hanya apabila berlaku masalah
2. **Mulakan dengan mudah** — Uji sambungan asas sebelum panggilan alat yang rumit
3. **Semak skema** — Banyak ralat berpunca daripada ketidakpadanan jenis parameter
4. **Baca mesej ralat** — Ralat MCP biasanya memberikan penerangan yang jelas
5. **Pastikan Inspector terbuka** — Ia membantu mengesan masalah semasa anda membangun

---

## Ringkasan

Inspector membantu anda menemui dan memanggil ciri pelayan serta menyiasat
respons. Gunakan mod protokol moden untuk contoh dalam pelajaran ini.

## Uji pemahaman anda

1. Apakah yang ditunjukkan oleh Inspector apabila anda menyenaraikan alat?
2. Adakah panggilan alat setempat yang berjaya membuktikan bahawa penggunaan jauh adalah selamat?

Senarai alat menerangkan alat yang tersedia pada pelayan. Panggilan yang berjaya membantu
menyemak tingkah laku, tetapi tidak membuktikan keselamatan penggunaan jauh.

## Langkah Seterusnya

Teruskan ke [keselamatan MCP](../../02-Security/README.md). Kemudian ikuti
[pengesahan ringkas](../11-simple-auth/README.md),
[OAuth](../../05-AdvancedTopics/mcp-oauth2-demo/README.md), dan
[keselamatan Microsoft Entra](../../05-AdvancedTopics/mcp-security-entra/README.md).
Selepas itu, kembali kepada [pengujian](../08-testing/README.md) dan
[penggunaan](../09-deployment/README.md).

---

## Sumber Tambahan

- [Repositori GitHub MCP Inspector](https://github.com/modelcontextprotocol/inspector)
- [Spesifikasi MCP - Mesej Protokol](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Spesifikasi JSON-RPC 2.0](https://www.jsonrpc.org/specification)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->