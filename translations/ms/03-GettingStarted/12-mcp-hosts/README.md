# Menyediakan Klien Hos MCP Popular

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula; pilihan. **Anggaran perancangan:** 45–90 minit, tidak termasuk
persediaan. **Prasyarat:** [Pelayan pertama anda](../01-first-server/README.md).

**Laluan pilihan:** Daripada [pelayan pertama anda](../01-first-server/README.md);
kemudian kembali ke [laluan pembelajaran](../README.md#your-learning-path).

> [!NOTE]
> Contoh HTTP dalam panduan ini menggunakan pengangkutan **Streamable HTTP** , disediakan pada
> pada pelayan `/mcp` titik akhir (contohnya `http://localhost:8080/mcp`). Pengangkutan
> HTTP+SSE yang lebih lama (`/sse` titik akhir) telah ditamatkan dalam spesifikasi MCP
> `2025-03-26`; gunakannya hanya untuk pelayan legasi yang belum berhijrah.
> Contoh `localhost` hanya untuk setempat. Pelayan jauh memerlukan HTTPS dan
> pengesahan serta kebenaran yang sewajarnya.

Panduan ini menerangkan cara mengkonfigurasi dan menggunakan pelayan MCP dengan aplikasi hos AI yang popular
. Setiap hos mempunyai pendekatan konfigurasi tersendiri. Semak
dokumentasinya untuk sokongan bagi semakan protokol dan ciri pelayan.

## Perkara yang akan anda pelajari

Kenal pasti hos dan klien MCPnya, pilih sambungan setempat atau HTTP, dan
semak kebenaran yang diperlukan pelayan sebelum menyambung.

## Apakah itu Hos MCP?

Satu **hos MCP** ialah aplikasi AI yang mencipta klien MCP untuk setiap
pelayan yang disambungkannya. Hos ialah antara muka yang anda gunakan; klien
bertukar-tukar mesej dengan pelayan, yang menyediakan alat dan data.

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

- Pelayan MCP untuk disambungkan (lihat [Modul 3.1 - Pelayan Pertama](../01-first-server/README.md))
- Aplikasi hos dipasang pada sistem anda
- Pengetahuan asas tentang fail konfigurasi JSON

---

## 1. Claude Desktop

**Claude Desktop** ialah aplikasi desktop rasmi Anthropic yang menyokong MCP secara natif.

### Pasang Claude Desktop

1. Muat turun Claude Desktop daripada [claude.ai/muat turun](https://claude.ai/download)
2. Pasang dan log masuk dengan akaun Anthropic anda

### Konfigurasikan Claude Desktop

Claude Desktop menggunakan fail konfigurasi JSON untuk mentakrifkan pelayan MCP.
Laluan dan nama pelayan contoh di bawah ialah pemegang tempat; gantikannya dengan
arahan untuk pelayan yang telah anda pasang. Semak setiap arahan sebelum menjalankannya.

**Lokasi fail konfigurasi:**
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

### Pilihan Konfigurasi

| Medan | Penerangan | Contoh |
|-------|-------------|---------|
| `command` | Boleh laksana untuk dijalankan | `"python"`, `"node"`, `"npx"` |
| `args` | Argumen baris perintah | `["-m", "my_server"]` |
| `env` | Pemboleh ubah persekitaran | `{"API_KEY": "xxx"}` |
| `cwd` | Direktori kerja | `"/path/to/server"` |

> **Pelayan jauh:** `claude_desktop_config.json` melancarkan pelayan setempat (stdio)
> . Untuk menyambungkan Claude Desktop kepada pelayan Streamable HTTP jauh, buka
> **Tetapan → Penyambung → Tambah penyambung tersuai** dan masukkan
> `https://.../mcp` URL pelayan. Lihat [Sambung kepada pelayan MCP jauh](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### Menguji Persediaan Anda

1. Simpan fail konfigurasi
2. Mulakan semula Claude Desktop sepenuhnya (keluar dan buka semula)
3. Buka perbualan baharu
4. Cari ikon 🔌 yang menunjukkan pelayan telah disambungkan
5. Cuba minta Claude menggunakan salah satu alat anda

### Penyelesaian Masalah Claude Desktop

**Pelayan tidak muncul:**
- Semak sintaks fail konfigurasi dengan pengesah JSON
- Pastikan laluan arahan betul
- Semak log Claude Desktop: Bantuan → Tunjukkan Log

**Pelayan ranap semasa permulaan:**
- Uji pelayan secara manual dalam terminal terlebih dahulu
- Semak pemboleh ubah persekitaran ditetapkan dengan betul
- Pastikan semua kebergantungan dipasang

---

## 2. VS Code dengan GitHub Copilot

VS Code menyokong MCP melalui sambungan GitHub Copilot Chat.

### Prasyarat VS Code

1. VS Code 1.99+ dipasang
2. Sambungan GitHub Copilot dipasang
3. Sambungan GitHub Copilot Chat dipasang

### Konfigurasikan VS Code

Untuk sesi Copilot baharu, ikuti [pelajaran VS Code](../04-vscode/README.md)
dan gunakan konfigurasi Copilot natif. Contoh di bawah menggunakan format lama yang
diurus editor untuk Local harness yang telah ditamatkan; entri sedia ada yang layak
boleh diteruskan kepada Copilot. Lihat [rujukan konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk format dan batasan yang berbeza.

**Konfigurasi ruang kerja legasi** (`.vscode/mcp.json`):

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

Gunakan `"type": "http"` untuk pelayan yang menggunakan pengangkutan Streamable HTTP, dan `"type": "sse"` hanya untuk pelayan yang masih menggunakan pengangkutan HTTP+SSE legasi.

**Konfigurasi pengguna legasi:** entri pengguna yang diurus editor menggunakan
`servers` format yang sama, contohnya:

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

Lihat [Gunakan pelayan MCP dalam VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) untuk semua pilihan.

### Menggunakan MCP dalam VS Code

1. Buka sesi sembang dan pilih **Copilot** sebagai sasaran sesi.
2. Pilih **Konfigurasikan Alat** dalam input sembang untuk melihat alat MCP dan mendayakan atau menyahdayakannya
3. Gunakan bahasa semula jadi untuk memanggil alat: "Kira 25 * 48 menggunakan kalkulator"

### Penyelesaian Masalah VS Code

**Pelayan MCP tidak dimuatkan:**
- Semak panel Output → "MCP" untuk log ralat
- Muat semula tetingkap: Ctrl+Shift+P → "Developer: Reload Window"
- Sahkan pelayan berjalan kendiri terlebih dahulu

---

## 3. Cursor

**Cursor** ialah penyunting kod berteraskan AI dengan sokongan MCP terbina dalam.

### Pasang Cursor

1. Muat turun Cursor daripada [cursor.com](https://cursor.com)
2. Pasang dan log masuk

### Konfigurasikan Cursor

Cursor menggunakan format konfigurasi yang serupa dengan Claude Desktop.

**Lokasi fail konfigurasi:**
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

Entri `github` menggunakan pelayan MCP jauh rasmi GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); pakej npm yang lebih lama `@modelcontextprotocol/server-github` telah diarkibkan dan tidak lagi diselenggara. `${env:GITHUB_PAT}` membaca token akses peribadi GitHub daripada persekitaran anda, jadi token itu tidak disimpan dalam fail.

### Menggunakan MCP dalam Cursor

1. Buka sembang AI Cursor (Ctrl+L / Cmd+L)
2. Alat MCP muncul secara automatik dalam cadangan
3. Minta AI melaksanakan tugas menggunakan pelayan yang disambungkan

---

## 4. Cline

**Cline** ialah ejen pengekodan sumber terbuka yang berjalan sebagai sambungan VS Code, pemalam JetBrains dan alat baris perintah. Semuanya berkongsi sokongan MCP yang sama. Bahagian di bawah menggunakan CLI.

### Pasang Cline

```bash
npm install -g cline
```

### Konfigurasikan Cline

Log masuk atau konfigurasikan pembekal model terlebih dahulu:

```bash
cline auth
```

Tambah pelayan MCP menggunakan wizard interaktif. Untuk pelayan stdio, segala-galanya selepas `--` ialah arahan dan argumennya; pelayan jauh memerlukan pengangkutan dan URL:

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

Lihat `cline --help` dan [cline.bot](https://cline.bot) untuk semua pilihan.

---

## 5. Windsurf

**Windsurf** ialah satu lagi penyunting kod berkuasa AI dengan sokongan MCP.

### Konfigurasikan Windsurf

Windsurf kini sebahagian daripada Devin Desktop, dan persediaan MCPnya telah berubah. Pelayan MCP dikonfigurasikan dalam fail `mcp_config.json` , sama ada untuk projek (yang disimpan dalam repositori) atau untuk pengguna anda. Lokasi dan format fail diterangkan dalam [dokumentasi MCP](https://docs.windsurf.com/windsurf/cascade/mcp). Ia menyokong pengangkutan stdio, Streamable HTTP dan SSE.

---

## Perbandingan Jenis Pengangkutan

Semak dokumentasi semasa hos untuk pengangkutan dan versi protokol yang
disokong. MCP mentakrifkan dua pengangkutan standard:

- **stdio** (input standard/output) menyambungkan hos kepada proses setempat yang dimulakannya.
- **Streamable HTTP** boleh menyambung kepada pelayan setempat atau jauh (titik akhir biasanya
  `/mcp`).

HTTP+SSE legasi (`/sse`) telah ditamatkan. Sesetengah hos masih menerimanya untuk
pelayan lama, tetapi pelayan baharu patut menggunakan Streamable HTTP.

---

## Penyelesaian Masalah Lazim

### Pelayan tidak dapat dimulakan

1. **Uji pelayan secara manual terlebih dahulu:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **Semak laluan arahan:**
   - Gunakan laluan mutlak jika boleh
   - Pastikan boleh laksana berada dalam PATH anda

3. **Sahkan kebergantungan:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### Pelayan bersambung tetapi alat tidak berfungsi

1. **Semak log pelayan** - Kebanyakan hos mempunyai pilihan pengelogan
2. **Sahkan pendaftaran alat** - Gunakan MCP Inspector untuk menguji
3. **Semak kebenaran** - Sesetengah alat memerlukan akses fail/rangkaian

### Pemboleh ubah persekitaran tidak diteruskan

- Sesetengah hos menapis pemboleh ubah persekitaran
- Gunakan medan `env` konfigurasi secara khusus
- Elakkan data sensitif dalam fail konfigurasi (gunakan pengurusan rahsia)

---

## Amalan Terbaik Keselamatan

1. **Jangan sekali-kali komit kunci API** ke fail konfigurasi
2. **Gunakan pemboleh ubah persekitaran** untuk data sensitif
3. **Hadkan kebenaran pelayan** kepada yang diperlukan sahaja
4. **Semak kod pelayan** sebelum memberikan akses kepada sistem anda
5. **Gunakan senarai yang dibenarkan** untuk akses sistem fail dan rangkaian

## Semak pemahaman anda

Mengapa pelayan perlu disemak sebelum ditambahkan kepada hos? Alat pelayan mungkin mengakses
fail atau rangkaian menggunakan kebenaran yang diberikan pada mesin anda.

## Ringkasan

Hos MCP menyambung kepada setiap pelayan melalui klien. Pilih pengangkutan
yang disokong oleh kedua-dua pihak dan semak kebenaran pelayan sebelum menyambung.

---

## Langkah Seterusnya

Kembali ke [laluan pembelajaran](../README.md#your-learning-path). Untuk
bahan berkaitan, lihat [MCP Inspector](../13-mcp-inspector/README.md),
[pelayan pertama anda](../01-first-server/README.md), atau
[topik lanjutan](../../05-AdvancedTopics/README.md).

---

## Sumber Tambahan

- [Dokumentasi MCP Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [Gunakan pelayan MCP dalam VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [Spesifikasi MCP - Pengangkutan](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [dokumentasi MCP Cursor](https://cursor.com/docs/context/mcp)
- [Pendaftaran Pelayan MCP Rasmi](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->