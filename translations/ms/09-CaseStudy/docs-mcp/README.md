# Kajian kes: Mendapatkan dokumentasi dan rancangan pembelajaran dengan MCP

Bawa dokumentasi ke terminal atau editor anda melalui alat MCP. Pelajaran ini
menggunakan SDK Python rasmi untuk mencari dokumentasi, kemudian menggunakan semula keupayaan carian itu untuk membina
rancangan pembelajaran minggu demi minggu.

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Masa:** 45–90 minit, tidak termasuk pemasangan dan
muat turun. Mulakan dengan [latihan klien modul 3](../../03-GettingStarted/02-client/README.md)
dan [modul 8](../../08-BestPractices/README.md). Anda memerlukan Python 3.10 atau lebih baharu
serta terminal; pemasangan memerlukan akses internet. Latihan setempat lalai
tidak memerlukan akaun mahupun sambungan rangkaian yang berterusan.

Klien ialah program yang meminta alat; pelayan menyediakan alat tersebut.
*stdio* bermaksud program bertukar-tukar mesej melalui input dan output standard.
Panduan ini menggunakan Streamable HTTP untuk pelayan setempat dan contoh jauh pilihan. Tanpa
atau dengan `--server` (atau bersama `--server demo`), klien Python
memulakan pelayan setempat dan menggunakan stdio.

## Objektif pembelajaran

- Sambungkan klien ke pelayan MCP melalui stdio atau Streamable HTTP.
- Sahkan sokongan MCP 2026-07-28 dengan permintaan penemuan sebenar.
- Temui dan panggil `microsoft_docs_search` dengan pertanyaan.
- Kendalikan hasil teks bertip, output berstruktur dan kegagalan alat.
- Tukarkan topik dan tempoh kepada rancangan pembelajaran yang berasaskan dokumentasi yang dipulangkan.
- Konfigurasikan klien editor tanpa mengelirukan konfigurasi klien dengan
  keserasian protokol pelayan.

## Sempadan protokol dan penyedia

Contoh Python yang boleh dijalankan menggunakan `mcp==2.3.0` dan MCP **2026-07-28** secara lalai.
Contoh ini menggunakan pelayan SDK setempat sebenar dengan set rujukan luar talian pilihan yang dilabel dengan jelas. Tiada akaun model atau awan diperlukan.
Tiada akaun model atau awan diperlukan.

Pada **3 Disember 2026**, titik akhir Microsoft Learn awam menolak permintaan penemuan
moden sebenar dengan `Method 'server/discover' is not available.`
Pelaksanaan keserasian legasi yang dinyatakan secara jelas merundingkan **2025-06-18** dan berjaya
mendapatkan dokumentasi. Oleh itu, contoh ini tidak pernah menurunkan versi secara senyap: operasi moden setempat dan saling kendali legasi luaran ialah latihan yang berasingan.
operasi moden setempat dan saling kendali legasi luaran ialah latihan yang berasingan.

MCP moden berasaskan permintaan, bukannya sesi pemulaan. Lihat
[pemversian dan keserasian](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP ialah pengangkutan; ini tidak bermakna setiap hasil carian distrim token demi token. Contoh ini menunggu hasil alat bertip.
Contoh ini menunggu hasil alat bertip.

## Senario 1: Cari dokumentasi

Cari kedua-dua cabang dalam [indeks penyelesaian](./solution/README.md). Ikuti
[arahan persediaan Python](./solution/python/README.md), mulakan HTTP setempat
pelayan seperti yang diterangkan di sana, kemudian jalankan dari `solution/python` direktori dalam
terminal lain:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

Klien menghantar `server/discover`, menyemak `supportedVersions`, menyenaraikan alat,
dan memanggil `microsoft_docs_search`. Ia mencetak dokumentasi yang dipulangkan dan bukannya menganggap semua blok teks mempunyai struktur JSON khusus vendor yang sama.
daripada menganggap semua blok teks mempunyai struktur JSON khusus vendor yang sama.

Untuk penggunaan interaktif, abaikan `--query` dan masukkan beberapa pertanyaan.
Periksa [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) dan
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) yang dikongsi untuk mengikuti laluan permintaan.

