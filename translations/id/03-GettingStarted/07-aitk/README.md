# Menggunakan server dengan Microsoft Foundry Toolkit untuk Visual Studio Code

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Pemula; opsional. **Perkiraan waktu:** 45–90 menit, tidak termasuk
penyiapan. **Prasyarat:** [Server pertama Anda](../01-first-server/README.md).

**Jalur opsional:** Mulai dari [server pertama Anda](../01-first-server/README.md);
lalu kembali ke [jalur pembelajaran](../README.md#your-learning-path).

Saat membangun agen AI, tujuannya bukan hanya menghasilkan respons cerdas, tetapi juga memberi agen kemampuan untuk mengambil tindakan. Di sinilah Model Context Protocol (MCP) berperan. MCP memudahkan agen mengakses alat dan layanan eksternal secara konsisten. Anggap saja seperti menyambungkan agen ke kotak peralatan yang bisa *benar-benar* digunakan.
Ini hanya analogi, bukan produk Microsoft Foundry Toolbox; lihat
[Toolkit vs Toolbox vs bridge](#toolkit-vs-toolbox-vs-bridge).

Misalnya, Anda menghubungkan agen ke server MCP kalkulator. Agen Anda pun dapat melakukan operasi matematika hanya dengan menerima perintah seperti “Berapa 47 dikali 89?”—tanpa perlu menulis logika secara langsung atau membuat API khusus.

## Ringkasan

Pelajaran ini membahas cara menghubungkan server MCP kalkulator ke agen dengan
[Microsoft Foundry Toolkit untuk Visual Studio Code](https://aka.ms/AIToolkit),
sehingga agen Anda dapat melakukan operasi matematika melalui bahasa alami.

Microsoft Foundry Toolkit menyederhanakan pengembangan dan pengujian aplikasi generatif
AI dengan model yang dihosting secara lokal maupun di cloud.

*Catatan*: Saat ini Toolkit mendukung templat MCP Python dan TypeScript.

## Toolkit vs Toolbox vs bridge

Tiga nama yang mirip memiliki arti berbeda
([glosarium](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nama | Apa itu | Gunakan saat | Pelajari selengkapnya |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Ekstensi VS Code yang digunakan dalam pelajaran ini | Anda mengembangkan agen dan server MCP di editor | [Ringkasan Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Endpoint MCP terkelola dalam proyek Foundry untuk berbagai alat: server MCP, OpenAPI, A2A, pencarian web, dan lainnya | Beberapa agen memerlukan satu endpoint yang dikelola; memerlukan Azure (sumber daya berbayar) | [Ringkasan Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Pola kursus: kode host Anda menawarkan alat MCP kepada agen Foundry sebagai alat fungsi | Anda ingin kode Anda menyetujui dan menjalankan setiap panggilan | [Pelajaran 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) dan [pemanggilan fungsi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit dapat membuat kerangka kode awal untuk toolbox. Alat Toolbox yang ditandai
`require_approval=always` tidak memblokir `tools/call`, jadi kode agen Anda harus
[bertanya kepada pengguna terlebih dahulu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Catatan protokol:** Kompatibilitas Toolbox dengan MCP 2026-07-28 belum
> diuji; kursus ini tidak membuat klaim kompatibilitas. Pantau di
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menggunakan server MCP dengan Microsoft Foundry Toolkit.
- Mengonfigurasi konfigurasi agen agar dapat menemukan dan menggunakan alat yang disediakan oleh server MCP.
- Menggunakan alat MCP melalui bahasa alami.

## Pendekatan

Berikut pendekatan tingkat tinggi yang akan kita lakukan:

- Membuat agen dan menentukan perintah sistemnya.
- Membuat server MCP dengan alat kalkulator.
- Menghubungkan Agent Builder ke server MCP.
- Menguji pemanggilan alat oleh agen melalui bahasa alami.

Bagus, setelah memahami alurnya, mari konfigurasikan agen AI agar memanfaatkan alat eksternal melalui MCP untuk meningkatkan kemampuannya!

## Prasyarat

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit untuk Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 dan proyek Microsoft Foundry dengan penerapan model.
  Permintaan model dapat menimbulkan biaya.

## Latihan: Menggunakan server

Dalam latihan ini, Anda akan membangun, menjalankan, dan menyempurnakan agen AI dengan alat dari
server MCP di dalam Visual Studio Code menggunakan Microsoft Foundry Toolkit.

### -0- Langkah awal, tambahkan penerapan Microsoft Foundry GPT-5.1

Buat sumber daya Microsoft Foundry, terapkan **GPT-5.1**, dan tambahkan penerapannya
ke **Model Saya**. Tinjau
[jadwal penghentian model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
saat memilih penerapan.

1. Buka **Microsoft Foundry Toolkit** dari **Bilah Aktivitas**.
1. Di bagian **Katalog** pilih **Model** untuk membuka **Katalog Model**. Memilih **Model** akan membuka **Katalog Model** di tab editor baru.
1. Sambungkan proyek Microsoft Foundry Anda dan pilih penerapan **GPT-5.1** Anda.
1. Klik **+ Tambahkan** untuk menambahkan penerapan ke daftar **Model Saya** .
1. Di **Bilah Aktivitas**, pastikan penerapan muncul dalam daftar.

### -1- Membuat agen

Agent **Prompt (Builder) memungkinkan Anda membuat dan menyesuaikan agen bertenaga AI sendiri. Di bagian ini, Anda akan membuat agen baru dan menetapkan model untuk menjalankan percakapan.** Membuka

1. Microsoft Foundry Toolkit **dari** Bilah Aktivitas **Di bagian**.
1. Alat **pilih** Agent **Prompt (Builder) Memilih**. Agent **Prompt (Builder) akan membuka** Agent **Prompt (Builder) di tab editor baru.** Klik tombol
1. Agen Baru **+ . Ekstensi akan memulai panduan penyiapan melalui** Palet Perintah **Masukkan nama**.
1. Calculator Agent **lalu tekan** Enter **Di**.
1. Agent **Prompt (Builder) pilih penerapan Foundry**, GPT-5.1 **Anda.** -2- Membuat perintah sistem untuk agen

### Setelah kerangka agen dibuat, saatnya menentukan kepribadian dan tujuannya. Di bagian ini, Anda akan menggunakan fitur

Buat perintah sistem **untuk menjelaskan perilaku yang diinginkan dari agen—dalam hal ini, agen kalkulator—dan meminta model menuliskan perintah sistem untuk Anda.** Untuk bagian

1. Perintah **klik tombol** Buat perintah sistem **. Tombol ini membuka pembuat perintah yang menggunakan AI untuk membuat perintah sistem bagi agen.** Di jendela
1. Buat perintah **masukkan berikut ini:** Klik tombol `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Buat **. Notifikasi akan muncul di sudut kanan bawah yang mengonfirmasi bahwa perintah sistem sedang dibuat. Setelah pembuatan perintah selesai, perintah akan muncul di kolom** Perintah sistem **pada** Agent **Prompt (Builder) .**.
1. Tinjau **Perintah sistem** dan ubah jika perlu.

### -3- Membuat server MCP

Setelah menentukan perintah sistem agen—yang memandu perilaku dan responsnya—saatnya melengkapi agen dengan kemampuan praktis. Di bagian ini, Anda akan membuat server MCP kalkulator dengan alat untuk melakukan operasi penjumlahan, pengurangan, perkalian, dan pembagian. Server ini memungkinkan agen melakukan operasi matematika secara langsung sebagai respons terhadap perintah bahasa alami.

![Tangkapan layar bagian bawah antarmuka Calculator Agent di Microsoft Foundry Toolkit untuk Visual Studio Code.](../../../../translated_images/id/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit menyertakan templat untuk membuat server MCP. Kita akan
menggunakan templat Python untuk server MCP kalkulator.

Pastikan server terikat ke loopback untuk latihan lokal ini. Jangan kirim data sensitif
dalam perintah atau membagikan kredensial; penyedia model menerima perintah tersebut.

*Catatan*: Saat ini Toolkit mendukung templat MCP Python dan TypeScript.

1. Di bagian **Alat** pada **Agent (Prompt) Builder**, klik tombol **+ Server MCP** . Ekstensi akan memulai panduan penyiapan melalui **Palet Perintah**.
1. Pilih **+ Tambahkan Server**.
1. Pilih **Buat Server MCP Baru**.
1. Pilih **python-weather** sebagai templat.
1. Pilih **Folder default** untuk menyimpan templat server MCP.
1. Masukkan nama server berikut: **Calculator**
1. Jendela Visual Studio Code baru akan terbuka. Pilih **Ya, saya mempercayai pembuatnya**.
1. Dengan menggunakan terminal (**Terminal** > **Terminal Baru**), buat lingkungan virtual: `python -m venv .venv`
1. Dengan menggunakan terminal, aktifkan lingkungan virtual:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Buka **pyproject.toml** dan pastikan dependensi disematkan ke SDK Python versi 2.x yang digunakan dalam pelajaran ini: `mcp` Dengan menggunakan terminal, instal dependensi: `"mcp[cli]>=2.3.0,<3"`.
1. Di tampilan `pip install -e .[dev]`
1. Explorer **pada** Bilah Aktivitas **luaskan direktori**, src **dan pilih** server.py **untuk membuka file di editor.** Ganti kode dalam file
1. server.py **dengan kode berikut, lalu simpan:** Buka

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. src **init/\_\_py\_\_.Pada mcp 2.x,**. dan `host` diteruskan ke `port` alih-alih ditetapkan pada `server.run()` . Jika templat berisi `server.settings`dan `server.settings.port = port` , hapus kedua baris tersebut dan ubah pemanggilan `server.settings.host = "127.0.0.1"`di cabang yang sama agar server menggunakan transport Streamable HTTP `server.run(...)` endpoint (alih-alih transport SSE yang sudah usang: `/mcp`) Buka

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. aitk **.mcp.json/Jika entri server menggunakan**. dengan URL yang diakhiri `"type": "sse"` , ubah agar Agent Builder terhubung ke endpoint Streamable HTTP `/sse`pertahankan nama server dan port yang dibuat oleh templat (-4- Menjalankan agen dengan server MCP kalkulator):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### Sekarang agen Anda telah memiliki alat; saatnya menggunakannya

Di bagian ini, Anda akan mengirim perintah kepada agen untuk menguji dan memvalidasi apakah agen menggunakan alat yang sesuai dari server MCP kalkulator.! Tangkapan layar Calculator Agent yang memanggil alat kalkulator MCP di Microsoft Foundry Toolkit.

![Anda akan menjalankan server MCP kalkulator di komputer lokal. Agent](../../../../translated_images/id/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Builder **menjadi host bagi klien MCP yang terhubung ke server tersebut.
Tekan** untuk mulai men-debug server MCP. Agent

1. Prompt `F5` Builder **akan terbuka di tab editor baru. Status server terlihat di terminal. (Di kolom) Perintah pengguna** pada
1. Agent **Prompt** Builder **masukkan perintah berikut: (Klik tombol) Jalankan**, untuk menghasilkan respons agen. `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Tinjau keluaran agen. Hasil aritmetika yang benar adalah **Periksa detail pemanggilan alat. Model mungkin memilih alat yang berbeda atau menjawab** tanpa menggunakan alat. Proses yang menggunakan alat dapat mengikuti langkah-langkah berikut:
1. Agen memilih alat **$55**.
1. perkalian
   dan
    - pengurangan **.** Nilai **dan** yang sesuai ditetapkan untuk alat
    - perkalian `a` . `b` Nilai **dan** yang sesuai ditetapkan untuk alat
    - pengurangan `a` . `b` Respons dari setiap alat diberikan dalam **Respons Alat** masing-masing.
    - Keluaran akhir dari model diberikan dalam **Respons Model**.
    - Kirim perintah tambahan untuk menguji agen lebih lanjut. Anda dapat mengubah perintah yang ada di kolom **Perintah pengguna**.
1. dengan mengeklik kolom tersebut dan mengganti perintah yang ada. **Setelah selesai menguji agen, Anda dapat menghentikan server melalui** terminal
1. dengan memasukkan **CTRL** CMD+C **untuk keluar./Pemecahan Masalah** Jika instalasi dependensi gagal, periksa versi Python dan keluaran terminal, lalu coba lagi setelah mengaktifkan lingkungan virtual. Jika agen tidak dapat terhubung, periksa port yang dibuat dan keluaran terminal server.

## Tugas

Coba tambahkan entri alat lain ke file
server.py
misalnya, mengembalikan akar kuadrat suatu angka

## . Kirim perintah tambahan yang mengharuskan agen menggunakan alat baru Anda

atau alat yang sudah ada **. Pastikan untuk memulai ulang server agar alat yang baru ditambahkan dimuat.** Solusi (Solusi)Intisari (Intisari dari bab ini adalah sebagai berikut:)Microsoft Foundry Toolkit dapat menggunakan server MCP beserta alatnya.

## Anda dapat menambahkan alat baru ke server MCP untuk memperluas kemampuan agen sesuai kebutuhan yang terus berkembang.

[Microsoft Foundry Toolkit menyertakan templat server MCP untuk membuat alat khusus.](./solution/README.md)

## Uji pemahaman Anda

Setelah menambahkan alat ke server yang sedang berjalan, apa yang harus Anda lakukan? Mulai ulang

- server, lalu pastikan host menemukan dan memanggil alat baru tersebut.
- Sumber Daya Tambahan
- Dokumentasi Microsoft Foundry Toolkit

## Selanjutnya

Kembali ke
jalur pembelajaran

## untuk melanjutkan ke bagian berikutnya.

- [Menggunakan server dengan Microsoft Foundry Toolkit untuk Visual Studio Code](https://aka.ms/AIToolkit/doc)

## Pelajaran ini menargetkan

spesifikasi MCP 2026-07-28 [Tingkat](../README.md#your-learning-path) Pemula; opsional.
pelajaran inti dan tahap keamanan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->