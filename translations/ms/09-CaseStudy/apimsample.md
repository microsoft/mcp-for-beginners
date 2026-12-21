# Kajian Kes: Dedahkan REST API dalam API Management sebagai pelayan MCP

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Masa:** 20–40 minit, tidak termasuk persediaan akaun dan
peruntukan awan. Lengkapkan [kajian kes dokumentasi](./docs-mcp/README.md)
dan semak [keselamatan](../02-Security/README.md) terlebih dahulu. Latihan tanpa kos
di bawah hanya memerlukan senario contoh; panduan portal pilihan
memerlukan langganan Azure, tika API Management, REST API yang diimport,
VS Code dan akses Copilot. Sumber Azure mungkin dikenakan caj.

Titik akhir API ialah alamat untuk sesuatu operasi. Gerbang berada di hadapan
API dan menggunakan peraturan yang dikonfigurasikan pada permintaan. Token Web JSON (JWT) boleh membawa
tuntutan yang digunakan untuk kebenaran; had kadar mengehadkan permintaan dalam tempoh masa tertentu.

## Objektif pembelajaran

- Terangkan cara operasi API menjadi alat MCP melalui gerbang.
- Pilih operasi baca sahaja dan kenal pasti keperluan akses serta had kadarnya.

Azure API Management meletakkan gerbang di hadapan API. Bergantung pada
konfigurasi anda, gerbang boleh menyemak kelayakan, mengehadkan kadar permintaan dan menghalakan
permintaan ke titik akhir bahagian belakang. Ia juga menawarkan
[keupayaan gerbang AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Mengapa MCP + Azure API Management?

Alat MCP boleh menggunakan operasi API sedia ada. API Management mendedahkan operasi terpilih
melalui pelayan MCP sambil menggunakan dasar gerbang yang anda konfigurasikan.

## Gambaran keseluruhan

Kajian kes ini meneroka cara mendedahkan operasi API terpilih sebagai alat MCP.

Aliran kerja portal pilihan mengikuti
[arahan API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Sokongan penggunaan anda untuk semakan sasaran mesti diuji secara berasingan.
Untuk mengesahkan sokongan MCP 2026-07-28 bagi titik akhir Streamable HTTP,
gunakan klien SDK moden yang ketat
untuk menghantar `server/discover`, memeriksa `supportedVersions`dan menguji
`tools/list` serta klien baca sahaja `tools/call`. Klien
[dokumentasi](./docs-mcp/solution/python/README.md) menunjukkan bahawa
sempadan penemuan; penggunaan APIM juga memerlukan persediaan pengesahannya sendiri.

## Ciri utama

- Pilih operasi yang didedahkan sebagai alat.
- Konfigurasikan dasar, seperti had kadar, untuk operasi tersebut.

## Berlatih tanpa menggunakan sumber

Bayangkan API dengan `GET /orders/{id}` dan `DELETE /orders/{id}`. Pilih operasi
baca sahaja `GET` sebagai alat pertama. Catat ID pesanan yang diperlukan,
kebenaran yang diperlukan oleh pemanggil dan perkara yang patut berlaku apabila pesanan
tiada. Had kadar melindungi kapasiti tetapi tidak memberikan kebenaran akses; jangan
dedahkan operasi pemadaman tanpa keperluan perniagaan dan kelulusan yang jelas.

## Pilihan: Import API

Jika tika API Management anda tidak mengandungi API, ikuti
[Import dan terbitkan API bahagian belakang](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Pilihan: Dedahkan API sebagai pelayan MCP

Untuk mendedahkan titik akhir API, ikuti langkah-langkah ini:

1. Pergi ke Azure Portal dan alamat berikut <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Pergi ke tika API Management anda.

1. Dalam menu sebelah kiri, pilih APIs > MCP Servers > + Create new MCP Server.

1. Dalam API, pilih REST API untuk didedahkan sebagai pelayan MCP.

1. Pilih satu atau lebih Operasi API untuk didedahkan sebagai alat. Anda boleh memilih semua operasi atau operasi tertentu sahaja.

    ![Pilih kaedah untuk didedahkan](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Pilih **Cipta**.

1. Pergi ke pilihan menu **APIs** dan **MCP Servers**, anda sepatutnya melihat paparan berikut:

    ![Lihat Pelayan MCP dalam panel utama](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Pelayan MCP telah dicipta dan operasi API didedahkan sebagai alat. Pelayan MCP disenaraikan dalam panel MCP Servers. Lajur URL menunjukkan titik akhir pelayan MCP yang boleh anda panggil untuk ujian atau dalam aplikasi klien.

## Pilihan: Konfigurasikan dasar

Dasar ialah peraturan XML yang digunakan pada permintaan. Contoh berikut mengehadkan panggilan
mengikut alamat IP klien. Had kadar tidak menggantikan pengesahan atau kebenaran.

Berikut ialah cara menyediakan dasar untuk mengehadkan kadar Pelayan MCP anda:

1. Dalam portal, di bawah APIs, pilih **MCP Servers**.

1. Pilih pelayan MCP yang anda cipta.

1. Dalam menu sebelah kiri, di bawah MCP, pilih **Policies**.

1. Dalam editor dasar, tambah atau edit dasar yang mahu anda gunakan pada alat pelayan MCP. Dasar ditakrifkan dalam format XML. Contohnya, anda boleh menambah dasar untuk mengehadkan panggilan kepada alat pelayan MCP (dalam contoh ini, 5 panggilan setiap 30 saat bagi setiap alamat IP klien). Berikut ialah XML yang akan mengehadkan kadarnya:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Berikut ialah imej editor dasar:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Cuba sendiri

Mari pastikan Pelayan MCP kita berfungsi seperti yang dimaksudkan.

> [!NOTE]
> Azure API Management pada masa ini mendedahkan pelayan ini melalui titik akhir
> HTTP `/mcp` . Pengangkutan HTTP+SSE yang lebih lama `/sse` telah ditamatkan dan
> sepatutnya digunakan hanya dengan klien legasi.

VS Code dengan GitHub Copilot ialah aplikasi hos; ia mencipta klien MCP
untuk setiap pelayan yang dikonfigurasikan. Untuk persediaan natif, gunakan **MCP: Add Server** dan simpan
pelayan ke **Copilot Global** atau, jika ditawarkan, ke akar ruang kerja `.mcp.json`.
Destinasi natif ini menggunakan skema `mcpServers` :

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp"
    }
  }
}
```

Jangan gunakan `.vscode/mcp.json` untuk persediaan Copilot baharu. Fail yang diurus editor itu
menggunakan skema `servers` untuk harness Local yang telah ditamatkan. Lihat
[panduan konfigurasi MCP VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk destinasi semasa dan butiran keserasian.

Jika produk APIM anda memerlukan kunci langganan, konfigurasikan
**Ocp-Apim-Subscription-Key**. Mekanisme akses khusus APIM ini bukan
token pembawa OAuth. Berikan kunci tanpa `Bearer` awalan, dan jangan simpan
kunci itu dalam fail konfigurasi kongsi. Konfigurasi natif boleh merujuk pemboleh ubah
persekitaran:

```json
{
  "mcpServers": {
    "APIM petstore": {
      "type": "http",
      "url": "https://your-apim-service.azure-api.net/petstore-mcp/mcp",
      "headers": {
        "Ocp-Apim-Subscription-Key": "${APIM_KEY}"
      }
    }
  }
}
```

Tetapkan `APIM_KEY` dalam persekitaran yang tersedia kepada hos Copilot. Untuk penggunaan MCP yang dilindungi OAuth, ikuti
panduan keselamatan MCP APIM
[dan](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
spesifikasi kebenaran MCP semasa [;](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
kunci langganan bukan pengganti kebenaran pengguna.

Tangkapan skrin APIM yang dipautkan menunjukkan persediaan lama yang diurus editor dan mungkin tidak
sepadan dengan UI Copilot semasa. Langkah UI VS Code dan titik akhir jauh belum
diuji dalam pelajaran ini.

### Gunakan mod Agent

Selepas menambah pelayan melalui destinasi Copilot natif, buka mod Agent
dan semak sama ada alatnya disenaraikan. UI semasa mungkin berbeza daripada
tangkapan skrin yang dipautkan, yang menunjukkan aliran persediaan terdahulu.

Sepatutnya terdapat ikon Tools seperti ini, yang menyenaraikan alat terdedah daripada pelayan anda:

![Alat daripada pelayan](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klik ikon alat dan anda sepatutnya melihat senarai alat seperti ini:

    ![Alat](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Masukkan arahan dalam sembang untuk memanggil alat. Contohnya, jika anda memilih alat untuk mendapatkan maklumat tentang pesanan, anda boleh bertanya kepada ejen tentang sesuatu pesanan. Berikut ialah contoh arahan:

    ```text
    get information from order 2
    ```

    Ikon alat akan dipaparkan dan meminta anda meneruskan panggilan alat. Pilih untuk meneruskan pelaksanaan alat; anda sepatutnya melihat output seperti berikut:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Semak dan selesaikan masalah

Bagi alat pesanan baca sahaja, jangkakan respons untuk pesanan yang dibenarkan oleh pemanggil untuk dibaca,
atau ralat yang jelas jika pesanan itu tidak wujud. Respons sebenar
bergantung pada bahagian belakang; ID pesanan contoh tidak dijamin wujud.
Jika pelayan tidak disenaraikan dalam VS Code, semak URL dan konfigurasi berdasarkan
[panduan konfigurasi MCP VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
. Bagi permintaan yang ditolak, semak dasar langganan dan kebenaran APIM;
jangan sekali-kali menampal kunci ke dalam fail yang dikawal versi sumber. Jika penemuan gagal, sahkan
versi protokol yang disokong oleh gerbang yang digunakan, dan jangan anggap bahawa titik akhir HTTP
itu ialah versi semasa.

## Ringkasan

Gerbang mendedahkan operasi API terpilih sebagai alat dan menggunakan dasar yang
dikonfigurasikan. Pemilihan, kebenaran dan pengehadan kadar ialah keputusan yang berasingan.
Alih keluar sebarang sumber yang dicipta untuk latihan ini apabila tidak lagi diperlukan, dengan mengikuti
dasar pembersihan dan pengekalan organisasi anda.


## Rujukan

Berikut ialah sumber untuk mengetahui lebih lanjut:

- [Tutorial tentang Azure API Management dan MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Contoh Python: Lindungi pelayan MCP jauh menggunakan Azure API Management (eksperimen)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Makmal kebenaran klien MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Gunakan sambungan Azure API Management untuk VS Code bagi mengimport dan mengurus API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Daftarkan dan temui pelayan MCP jauh dalam Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Gerbang AI](https://github.com/Azure-Samples/AI-Gateway) Repositori hebat yang menunjukkan pelbagai keupayaan AI dengan Azure API Management
- [Bengkel Gerbang AI](https://azure-samples.github.io/AI-Gateway/)  Mengandungi bengkel menggunakan Azure Portal, cara yang bagus untuk mula menilai keupayaan AI.

## Langkah seterusnya

- Kajian kes pilihan sebelumnya: [Azure DevOps dan YouTube](./UpdateADOItemsFromYT.md)
- Kajian kes pilihan seterusnya: [Penerbitan sosial](./publora-social-publishing.md)
- Kembali ke: [Gambaran keseluruhan kajian kes](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->