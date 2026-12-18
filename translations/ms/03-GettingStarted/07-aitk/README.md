# Menggunakan pelayan dengan Microsoft Foundry Toolkit untuk Visual Studio Code

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pemula; pilihan. **Anggaran masa:** 45–90 minit, tidak termasuk
persediaan. **Prasyarat:** [Pelayan pertama anda](../01-first-server/README.md).

**Laluan pilihan:** Daripada [pelayan pertama anda](../01-first-server/README.md);
kemudian kembali ke [laluan pembelajaran](../README.md#your-learning-path).

Apabila anda membina ejen AI, perkara ini bukan sekadar menjana respons pintar; anda juga perlu memberikan ejen keupayaan untuk mengambil tindakan. Di sinilah Model Context Protocol (MCP) berperanan. MCP memudahkan ejen mengakses alat dan perkhidmatan luaran dengan cara yang konsisten. Anggaplah ia seperti menyambungkan ejen anda kepada kotak alat yang boleh *benar-benar* digunakannya.
Itu hanyalah analogi, bukan produk Microsoft Foundry Toolbox; lihat
[Toolkit vs Toolbox vs jambatan](#toolkit-vs-toolbox-vs-bridge).

Katakan anda menyambungkan ejen kepada pelayan MCP kalkulator anda. Tiba-tiba, ejen anda boleh menjalankan operasi matematik hanya dengan menerima gesaan seperti “Berapakah 47 darab 89?”—tanpa perlu mengekodkan logik secara tetap atau membina API tersuai.

## Gambaran keseluruhan

Pelajaran ini merangkumi cara menyambungkan pelayan MCP kalkulator kepada ejen dengan
[Microsoft Foundry Toolkit untuk Visual Studio Code](https://aka.ms/AIToolkit),
agar ejen anda boleh menjalankan operasi matematik melalui bahasa semula jadi.

Microsoft Foundry Toolkit memperkemas pembangunan dan pengujian aplikasi AI
generatif dengan model yang dihoskan secara setempat dan di awan.

*Nota*: Toolkit kini menyokong templat MCP Python dan TypeScript.

## Toolkit vs Toolbox vs jambatan

Tiga nama yang serupa membawa maksud yang berbeza
([glosari](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nama | Maksudnya | Gunakannya apabila | Ketahui lebih lanjut |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Sambungan VS Code, digunakan dalam pelajaran ini | Anda membangunkan ejen dan pelayan MCP dalam editor anda | [Gambaran keseluruhan Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Titik akhir MCP terurus dalam projek Foundry untuk pelbagai alat: pelayan MCP, OpenAPI, A2A, carian web dan banyak lagi | Beberapa ejen memerlukan satu titik akhir terkawal; Azure diperlukan (sumber berbayar) | [Gambaran keseluruhan Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Jambatan MCP** | Corak kursus: kod hos anda menawarkan alat MCP kepada ejen Foundry sebagai alat fungsi | Anda mahu kod anda meluluskan dan menjalankan setiap panggilan | [Pelajaran 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) dan [pemanggilan fungsi](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit boleh menjana kod permulaan untuk toolbox. Alat Toolbox yang ditandakan sebagai
`require_approval=always` tidak menyekat `tools/call`, jadi kod ejen anda mesti
[bertanya kepada pengguna terlebih dahulu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Nota protokol:** Keserasian Toolbox dengan MCP 2026-07-28 belum
> diuji; kursus ini tidak membuat sebarang dakwaan tentang keserasian. Jejakinya dalam
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Objektif Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menggunakan pelayan MCP dengan Microsoft Foundry Toolkit.
- Mengkonfigurasi konfigurasi ejen supaya ejen dapat menemukan dan menggunakan alat yang disediakan oleh pelayan MCP.
- Menggunakan alat MCP melalui bahasa semula jadi.

## Pendekatan

Berikut ialah pendekatan umum yang perlu kita ambil:

- Cipta ejen dan tentukan gesaan sistemnya.
- Cipta pelayan MCP dengan alat kalkulator.
- Sambungkan Agent Builder kepada pelayan MCP.
- Uji penggunaan alat oleh ejen melalui bahasa semula jadi.

Bagus, sekarang setelah kita memahami alirannya, mari konfigurasikan ejen AI untuk memanfaatkan alat luaran melalui MCP bagi meningkatkan keupayaannya!

## Prasyarat

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit untuk Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 dan projek Microsoft Foundry dengan penggunaan model.
  Permintaan model mungkin dikenakan caj.

## Latihan: Menggunakan pelayan

Dalam latihan ini, anda akan membina, menjalankan dan mempertingkatkan ejen AI dengan alat daripada
pelayan MCP dalam Visual Studio Code menggunakan Microsoft Foundry Toolkit.

### -0- Langkah persediaan, tambah penggunaan Microsoft Foundry GPT-5.1

Cipta sumber Microsoft Foundry, gunakan **GPT-5.1**, dan tambahkan penggunaan itu
ke **My Models**. Semak
[jadual persaraan model](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
semasa memilih penggunaan.

1. Buka **Microsoft Foundry Toolkit** daripada **Activity Bar**.
1. Dalam bahagian **Catalog** pilih **Models** untuk membuka **Model Catalog**. Memilih **Models** akan membuka **Model Catalog** dalam tab editor baharu.
1. Sambungkan projek Microsoft Foundry anda dan pilih penggunaan **GPT-5.1** anda.
1. Klik **+ Add** untuk menambahkan penggunaan itu ke senarai **My Models** .
1. Dalam **Activity Bar**, pastikan penggunaan itu muncul dalam senarai.

### -1- Cipta ejen

Agent **Prompt (Builder) membolehkan anda mencipta dan menyesuaikan ejen berkuasa AI anda sendiri. Dalam bahagian ini, anda akan mencipta ejen baharu dan menetapkan model untuk menggerakkan perbualan.** Buka

1. Microsoft Foundry Toolkit **daripada** Activity Bar **Dalam bahagian**.
1. Tools **pilih** Agent **Prompt (Builder) Memilih**. Agent **Prompt (Builder) akan membuka** Agent **Prompt (Builder) dalam tab editor baharu.** Klik butang
1. New Agent **+ . Sambungan itu akan melancarkan wizard persediaan melalui** Command Palette **Masukkan nama**.
1. Calculator Agent **dan tekan** Enter **Dalam**.
1. Agent **Prompt (Builder) pilih penggunaan Foundry**, GPT-5.1 **anda.** -2- Cipta gesaan sistem untuk ejen

### Setelah rangka ejen disediakan, tiba masanya untuk menentukan personaliti dan tujuannya. Dalam bahagian ini, anda akan menggunakan ciri

Jana gesaan sistem **untuk menerangkan tingkah laku yang diingini bagi ejen—dalam hal ini, ejen kalkulator—dan meminta model menulis gesaan sistem untuk anda.** Dalam bahagian

1. Prompts **, klik butang** Jana gesaan sistem **. Butang ini membuka pembina gesaan yang menggunakan AI untuk menjana gesaan sistem bagi ejen.** Dalam tetingkap
1. Jana gesaan **, masukkan yang berikut:** Klik butang `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Jana **. Pemberitahuan akan muncul di penjuru kanan bawah untuk mengesahkan bahawa gesaan sistem sedang dijana. Setelah penjanaan gesaan selesai, gesaan itu akan muncul dalam medan** System prompt **dalam** Agent **Prompt (Builder) .**.
1. Semak **System prompt** dan ubah suai jika perlu.

### -3- Cipta pelayan MCP

Kini setelah anda menentukan gesaan sistem ejen—yang membimbing tingkah laku dan responsnya—tiba masanya untuk melengkapkan ejen dengan keupayaan praktikal. Dalam bahagian ini, anda akan mencipta pelayan MCP kalkulator dengan alat untuk menjalankan pengiraan tambah, tolak, darab dan bahagi. Pelayan ini membolehkan ejen anda menjalankan operasi matematik masa nyata sebagai respons kepada gesaan bahasa semula jadi.

![Tangkapan skrin bahagian bawah antara muka Calculator Agent dalam Microsoft Foundry Toolkit untuk Visual Studio Code.](../../../../translated_images/ms/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit menyertakan templat untuk mencipta pelayan MCP. Kita akan
menggunakan templat Python untuk pelayan MCP kalkulator.

Pastikan pelayan terikat pada loopback untuk latihan setempat ini. Jangan hantar
data sensitif dalam gesaan atau kongsi kelayakan; penyedia model menerima gesaan tersebut.

*Nota*: Toolkit kini menyokong templat MCP Python dan TypeScript.

1. Dalam bahagian **Tools** Agent **Prompt (Builder) , klik butang**, MCP Server **+ . Sambungan itu akan melancarkan wizard persediaan melalui** Command Palette **Pilih**.
1. Add Server **+ Pilih**.
1. Create a New MCP Server **Pilih**.
1. python-weather **sebagai templat.** Pilih
1. Default folder **untuk menyimpan templat pelayan MCP.** Masukkan nama berikut untuk pelayan:
1. Calculator **Tetingkap Visual Studio Code baharu akan dibuka. Pilih**
1. Yes, I trust the authors **Menggunakan terminal**.
1. Terminal (**New Terminal** > **, cipta persekitaran maya:**)Menggunakan terminal, aktifkan persekitaran maya: `python -m venv .venv`
1. Windows PowerShell -
    1. macOS `.\.venv\Scripts\Activate.ps1`
    1. Linux -/Buka `source .venv/bin/activate`
1. pyproject.toml **dan pastikan kebergantungan ditetapkan kepada SDK Python 2.x yang digunakan dalam pelajaran ini:** Menggunakan terminal, pasang kebergantungan: `mcp` Dalam paparan `"mcp[cli]>=2.3.0,<3"`.
1. Explorer `pip install -e .[dev]`
1. pada **Activity Bar** , kembangkan direktori **src**, dan pilih **server.py** untuk membuka fail itu dalam editor. **Gantikan kod dalam fail** server.py
1. dengan yang berikut dan simpan: **Buka** src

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

1. init **py/\_\_Dalam mcp 2.x,\_\_.dan**. dihantar kepada `host` dan bukannya ditetapkan pada `port` . Jika templat mengandungi `server.run()` dan `server.settings`, buang kedua-dua baris tersebut dan ubah panggilan `server.settings.port = port` dalam cabang yang sama supaya pelayan menggunakan pengangkutan Streamable HTTP `server.settings.host = "127.0.0.1"`titik akhir `server.run(...)` dan bukannya pengangkutan SSE yang telah ditamatkan: (Buka `/mcp`) aitk

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. mcp.json **.Jika entri pelayan menggunakan/dengan URL yang berakhir dengan**. , ubahnya supaya Agent Builder bersambung kepada titik akhir Streamable HTTP `"type": "sse"` kekalkan nama pelayan dan port yang dijana oleh templat `/sse`-4- Jalankan ejen dengan pelayan MCP kalkulator (Kini ejen anda mempunyai alat, tibalah masanya untuk menggunakannya):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### Dalam bahagian ini, anda akan menghantar gesaan kepada ejen untuk menguji dan mengesahkan sama ada ejen menggunakan alat yang sesuai daripada pelayan MCP kalkulator.

Tangkapan skrin Calculator Agent yang menggunakan alat kalkulator MCP dalam Microsoft Foundry Toolkit.! Anda akan menjalankan pelayan MCP kalkulator pada mesin setempat anda. Agent

![Builder](../../../../translated_images/ms/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

menjadi hos klien MCP yang bersambung kepadanya. **Tekan
untuk memulakan penyahpepijatan pelayan MCP. Agent** Prompt

1. Builder `F5` akan dibuka dalam tab editor baharu. Status pelayan kelihatan dalam terminal. **Dalam medan (User prompt) Agent** Prompt
1. Builder **, masukkan gesaan berikut:** Klik butang **Run (untuk menjana respons ejen.) Semak output ejen. Hasil aritmetik yang betul ialah**, Semak butiran panggilan alat. Model mungkin memilih alat yang berbeza atau menjawab `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. tanpa menggunakan alat. Proses yang menggunakan alat mungkin mengikuti langkah berikut: **Ejen memilih alat** darab
1. dan **$55**.
1. tolak
   .
    - Nilai masing-masing **dan** ditetapkan untuk alat **darab** .
    - Nilai masing-masing `a` dan `b` ditetapkan untuk alat **tolak** .
    - Respons daripada setiap alat diberikan dalam `a` Tool Response `b` masing-masing. **Output akhir daripada model diberikan dalam** Model Response
    - akhir. **Hantar gesaan tambahan untuk menguji ejen dengan lebih lanjut. Anda boleh mengubah suai gesaan sedia ada dalam medan**.
    - User prompt **dengan mengklik medan tersebut dan menggantikan gesaan sedia ada.**.
1. Setelah selesai menguji ejen, anda boleh menghentikan pelayan melalui **terminal** dengan memasukkan
1. CTRL **CMD+C** untuk keluar. **Penyelesaian masalah/Jika pemasangan kebergantungan gagal, semak versi Python dan output** terminal, kemudian cuba lagi selepas mengaktifkan persekitaran maya. Jika ejen

## tidak dapat bersambung, semak port yang dijana dan output terminal pelayan.

Tugasan
Cuba tambah entri alat tambahan pada fail
server.py

## anda

cth.: pulangkan punca kuasa dua bagi nombor **. Hantar gesaan tambahan yang memerlukan ejen menggunakan alat baharu anda** atau alat sedia ada (. Pastikan anda memulakan semula pelayan untuk memuatkan alat yang baru ditambah.)Penyelesaian (Penyelesaian)Pengajaran Utama

## Berikut ialah pengajaran utama daripada bab ini:

[Microsoft Foundry Toolkit boleh menggunakan pelayan MCP dan alatnya.](./solution/README.md)

## Anda boleh menambahkan alat baharu pada pelayan MCP untuk memperluas keupayaan ejen bagi memenuhi keperluan yang berubah.

Microsoft Foundry Toolkit menyertakan templat pelayan MCP untuk mencipta alat tersuai.

- Uji pemahaman anda
- Selepas menambahkan alat pada pelayan yang sedang berjalan, apakah yang perlu anda lakukan? Mulakan semula
- pelayan, kemudian semak sama ada hos menemukan dan menggunakan alat baharu itu.

## Sumber Tambahan

Dokumentasi Microsoft Foundry Toolkit
Seterusnya

## Kembali ke

- [laluan pembelajaran](https://aka.ms/AIToolkit/doc)

## untuk meneruskan

perjalanan pembelajaran anda [dan teruskan](../README.md#your-learning-path) pembelajaran
pengajaran teras dan peringkat keselamatan.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->