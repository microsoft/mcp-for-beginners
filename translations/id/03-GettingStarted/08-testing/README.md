# Pengujian dan debugging

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Perkiraan waktu:** 45–90 menit, belum termasuk penyiapan.
**Prasyarat:** [Inspector](../13-mcp-inspector/README.md) dan keamanan
yang dijelaskan dalam [jalur pembelajaran](../README.md#your-learning-path).

**Perjalanan:**
[Sebelumnya: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Berikutnya: Deployment](../09-deployment/README.md).

Sebelum mulai menguji server MCP, penting untuk memahami alat yang tersedia dan praktik terbaik untuk debugging. Pengujian yang efektif memastikan server berperilaku sesuai harapan serta membantu Anda mengidentifikasi dan mengatasi masalah dengan cepat. Bagian berikut menguraikan pendekatan yang direkomendasikan untuk memvalidasi implementasi MCP Anda.

## Ringkasan

Pelajaran ini membahas cara memilih pendekatan pengujian yang tepat dan alat pengujian yang paling efektif.

Gate upstream yang [dipatok](../../.github/conformance/README.md) kini menguji
kedua peran: 37 skenario server wajib dan 32 skenario klien Python SDK wajib
dengan kontrol negatif dan bukti wire yang disimpan. Job server yang lolos dengan mempertimbangkan baseline
kegagalan yang diketahui tetap melaporkannya; ini bukan kelulusan konformansi yang bersih.
Gate klien tidak memiliki baseline kegagalan, dan pengecualian mock lama yang terdokumentasi
bukan bukti wire bulan Juli.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan dapat:

- Menjelaskan berbagai pendekatan untuk pengujian.
- Menggunakan berbagai alat untuk menguji kode secara efektif.


## Menguji Server MCP

MCP menyediakan alat untuk membantu Anda menguji dan men-debug server:

- **MCP Inspector**: Alat baris perintah yang dapat dijalankan sebagai alat CLI maupun alat visual.
- **Pengujian manual**: Anda dapat menggunakan alat seperti curl untuk mengirim permintaan web, tetapi alat apa pun yang mampu menjalankan HTTP juga bisa digunakan.
- **Pengujian unit**: Anda dapat menggunakan kerangka kerja pengujian pilihan untuk menguji fitur server maupun klien.

### Menggunakan MCP Inspector

Inspector dibuat dengan Node.js. Perintah `npx` dapat mengunduh paket
jika paket tersebut belum tersedia secara lokal; npm mungkin menyimpan paket yang diunduh dalam cache.

MCP [Inspector](https://github.com/modelcontextprotocol/inspector) membantu Anda:

- **Menemukan Kemampuan Server**: Mendeteksi resource, alat, dan prompt yang tersedia secara otomatis
- **Menguji Eksekusi Alat**: Mencoba berbagai parameter dan melihat respons secara real-time
- **Melihat Metadata Server**: Memeriksa info, skema, dan konfigurasi server

Buat [server TypeScript pertama](../01-first-server/solution/typescript/README.md)
dan jalankan perintah berikut dari direktorinya:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Perintah ini memulai Inspector dan server lokal yang dipilih. Ikuti
tautan yang ditampilkan ke antarmuka web, pilih era protokol modern, lalu
hubungkan untuk memeriksa alat, resource, dan prompt server.

Gambar berikut menampilkan Inspector 0.10.2 sebelum menghubungkan server lokal;
antarmuka saat ini mungkin berbeda.

![Tampilan Inspector lama yang menunjukkan server Node stdio yang belum terhubung.](../../../../translated_images/id/connect.141db0b2bd05f096.webp)

Anda juga dapat menjalankan alat ini dalam mode CLI; dalam hal ini, tambahkan `--cli` atribut. Berikut contoh menjalankan alat dalam mode "CLI" untuk mencantumkan semua alat di server:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Jika registry npm Anda tidak dapat menemukan Inspector 2.18.0, gunakan
[petunjuk untuk membangun dari sumber](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
sebagai alternatif yang hanya menggunakan CLI.

### Pengujian Manual

Selain menjalankan alat Inspector untuk menguji kemampuan server, pendekatan serupa lainnya adalah menjalankan klien yang mampu menggunakan HTTP, misalnya curl.

Permintaan HTTP modern tidak saling bergantung. Tidak ada handshake inisialisasi atau
ID sesi protokol. Mulai server TypeScript [dengan autentikasi dasar](../11-simple-auth/code/basic/typescript/README.md)
di `http://127.0.0.1:8000/mcp`, dengan mengatur `MCP_TOKEN` ke nilai yang dibuat secara lokal
secret yang sama di kedua shell. Contoh Bash berikut menggunakan curl; di PowerShell,
gunakan `curl.exe` serta sintaks variabel lingkungan yang sesuai.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Hasil wire yang berhasil memuat `resultType: "complete"`. Penemuan dan daftar
juga menyertakan metadata cache seperti `ttlMs` dan `cacheScope`. Metode praktis Inspector dan SDK
dapat menghapus normalisasi bidang ini: periksa respons mentah
saat memvalidasi kontrak wire. Revisi yang tidak didukung akan mengembalikan kesalahan
`-32022`. Kredensial yang tidak ada menghasilkan HTTP 401; Host dan Origin yang ditolak
menghasilkan 403. Contoh ini tidak menyediakan GET stream mandiri.

Gunakan [suite protokol JS/TS otomatis](../tests/javascript/README.md) untuk
memeriksa kontrak ini secara berulang tanpa kredensial cloud.

### Pengujian Unit

Buat pengujian unit untuk alat dan resource Anda guna memastikan semuanya berfungsi sesuai harapan. Berikut contoh kode pengujian.
Instal [persyaratan pengujian Python bersama](../tests/python/README.md),
simpan contoh ini sebagai `test_example.py`, lalu jalankan di lingkungan yang sama:

```sh
python -m pytest -q test_example.py
```

Eksekusi yang berhasil melaporkan satu pengujian.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Kode sebelumnya melakukan hal-hal berikut:

- Memanfaatkan kerangka kerja pytest yang memungkinkan Anda membuat pengujian sebagai fungsi dan menggunakan pernyataan assert.
- Membuat server MCP dengan sebuah `add` alat.
- Menggunakan `assert` pernyataan untuk memeriksa bahwa kondisi tertentu terpenuhi.

Untuk contoh lainnya, lihat [pengujian metode daftar Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Dengan file di atas, Anda dapat menguji server sendiri untuk memastikan kemampuannya dibuat sebagaimana mestinya.

Semua SDK utama memiliki bagian pengujian serupa, jadi Anda dapat menyesuaikannya dengan runtime pilihan.

### Tiga alat, tiga pertanyaan

Hasil hijau dari satu alat tidak menjawab pertanyaan alat lain:

| Bukti | Pertanyaan yang dijawab | Hal yang tidak dibuktikan |
| --- | --- | --- |
| Panggilan berhasil di Inspector 2.18.0 | Apakah klien ini dapat menghubungi server ini dan mendapatkan hasil sekali? | Revisi protokol mana yang dijalankan, atau bagaimana server menangani input yang buruk |
| Pemulihan paket | Apakah versi SDK yang dipatok berhasil diinstal? | Bahwa kode menggunakan API modern atau menegosiasikan `2026-07-28` |
| Skenario konformansi upstream yang berhasil | Apakah server memenuhi satu persyaratan spesifikasi yang disebutkan? | Bahwa alat Anda benar, atau skenario yang tidak Anda jalankan akan berhasil |

Repositori ini menjalankan gate konformansi upstream yang dipatok di CI. Panduan
[gate konformansi](../../.github/conformance/README.md) menyebutkan secara tepat
versi paket, commit, dan skenario, serta menyertakan server yang sengaja dibuat rusak
yang harus menyebabkan job gagal. Gunakan ini sebagai model untuk CI Anda sendiri: patok
suite, catat skenario yang dijalankan, dan pertahankan satu fixture negatif.

## Uji pemahaman Anda

Mengapa menguji argumen alat yang tidak valid? Ini memeriksa apakah input yang tidak valid menghasilkan
kesalahan, bukan keliru dianggap sebagai hasil yang berhasil.

## Ringkasan

Gunakan Inspector untuk penjelajahan interaktif, HTTP mentah untuk detail wire, dan
pengujian otomatis untuk pemeriksaan yang dapat diulang.

## Contoh 

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../samples/csharp/README.md)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../samples/python/README.md)

## Sumber Daya Tambahan

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Berikutnya

- Berikutnya: [Deployment](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->