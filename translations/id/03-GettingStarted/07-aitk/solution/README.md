# 📘 Solusi Tugas: Memperluas Server MCP Kalkulator dengan Alat Akar Kuadrat

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Selesaikan [latihan Foundry Toolkit](../README.md) terlebih dahulu. Fragmen Python
di bawah ini memperluas server kalkulator; ini belum menjadi aplikasi lengkap
sampai Anda menambahkan blok startup.

## Yang akan Anda pelajari

Mendaftarkan alat akar kuadrat dan menangani masukan negatif.

## Prasyarat

Gunakan Python 3.13.17 dan lingkungan yang dijelaskan dalam
[penyiapan kalkulator Python](../../samples/python/README.md).

## Ringkasan
Dalam tugas ini, Anda menyempurnakan server MCP kalkulator dengan menambahkan alat baru untuk menghitung akar kuadrat suatu angka. Penambahan ini memungkinkan agen AI Anda menangani pertanyaan matematika yang lebih kompleks, seperti "Berapa akar kuadrat dari 16?" atau "Hitung √49," menggunakan perintah bahasa alami.

## 🛠️ Menerapkan Alat Akar Kuadrat
Untuk menambahkan fungsi ini, Anda mendefinisikan fungsi alat baru di file server.py. Berikut implementasinya:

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

Untuk menjalankan contoh ini sebagai server stdio, simpan kode sebagai `server.py` lalu tambahkan:

```python
if __name__ == "__main__":
    server.run()
```

Gunakan [penyiapan kalkulator Python](../../samples/python/README.md) untuk membuat
lingkungan virtual dan memasang SDK dengan versi yang ditetapkan. Jalankan `python server.py` dari
direktori yang berisi file Anda. Program ini menunggu klien MCP melalui masukan standar
; program ini tidak membuka halaman web.

## 🔍 Cara Kerjanya

- **Impor modul `math` modul**: Untuk melakukan operasi matematika di luar aritmetika dasar, Python menyediakan modul bawaan `math` modul `import math`, Anda mendapatkan akses ke fungsi seperti `math.sqrt()`, yang menghitung akar kuadrat suatu angka.
- **Definisi Fungsi**: Dekorator `@server.tool()` mendaftarkan fungsi `sqrt` sebagai alat yang dapat diakses oleh agen AI Anda.
- **Parameter Masukan**: Fungsi ini menerima satu argumen `a` bertipe `float`.
- **Penanganan Kesalahan**: Jika `a` bernilai negatif, fungsi ini memunculkan `ToolError`
  alih-alih memanggil `math.sqrt()` dengan nilai yang tidak didukung. Periksa hasil alat
  di klien Anda untuk melihat bagaimana kesalahan tersebut ditampilkan.
- **Nilai Kembalian**: Untuk masukan nonnegatif, fungsi ini mengembalikan akar kuadrat dari `a` menggunakan metode bawaan Python `math.sqrt()` .

## 🔄 Memulai Ulang Server
Setelah menambahkan alat baru `sqrt` , Anda perlu memulai ulang server MCP agar agen mengenali dan dapat menggunakan fungsi yang baru ditambahkan.

## 💬 Contoh Perintah untuk Menguji Alat Baru
Berikut beberapa perintah bahasa alami yang dapat Anda gunakan untuk menguji fungsi akar kuadrat:

- "Berapa akar kuadrat dari 25?"
- "Hitung akar kuadrat dari 81."
- "Cari akar kuadrat dari 0."
- "Berapa akar kuadrat dari 2,25?"

Agen mungkin memilih untuk memanggil `sqrt`; periksa detail pemanggilan alat untuk memastikannya.
Misalnya, `sqrt(25)` mengembalikan `5.0`; masukan negatif memunculkan `ToolError`.

## Pemecahan Masalah

Jika klien tidak melihat `sqrt`, mulai ulang server setelah menyimpan perubahan
dan pastikan klien menjalankan `server.py`.

## Uji pemahaman Anda

Apa yang terjadi jika `sqrt` menerima angka negatif? Fungsi ini memunculkan `ToolError`
alih-alih mengembalikan hasil numerik.

## ✅ Ringkasan
Dengan menyelesaikan tugas ini, Anda telah:

- Memperluas server MCP kalkulator dengan `sqrt` alat baru.
- Memungkinkan agen AI Anda menangani perhitungan akar kuadrat melalui perintah bahasa alami.
- Berlatih menambahkan alat baru dan memulai ulang server untuk mengintegrasikan fungsi tambahan.

Silakan bereksperimen lebih lanjut dengan menambahkan alat matematika lainnya, seperti perpangkatan atau fungsi logaritma, untuk terus meningkatkan kemampuan agen Anda!

## Selanjutnya

Kembali ke [pelajaran Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->