# Menyiapkan Klien Host MCP Populer

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula; opsional. **Estimasi waktu:** 45–90 menit, tidak termasuk
penyiapan. **Prasyarat:** [Server pertama Anda](../01-first-server/README.md).

**Jalur opsional:** Dari [server pertama Anda](../01-first-server/README.md);
lalu kembali ke [jalur pembelajaran](../README.md#your-learning-path).

> [!NOTE]
> Contoh HTTP dalam panduan ini menggunakan transport **Streamable HTTP** yang disajikan di
> milik server `/mcp` endpoint (misalnya `http://localhost:8080/mcp`). Transport
> HTTP+SSE lama (`/sse` endpoint) sudah tidak digunakan lagi dalam spesifikasi MCP
> `2025-03-26`; gunakan hanya untuk server lama yang belum bermigrasi.
> Contoh `localhost` hanya untuk penggunaan lokal. Server jarak jauh memerlukan HTTPS serta
> autentikasi dan otorisasi yang sesuai.

Panduan ini membahas cara mengonfigurasi dan menggunakan server MCP dengan aplikasi
host AI populer. Setiap host memiliki pendekatan konfigurasinya sendiri. Periksa
dokumentasinya untuk mengetahui dukungan terhadap revisi protokol dan fitur server.

## Yang akan Anda pelajari

Mengenali host dan klien MCP-nya, memilih koneksi lokal atau HTTP, serta
meninjau izin yang diperlukan server sebelum menghubungkannya.

## Apa itu Host MCP?

Sebuah **host MCP** adalah aplikasi AI yang membuat klien MCP untuk setiap
server yang dihubungkannya. Host adalah antarmuka yang Anda gunakan; klien
bertukar pesan dengan server, yang menyediakan alat dan data.

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## Prasyarat

- Server MCP yang akan dihubungkan (lihat [Modul 3.1 - Server Pertama](../01-first-server/README.md))
- Aplikasi host terpasang di sistem Anda
- Pemahaman dasar tentang file konfigurasi JSON

---

## 1. Claude Desktop

**Claude Desktop** adalah aplikasi desktop resmi Anthropic yang mendukung MCP secara bawaan.

### Memasang Claude Desktop

1. Unduh Claude Desktop dari [claude.ai/unduhan](https://claude.ai/download)
2. Pasang dan masuk dengan akun Anthropic Anda

### Mengonfigurasi Claude Desktop

Claude Desktop menggunakan file konfigurasi JSON untuk menentukan server MCP.
Path dan nama server contoh di bawah ini hanyalah placeholder; ganti dengan
perintah untuk server yang telah Anda pasang. Tinjau setiap perintah sebelum menjalankannya.

**Lokasi file konfigurasi:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**Contoh konfigurasi:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### Opsi Konfigurasi

| Kolom | Deskripsi | Contoh |
|-------|-------------|---------|
| `command` | Eksekusi yang akan dijalankan | `"python"`, `"node"`, `"npx"` |
| `args` | Argumen baris perintah | `["-m", "my_server"]` |
| `env` | Variabel lingkungan | `{"API_KEY": "xxx"}` |
| `cwd` | Direktori kerja | `"/path/to/server"` |

> **Server jarak jauh:** `claude_desktop_config.json` meluncurkan server lokal (stdio)
> . Untuk menghubungkan Claude Desktop ke server Streamable HTTP jarak jauh, buka
> **Pengaturan → Konektor → Tambahkan konektor khusus** dan masukkan
> `https://.../mcp` URL-nya. Lihat [Menghubungkan ke server MCP jarak jauh](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Menguji Penyiapan Anda

1. Simpan file konfigurasi
2. Mulai ulang Claude Desktop sepenuhnya (tutup lalu buka kembali)
3. Buka percakapan baru
4. Cari ikon 🔌 yang menunjukkan server terhubung
5. Coba minta Claude menggunakan salah satu alat Anda

### Pemecahan Masalah Claude Desktop

**Server tidak muncul:**
- Periksa sintaks file konfigurasi dengan validator JSON
- Pastikan path perintah sudah benar
- Periksa log Claude Desktop: Bantuan → Tampilkan Log

**Server mogok saat dimulai:**
- Uji server secara manual di terminal terlebih dahulu
- Pastikan variabel lingkungan telah diatur dengan benar
- Pastikan semua dependensi telah terpasang

---

## 2. VS Code dengan GitHub Copilot

VS Code mendukung MCP melalui ekstensi GitHub Copilot Chat.

### Prasyarat VS Code

1. VS Code 1.99+ terpasang
2. Ekstensi GitHub Copilot terpasang
3. Ekstensi GitHub Copilot Chat terpasang

### Mengonfigurasi VS Code

Untuk sesi Copilot baru, ikuti [pelajaran VS Code](../04-vscode/README.md)
dan gunakan konfigurasi Copilot bawaan. Contoh di bawah menggunakan format
lama yang dikelola editor untuk Local harness yang sudah tidak digunakan lagi; entri lama yang memenuhi syarat
dapat diteruskan ke Copilot. Lihat [referensi konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk mengetahui format dan batasan yang berbeda.

**Konfigurasi ruang kerja lama** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

Gunakan `"type": "http"` untuk server yang menggunakan transport Streamable HTTP, dan `"type": "sse"` hanya untuk server yang masih menggunakan transport HTTP+SSE lama.

**Konfigurasi pengguna lama:** entri pengguna yang dikelola editor menggunakan
`servers` format yang sama, misalnya:

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

Lihat [Menggunakan server MCP di VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) untuk semua opsi.

### Menggunakan MCP di VS Code

1. Buka sesi obrolan dan pilih **Copilot** sebagai target sesi.
2. Pilih **Konfigurasikan Alat** di kolom input obrolan untuk melihat alat MCP serta mengaktifkan atau menonaktifkannya
3. Gunakan bahasa alami untuk menjalankan alat: "Hitung 25 * 48 menggunakan kalkulator"

### Pemecahan Masalah VS Code

**Server MCP tidak dimuat:**
- Periksa panel Output → "MCP" untuk melihat log kesalahan
- Muat ulang jendela: Ctrl+Shift+P → "Developer: Reload Window"
- Pastikan server berjalan sendiri terlebih dahulu

---

## 3. Cursor

**Cursor** adalah editor kode yang mengutamakan AI dengan dukungan MCP bawaan.

### Memasang Cursor

1. Unduh Cursor dari [cursor.com](https://cursor.com)
2. Pasang dan masuk

### Mengonfigurasi Cursor

Cursor menggunakan format konfigurasi yang serupa dengan Claude Desktop.

**Lokasi file konfigurasi:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**Contoh konfigurasi:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

Entri `github` menggunakan server MCP jarak jauh resmi GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); paket npm lama `@modelcontextprotocol/server-github` telah diarsipkan dan tidak lagi dipelihara. `${env:GITHUB_PAT}` membaca token akses pribadi GitHub dari lingkungan Anda, sehingga token tidak disimpan di dalam file.

### Menggunakan MCP di Cursor

1. Buka obrolan AI Cursor (Ctrl+L / Cmd+L)
2. Alat MCP otomatis muncul dalam saran
3. Minta AI melakukan tugas menggunakan server yang terhubung

---

## 4. Cline

**Cline** adalah agen pengodean sumber terbuka yang berjalan sebagai ekstensi VS Code, plugin JetBrains, dan alat baris perintah. Semuanya menggunakan dukungan MCP yang sama. Bagian di bawah ini menggunakan CLI.

### Memasang Cline

```bash
npm install -g cline
```

### Mengonfigurasi Cline

Masuk atau konfigurasikan penyedia model terlebih dahulu:

```bash
cline auth
```

Tambahkan server MCP dengan wizard interaktif. Untuk server stdio, semua teks setelah `--` adalah perintah dan argumennya; server jarak jauh menggunakan transport dan URL:

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

Wizard memerlukan terminal interaktif (TTY).

### Menggunakan Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

Lihat `cline --help` dan [cline.bot](https://cline.bot) untuk semua opsi.

---

## 5. Windsurf

**Windsurf** adalah editor kode bertenaga AI lainnya yang mendukung MCP.

### Mengonfigurasi Windsurf

Windsurf kini menjadi bagian dari Devin Desktop, dan penyiapan MCP-nya telah berubah. Server MCP dikonfigurasi dalam file `mcp_config.json` untuk proyek, baik yang (disertakan dalam repositori) maupun untuk pengguna Anda. Lokasi dan format file dijelaskan dalam [dokumentasi MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Transport yang didukung adalah stdio, Streamable HTTP, dan SSE.

---

## Perbandingan Jenis Transport

Periksa dokumentasi terkini host untuk mengetahui transport dan versi protokol
yang didukung. MCP mendefinisikan dua transport standar:

- **stdio** (masukan standar/keluaran) menghubungkan host ke proses lokal yang dijalankannya.
- **Streamable HTTP** dapat menghubungkan ke server lokal atau jarak jauh (endpoint biasanya
  `/mcp`).

HTTP+SSE lama (`/sse`) sudah tidak digunakan lagi. Beberapa host masih menerimanya untuk server
lama, tetapi server baru sebaiknya menggunakan Streamable HTTP.

---

## Pemecahan Masalah Umum

### Server tidak mau dimulai

1. **Uji server secara manual terlebih dahulu:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Periksa path perintah:**
   - Gunakan path absolut jika memungkinkan
   - Pastikan eksekusi berada di PATH Anda

3. **Verifikasi dependensi:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Server terhubung tetapi alat tidak berfungsi

1. **Periksa log server** - Sebagian besar host memiliki opsi pencatatan log
2. **Verifikasi pendaftaran alat** - Gunakan MCP Inspector untuk menguji
3. **Periksa izin** - Beberapa alat memerlukan akses file/dan jaringan

### Variabel lingkungan tidak diteruskan

- Beberapa host menyaring variabel lingkungan
- Gunakan kolom konfigurasi `env` secara eksplisit
- Hindari data sensitif dalam file konfigurasi (gunakan pengelolaan rahasia)

---

## Praktik Terbaik Keamanan

1. **Jangan pernah menyimpan kunci API** dalam file konfigurasi
2. **Gunakan variabel lingkungan** untuk data sensitif
3. **Batasi izin server** hanya pada yang diperlukan
4. **Tinjau kode server** sebelum memberinya akses ke sistem Anda
5. **Gunakan daftar izin** untuk akses sistem file dan jaringan

## Uji pemahaman Anda

Mengapa server perlu ditinjau sebelum ditambahkan ke host? Alat server dapat mengakses
file atau jaringan menggunakan izin yang diberikan di komputer Anda.

## Ringkasan

Host MCP terhubung ke setiap server melalui klien. Pilih transport yang
didukung kedua pihak dan tinjau izin server sebelum menghubungkannya.

---

## Selanjutnya

Kembali ke [jalur pembelajaran](../README.md#your-learning-path). Untuk materi terkait,
lihat [MCP Inspector](../13-mcp-inspector/README.md),
[server pertama Anda](../01-first-server/README.md), atau
[topik lanjutan](../../05-AdvancedTopics/README.md).

---

## Sumber Daya Tambahan

- [Dokumentasi MCP Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Menggunakan server MCP di VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Spesifikasi MCP - Transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [Dokumentasi MCP Cursor](https://cursor.com/docs/context/mcp)
- [Registry Server MCP Resmi](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->