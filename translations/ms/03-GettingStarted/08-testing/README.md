# Pengujian dan penyahpepijatan

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran perancangan:** 45–90 minit, tidak termasuk persediaan.
**Prasyarat:** [Inspector](../13-mcp-inspector/README.md) dan keselamatan
peringkat yang diterangkan dalam [laluan pembelajaran](../README.md#your-learning-path).

**Perjalanan:**
[Sebelumnya: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Seterusnya: Pelaksanaan](../09-deployment/README.md).

Sebelum anda mula menguji pelayan MCP, penting untuk memahami alat yang tersedia dan amalan terbaik untuk penyahpepijatan. Pengujian yang berkesan memastikan pelayan anda berfungsi seperti yang dijangkakan dan membantu anda mengenal pasti serta menyelesaikan masalah dengan cepat. Bahagian berikut menggariskan pendekatan yang disyorkan untuk mengesahkan pelaksanaan MCP anda.

## Gambaran keseluruhan

Pelajaran ini merangkumi cara memilih pendekatan pengujian yang sesuai dan alat pengujian yang paling berkesan.

Pintu gerbang huluan yang [dikunci kepada versi tertentu](../../.github/conformance/README.md) kini menguji
kedua-dua peranan: 37 senario pelayan wajib dan 32 senario klien Python SDK wajib
dengan kawalan negatif dan bukti wire yang disimpan. Kerja pelayan yang lulus dengan mengambil kira garis dasar
kegagalan masih melaporkan kegagalan yang diketahui; ini bukan lulus
pematuhan yang bersih. Pintu gerbang klien tiada garis dasar kegagalan, dan pengecualian
mock lama yang didokumenkan bukan bukti wire bulan Julai.

## Objektif Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Huraikan pelbagai pendekatan untuk pengujian.
- Gunakan pelbagai alat untuk menguji kod anda dengan berkesan.


## Menguji Pelayan MCP

MCP menyediakan alat untuk membantu anda menguji dan menyahpepijat pelayan anda:

- **MCP Inspector**: Alat baris perintah yang boleh dijalankan sebagai alat CLI dan juga sebagai alat visual.
- **Pengujian manual**: Anda boleh menggunakan alat seperti curl untuk membuat permintaan web, tetapi mana-mana alat yang boleh menggunakan HTTP juga sesuai.
- **Pengujian unit**: Anda boleh menggunakan rangka kerja pengujian pilihan anda untuk menguji ciri pelayan dan klien.

### Menggunakan MCP Inspector

Inspector dibina menggunakan Node.js. Arahan `npx` boleh memuat turun pakej
jika pakej itu belum tersedia secara setempat; npm mungkin menyimpan pakej yang dimuat turun dalam cache.

MCP Inspector [MCP Inspector](https://github.com/modelcontextprotocol/inspector) membantu anda:

- **Mengesan Keupayaan Pelayan**: Mengesan sumber, alat dan gesaan yang tersedia secara automatik
- **Menguji Pelaksanaan Alat**: Cuba parameter yang berbeza dan lihat respons dalam masa nyata
- **Melihat Metadata Pelayan**: Memeriksa maklumat, skema dan konfigurasi pelayan

Bina [pelayan pertama TypeScript](../01-first-server/solution/typescript/README.md)
dan jalankan arahan berikut dari direktorinya:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

Arahan ini memulakan Inspector dan pelayan setempat yang dipilih. Ikuti
pautan yang dipaparkan ke antara muka web, pilih era protokol moden dan
sambung untuk memeriksa alat, sumber dan gesaan pelayan.

Imej berikut menunjukkan Inspector 0.10.2 sebelum menyambung ke pelayan setempat;
antara muka semasa mungkin berbeza.

![Inspector versi terdahulu yang menunjukkan pelayan Node stdio yang belum disambungkan.](../../../../translated_images/ms/connect.141db0b2bd05f096.webp)

Anda juga boleh menjalankan alat ini dalam mod CLI; dalam keadaan itu, anda menambah `--cli` atribut. Berikut ialah contoh menjalankan alat dalam mod "CLI" untuk menyenaraikan semua alat pada pelayan:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Jika registri npm anda tidak dapat mencari Inspector 2.18.0, gunakan
[arahan binaan sumber](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
sebagai alternatif CLI sahaja.

### Pengujian Manual

Selain menjalankan alat inspector untuk menguji keupayaan pelayan, pendekatan serupa yang lain ialah menjalankan klien yang boleh menggunakan HTTP, seperti curl.

Permintaan HTTP moden adalah bebas. Tiada jabat tangan pemulaan atau
ID sesi protokol. Mulakan pelayan TypeScript asas yang menggunakan pengesahan [asas](../11-simple-auth/code/basic/typescript/README.md)
pada `http://127.0.0.1:8000/mcp`, dengan menetapkan `MCP_TOKEN` kepada rahsia yang dijana secara setempat
dalam kedua-dua shell. Contoh Bash berikut menggunakan curl; dalam PowerShell,
gunakan `curl.exe` dan sintaks pemboleh ubah persekitaran yang sepadan.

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

Hasil wire yang berjaya mengandungi `resultType: "complete"`. Penemuan dan senarai
juga membawa metadata cache seperti `ttlMs` dan `cacheScope`. Kaedah kemudahan Inspector dan SDK
boleh menormalkan medan ini sehingga hilang: periksa respons mentah
semasa mengesahkan kontrak wire. Semakan yang tidak disokong memulangkan ralat
`-32022`. Kelayakan yang tiada menghasilkan HTTP 401; Host dan Origin yang ditolak
menghasilkan 403. Sampel ini tidak mendedahkan strim GET kendiri.

Gunakan [JS automatik/suit protokol TS](../tests/javascript/README.md) untuk
menyemak kontrak ini secara berulang tanpa kelayakan awan.

### Pengujian Unit

Cipta ujian unit untuk alat dan sumber anda bagi memastikan semuanya berfungsi seperti yang dijangkakan. Berikut ialah contoh kod pengujian.
Pasang [keperluan pengujian Python yang dikongsi](../tests/python/README.md),
simpan contoh ini sebagai `test_example.py`dan jalankannya dalam persekitaran yang sama:

```sh
python -m pytest -q test_example.py
```

Pelaksanaan yang lulus melaporkan satu ujian.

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

Kod di atas melakukan perkara berikut:

- Menggunakan rangka kerja pytest yang membolehkan anda mencipta ujian sebagai fungsi dan menggunakan pernyataan assert.
- Mencipta pelayan MCP dengan `add` alat.
- Menggunakan `assert` pernyataan untuk menyemak bahawa syarat tertentu dipenuhi.

Untuk mendapatkan lebih banyak contoh, lihat [ujian kaedah senarai Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Dengan fail di atas, anda boleh menguji pelayan sendiri untuk memastikan keupayaan diwujudkan seperti yang sepatutnya.

Semua SDK utama mempunyai bahagian pengujian yang serupa, jadi anda boleh menyesuaikannya dengan masa jalan pilihan anda.

### Tiga alat, tiga soalan

Keputusan hijau daripada satu alat tidak menjawab soalan alat yang lain:

| Bukti | Soalan yang dijawab | Perkara yang tidak dibuktikannya |
| --- | --- | --- |
| Panggilan yang berjaya dalam Inspector 2.18.0 | Bolehkah klien ini mencapai pelayan ini dan memperoleh hasil sekali? | Semakan protokol yang dijalankan atau cara pelayan mengendalikan input yang tidak sah |
| Pemulihan pakej | Adakah versi SDK yang dikunci dipasang? | Bahawa kod menggunakan API moden atau melakukan rundingan `2026-07-28` |
| Senario pematuhan huluan yang lulus | Adakah pelayan memenuhi satu keperluan spesifikasi yang dinamakan? | Bahawa alat anda betul atau senario yang tidak anda jalankan akan lulus |

Repositori ini menjalankan pintu gerbang pematuhan huluan yang dikunci kepada versi tertentu dalam CI. Panduan
[pintu gerbang pematuhan](../../.github/conformance/README.md) menyatakan dengan tepat versi
pakej, komit dan senario, serta menyertakan pelayan yang sengaja dirosakkan
yang mesti menyebabkan kerja itu gagal. Jadikannya model untuk CI anda sendiri: kunci
suit, rekod senario yang dijalankan dan kekalkan satu lekapan negatif.

## Semak pemahaman anda

Mengapa menguji argumen alat yang tidak sah? Ini menyemak bahawa input tidak sah menghasilkan
ralat dan bukannya disalah anggap sebagai hasil yang berjaya.

## Ringkasan

Gunakan Inspector untuk penerokaan interaktif, HTTP mentah untuk butiran wire dan
ujian automatik untuk semakan yang boleh diulang.

## Contoh 

- [Kalkulator Java](../samples/java/calculator/README.md)
- [Kalkulator .NET](../samples/csharp/README.md)
- [Kalkulator JavaScript](../samples/javascript/README.md)
- [Kalkulator TypeScript](../samples/typescript/README.md)
- [Kalkulator Python](../samples/python/README.md)

## Sumber Tambahan

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## Langkah Seterusnya

- Seterusnya: [Pelaksanaan](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->