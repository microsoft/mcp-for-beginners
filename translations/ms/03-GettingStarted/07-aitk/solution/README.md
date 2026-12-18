# 📘 Penyelesaian Tugasan: Memperluas Pelayan MCP Kalkulator Anda dengan Alat Punca Kuasa Dua

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Selesaikan [latihan Foundry Toolkit](../README.md) dahulu. Fragmen Python
di bawah memperluas pelayan kalkulator; ia bukan aplikasi lengkap
sehingga anda menambah blok permulaan.

## Perkara yang akan anda pelajari

Daftarkan alat punca kuasa dua dan kendalikan input negatif.

## Prasyarat

Gunakan Python 3.13.17 dan persekitaran yang diterangkan dalam
[Persediaan kalkulator Python](../../samples/python/README.md).

## Gambaran keseluruhan
Dalam tugasan ini, anda telah mempertingkat pelayan MCP kalkulator dengan menambah alat baharu yang mengira punca kuasa dua sesuatu nombor. Penambahan ini membolehkan ejen AI anda mengendalikan pertanyaan matematik yang lebih lanjutan, seperti "Berapakah punca kuasa dua bagi 16?" atau "Kira √49," menggunakan arahan bahasa semula jadi.

## 🛠️ Melaksanakan Alat Punca Kuasa Dua
Untuk menambah fungsi ini, anda mentakrifkan fungsi alat baharu dalam fail server.py anda. Berikut ialah pelaksanaannya:

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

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
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

Untuk menjalankan contoh ini sebagai pelayan stdio, simpan kod sebagai `server.py` dan tambahkan:

```python
if __name__ == "__main__":
    server.run()
```

Gunakan [Persediaan kalkulator Python](../../samples/python/README.md) untuk mencipta
persekitaran maya dan memasang SDK yang versinya ditetapkan. Mulakan `python server.py` daripada
direktori yang mengandungi fail anda. Ia menunggu klien MCP pada input standard
; ia tidak membuka halaman web.

## 🔍 Cara Ia Berfungsi

- **Import `math` modul**: Untuk melakukan operasi matematik selain aritmetik asas, Python menyediakan modul terbina dalam `math` Modul ini merangkumi pelbagai fungsi dan pemalar matematik. Dengan mengimportnya menggunakan `import math`, anda mendapat akses kepada fungsi seperti `math.sqrt()`, yang mengira punca kuasa dua sesuatu nombor.
- **Takrif Fungsi**: Penghias `@server.tool()` mendaftarkan fungsi `sqrt` sebagai alat yang boleh diakses oleh ejen AI anda.
- **Parameter Input**: Fungsi ini menerima satu argumen `a` jenis `float`.
- **Pengendalian Ralat**: Jika `a` bernilai negatif, fungsi ini menimbulkan ralat `ToolError`
  dan bukannya memanggil `math.sqrt()` dengan nilai yang tidak disokong. Periksa hasil alat
  dalam klien anda untuk melihat cara ralat itu dipaparkan.
- **Nilai Pulangan**: Bagi input bukan negatif, fungsi ini memulangkan punca kuasa dua bagi `a` menggunakan kaedah `math.sqrt()` terbina dalam Python.

## 🔄 Memulakan Semula Pelayan
Selepas menambah alat `sqrt` baharu itu, anda perlu memulakan semula pelayan MCP supaya ejen mengenali dan boleh menggunakan fungsi yang baru ditambah.

## 💬 Contoh Arahan untuk Menguji Alat Baharu
Berikut ialah beberapa arahan bahasa semula jadi yang boleh anda gunakan untuk menguji fungsi punca kuasa dua:

- "Berapakah punca kuasa dua bagi 25?"
- "Kira punca kuasa dua bagi 81."
- "Cari punca kuasa dua bagi 0."
- "Berapakah punca kuasa dua bagi 2.25?"

Ejen mungkin memilih untuk memanggil `sqrt`; periksa butiran panggilan alat untuk mengesahkannya.
Sebagai contoh, `sqrt(25)` memulangkan `5.0`; input negatif menimbulkan ralat `ToolError`.

## Penyelesaian masalah

Jika klien tidak melihat `sqrt`, mulakan semula pelayan selepas menyimpan perubahan anda
dan pastikan klien melancarkan `server.py`.

## Uji pemahaman anda

Apakah yang berlaku jika `sqrt` menerima nombor negatif? Ia menimbulkan ralat `ToolError`
dan bukannya memulangkan hasil berangka.

## ✅ Ringkasan
Dengan menyelesaikan tugasan ini, anda telah:

- Memperluas pelayan MCP kalkulator anda dengan alat `sqrt` baharu.
- Membolehkan ejen AI anda mengendalikan pengiraan punca kuasa dua melalui arahan bahasa semula jadi.
- Berlatih menambah alat baharu dan memulakan semula pelayan untuk menyepadukan fungsi tambahan.

Jangan segan untuk mencuba dengan menambah lebih banyak alat matematik, seperti operasi eksponen atau fungsi logaritma, bagi terus mempertingkat keupayaan ejen anda!

## Langkah seterusnya

Kembali ke pelajaran [Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->