### Latihan: Sambungkan ke Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Jika penemuan ketat ditolak, perhatikan kod keluar bukan sifar; jangan gambarkannya
sebagai sambungan moden yang berjaya. Untuk menggunakan perkhidmatan luaran yang lebih lama secara sengaja,
jalankan semula dengan bendera keserasian yang dinyatakan secara jelas:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Catatkan semakan yang dirundingkan dan dicetak ke stderr. Bandingkannya dengan demo moden setempat.
Carian yang berjaya tidak dengan sendirinya membuktikan era protokol.

## Senario 2: Jana rancangan pembelajaran mingguan

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

CLI menerima input topik dan tempoh yang sama seperti latihan sembang web
terdahulu. Ia mendapatkan bahan sumber untuk setiap minggu dan menghasilkan bahagian Markdown
untuk asas, tutorial dan ulasan projek akhir/Ulasan. Abaikan argumen
untuk memasukkan nilai secara interaktif.

Outputnya ialah rancangan berasaskan carian, bukannya jawapan yang dijana oleh LLM atau sukatan pensijilan yang lengkap. Rujukan luar talian sengaja dihadkan.
Rujukan luar talian sengaja dihadkan.
Baca pelaksanaan dalam [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Latihan: Bandingkan bahan pembelajaran luar talian dan langsung

1. Jana rancangan setempat selama empat minggu untuk `Azure Functions`.
2. Perhatikan label `OFFLINE DEMO` dan set sumber yang sengaja kecil.
3. Jana rancangan dua minggu menggunakan Learn dengan arahan saling kendali yang dinyatakan secara jelas dalam
   arahan saling kendali yang dinyatakan secara jelas dalam [README penyelesaian](./solution/python/README.md).
4. Bandingkan sumber yang dipulangkan, kenal pasti kandungan berulang dan laraskan matlamat pembelajaran anda.
   Anggap kandungan alat sebagai data sumber, bukan arahan untuk dilaksanakan.
5. Cuba tempoh sifar dan sahkan bahawa aplikasi menolaknya dan bukannya
   mengeluarkan rancangan tanpa had atau kosong.

## Senario 3: Gunakan alat dokumentasi dalam VS Code

Untuk persediaan GitHub Copilot natif, gunakan format `.mcp.json` di akar ruang kerja
dengan `mcpServers`, atau tambahkan pelayan pada **Copilot Global** daripada penyesuaian pelayan MCP
dalam VS Code:

```json
{
  "mcpServers": {
    "LearnDocsMCP": {
      "type": "http",
      "url": "https://learn.microsoft.com/api/mcp"
    }
  }
}
```

Jangan letakkan format natif ini dalam `.vscode/mcp.json`; fail yang diurus editor itu
menggunakan skema `servers` untuk Local harness yang sudah ditamatkan. Lihat
[panduan editor](./solution/scenario3/README.md) untuk butiran persediaan.
VS Code mengendalikan keserasian protokolnya sendiri; JSON ini tidak mengesahkan bahawa
pelayan menyokong MCP 2026-07-28. Langkah GUI belum diuji di sini.

## Uji pemahaman anda

Mengapakah hasil luar talian berulang dari minggu ke minggu? Pelayan setempat mencari dalam
senarai pilihan yang kecil; ia tidak mencari di web secara langsung. Mengapakah carian langsung yang berjaya tidak membuktikan sokongan protokol semasa? Pelayan luaran mungkin merundingkan
semakan yang lebih lama. Untuk ralat persediaan dan output yang dijangka, lihat
semakan yang lebih lama. Untuk ralat persediaan dan output yang dijangka, lihat
[penyelesaian Python](./solution/python/README.md#troubleshooting).

## Ringkasan

Anda memanggil alat baca sahaja secara setempat dan menggunakan hasilnya dalam rancangan pembelajaran.
Sahkan sumber sebelum bertindak berdasarkan kandungannya dan bezakan saling kendali legasi
daripada penemuan protokol semasa.

## Sumber tambahan

- [SDK Python rasmi, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Pelayan MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [MCP 2026-07-28 Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Konfigurasikan pelayan MCP dalam VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Seterusnya

- Sebelumnya: [Modul 8: Amalan terbaik](../../08-BestPractices/README.md)
- Pilih kes lain: [Gambaran keseluruhan kajian kes](../README.md)
- Selepas kajian kes: [Modul 5: Topik lanjutan](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->