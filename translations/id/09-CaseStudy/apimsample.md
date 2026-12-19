# Studi Kasus: Mengekspos REST API di API Management sebagai server MCP

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tingkat:** Menengah. **Waktu:** 20–40 menit, tidak termasuk penyiapan akun dan
penyediaan cloud. Selesaikan [dokumentasi kasus](./docs-mcp/README.md)
dan tinjau [keamanan](../02-Security/README.md) terlebih dahulu. Latihan tanpa biaya
di bawah hanya memerlukan skenario contoh; panduan portal opsional
memerlukan langganan Azure, instans API Management, REST API yang diimpor,
VS Code, dan akses Copilot. Sumber daya Azure dapat dikenai biaya.

Titik akhir API adalah alamat untuk suatu operasi. Gateway berada di depan
API dan menerapkan aturan yang dikonfigurasi pada permintaan. JSON Web Token (JWT) dapat memuat
klaim yang digunakan untuk otorisasi; batas laju membatasi permintaan dalam jangka waktu tertentu.

## Tujuan pembelajaran

- Jelaskan bagaimana operasi API menjadi alat MCP melalui gateway.
- Pilih operasi hanya-baca dan identifikasi kebutuhan akses serta batas lajunya.

Azure API Management menempatkan gateway di depan API. Bergantung pada
konfigurasi Anda, gateway dapat memeriksa kredensial, membatasi laju permintaan, dan merutekan
permintaan ke titik akhir backend. Layanan ini juga menawarkan
[kemampuan gateway AI](https://learn.microsoft.com/en-us/azure/api-management/genai-gateway-capabilities).

## Mengapa MCP + Azure API Management?

Alat MCP dapat menggunakan operasi API yang sudah ada. API Management mengekspos operasi tertentu
melalui server MCP sambil menerapkan kebijakan gateway yang Anda konfigurasi.

## Gambaran umum

Kasus ini membahas cara mengekspos operasi API tertentu sebagai alat MCP.

Alur kerja portal opsional mengikuti
[petunjuk API Management](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server).
Dukungan deployment Anda untuk revisi yang dituju harus diuji secara terpisah.
Untuk memverifikasi dukungan MCP 2026-07-28 bagi titik akhir Streamable HTTP,
gunakan klien SDK modern yang ketat
untuk mengirimkan `server/discover`, memeriksa `supportedVersions`dan menguji
`tools/list` serta yang hanya-baca `tools/call`. Klien
[dokumentasi](./docs-mcp/solution/python/README.md) menunjukkan
batas penemuan; deployment APIM juga memerlukan penyiapan autentikasinya sendiri.

## Fitur utama

- Pilih operasi mana yang diekspos sebagai alat.
- Konfigurasikan kebijakan, seperti batas laju, untuk operasi tersebut.

## Berlatih tanpa melakukan deployment

Bayangkan sebuah API dengan `GET /orders/{id}` dan `DELETE /orders/{id}`. Pilih operasi
hanya-baca `GET` sebagai alat pertama. Catat ID pesanan yang diperlukan,
izin yang diperlukan pemanggil, dan apa yang seharusnya terjadi jika pesanan
tidak ditemukan. Batas laju melindungi kapasitas, tetapi tidak mengotorisasi akses; jangan
mengekspos operasi penghapusan tanpa kebutuhan bisnis dan persetujuan yang jelas.

## Opsional: Impor API

Jika instans API Management Anda belum memiliki API, ikuti
[Impor dan publikasikan API backend](https://learn.microsoft.com/en-us/azure/api-management/import-and-publish#import-and-publish-a-backend-api).

## Opsional: Ekspos API sebagai server MCP

Untuk mengekspos titik akhir API, ikuti langkah-langkah berikut:

1. Buka Azure Portal dan alamat berikut <https://portal.azure.com/?Microsoft_Azure_ApiManagement=mcp> 
Buka instans API Management Anda.

1. Di menu sebelah kiri, pilih APIs > MCP Servers > + Create new MCP Server.

1. Di bagian API, pilih REST API yang akan diekspos sebagai server MCP.

1. Pilih satu atau beberapa Operasi API untuk diekspos sebagai alat. Anda dapat memilih semua operasi atau hanya operasi tertentu.

    ![Pilih metode yang akan diekspos](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/create-mcp-server-small.png)


1. Pilih **Buat**.

1. Buka opsi menu **APIs** dan **MCP Servers**, Anda akan melihat tampilan berikut:

    ![Lihat Server MCP di panel utama](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-list.png)

    Server MCP dibuat dan operasi API diekspos sebagai alat. Server MCP tercantum di panel MCP Servers. Kolom URL menampilkan titik akhir server MCP yang dapat Anda panggil untuk pengujian atau di dalam aplikasi klien.

## Opsional: Konfigurasikan kebijakan

Kebijakan adalah aturan XML yang diterapkan pada permintaan. Contoh berikut membatasi panggilan
berdasarkan alamat IP klien. Batas laju tidak menggantikan autentikasi atau otorisasi.

Berikut cara menyiapkan kebijakan untuk membatasi laju server MCP Anda:

1. Di portal, pada bagian APIs, pilih **MCP Servers**.

1. Pilih server MCP yang Anda buat.

1. Di menu sebelah kiri, pada bagian MCP, pilih **Policies**.

1. Di editor kebijakan, tambahkan atau edit kebijakan yang ingin diterapkan pada alat server MCP. Kebijakan ditentukan dalam format XML. Misalnya, Anda dapat menambahkan kebijakan untuk membatasi panggilan ke alat server MCP (dalam contoh ini, 5 panggilan per 30 detik untuk setiap alamat IP klien). Berikut XML yang akan membatasi lajunya:

    ```xml
     <rate-limit-by-key calls="5" 
       renewal-period="30" 
       counter-key="@(context.Request.IpAddress)" 
       remaining-calls-variable-name="remainingCallsPerIP" 
    />
    ```

    Berikut gambar editor kebijakan:

    ![Policy editor](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/mcp-server-policies-small.png)
 
## Coba

Mari pastikan server MCP berfungsi sebagaimana mestinya.

> [!NOTE]
> Azure API Management saat ini mengekspos server ini melalui titik akhir Streamable
> HTTP `/mcp` . Transport HTTP+SSE yang lebih lama `/sse` sudah tidak digunakan lagi dan
> sebaiknya hanya digunakan dengan klien lama.

VS Code dengan GitHub Copilot adalah aplikasi host; aplikasi ini membuat klien MCP
untuk setiap server yang dikonfigurasi. Untuk penyiapan native, gunakan **MCP: Add Server** lalu simpan
server ke **Copilot Global** atau, jika tersedia, ke akar ruang kerja `.mcp.json`.
. Tujuan native ini menggunakan skema `mcpServers` :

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

Jangan gunakan `.vscode/mcp.json` untuk penyiapan Copilot baru. File yang dikelola editor itu
menggunakan skema `servers` untuk Local harness yang sudah tidak digunakan lagi. Lihat
[panduan konfigurasi MCP VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
untuk mengetahui tujuan dan detail kompatibilitas terkini.

Jika produk APIM Anda memerlukan kunci langganan, konfigurasikan
**Ocp-Apim-Subscription-Key**. Mekanisme akses khusus APIM ini bukan
token bearer OAuth. Berikan kunci tanpa `Bearer` awalan, dan jangan menyimpannya
dalam file konfigurasi bersama. Konfigurasi native dapat merujuk ke sebuah
variabel lingkungan:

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

Tetapkan `APIM_KEY` di lingkungan yang tersedia bagi host Copilot. Untuk deployment MCP yang
dilindungi OAuth, ikuti
[panduan keamanan MCP APIM](https://learn.microsoft.com/en-us/azure/api-management/secure-mcp-servers)
dan [spesifikasi otorisasi MCP terkini](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization);
kunci langganan bukan pengganti otorisasi pengguna.

Tangkapan layar APIM yang ditautkan menampilkan penyiapan lama yang dikelola editor dan mungkin tidak
sesuai dengan antarmuka Copilot saat ini. Langkah-langkah antarmuka VS Code dan titik akhir jarak jauh belum
diuji dalam pelajaran ini.

### Gunakan mode Agent

Setelah menambahkan server melalui tujuan Copilot native, buka mode Agent
dan periksa apakah alatnya tercantum. Antarmuka saat ini mungkin berbeda dari
tangkapan layar yang ditautkan, yang menampilkan alur penyiapan lama.

Seharusnya ada ikon Tools seperti berikut, yang menampilkan alat-alat yang diekspos dari server Anda:

![Alat dari server](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/tools-button-visual-studio-code.png)

1. Klik ikon alat dan Anda akan melihat daftar alat seperti berikut:

    ![Alat](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/select-tools-visual-studio-code.png)

1. Masukkan prompt di obrolan untuk memanggil alat. Misalnya, jika Anda memilih alat untuk mendapatkan informasi tentang pesanan, Anda dapat bertanya kepada agen tentang suatu pesanan. Berikut contoh prompt:

    ```text
    get information from order 2
    ```

    Ikon alat akan muncul dan meminta Anda melanjutkan pemanggilan alat. Pilih untuk melanjutkan menjalankan alat; Anda akan melihat keluaran seperti berikut:

    ![Result from prompt](https://learn.microsoft.com/en-us/azure/api-management/media/export-rest-mcp-server/chat-results-visual-studio-code.png)

    **what you see above depends on what tools you've setup, but the ideas is that you get a textual response like above**

## Periksa dan atasi masalah

Untuk alat pesanan hanya-baca, harapkan respons untuk pesanan yang boleh dibaca oleh
pemanggil, atau kesalahan eksplisit jika pesanan tidak ada. Respons persisnya
bergantung pada backend; ID pesanan contoh belum tentu ada.
Jika server tidak tercantum di VS Code, periksa URL dan konfigurasi dengan merujuk ke
[panduan konfigurasi MCP VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Untuk permintaan yang ditolak, periksa langganan APIM dan kebijakan otorisasi;
jangan pernah menempelkan kunci ke file yang dikontrol versi. Jika penemuan gagal, verifikasi
versi protokol yang didukung oleh gateway yang di-deploy, alih-alih menganggap titik akhir
HTTP tersebut sudah menggunakan versi terkini.

## Ringkasan

Gateway mengekspos operasi API tertentu sebagai alat dan menerapkan kebijakan
yang dikonfigurasi. Pemilihan, otorisasi, dan pembatasan laju adalah keputusan yang terpisah.
Hapus sumber daya apa pun yang dibuat untuk latihan ini jika sudah tidak diperlukan, dengan mengikuti
kebijakan pembersihan dan retensi organisasi Anda.


## Referensi

Berikut beberapa bacaan untuk mempelajari lebih lanjut:

- [Tutorial tentang Azure API Management dan MCP](https://learn.microsoft.com/en-us/azure/api-management/export-rest-mcp-server)
- [Contoh Python: Mengamankan server MCP jarak jauh menggunakan Azure API Management (eksperimental)](https://github.com/Azure-Samples/remote-mcp-apim-functions-python)

- [Lab otorisasi klien MCP](https://github.com/Azure-Samples/AI-Gateway/tree/main/labs/mcp-client-authorization)

- [Gunakan ekstensi Azure API Management untuk VS Code guna mengimpor dan mengelola API](https://learn.microsoft.com/en-us/azure/api-management/visual-studio-code-tutorial)

- [Daftarkan dan temukan server MCP jarak jauh di Azure API Center](https://learn.microsoft.com/en-us/azure/api-center/register-discover-mcp-server)
- [Gateway AI](https://github.com/Azure-Samples/AI-Gateway) Repositori bagus yang menunjukkan banyak kemampuan AI dengan Azure API Management
- [Lokakarya Gateway AI](https://azure-samples.github.io/AI-Gateway/)  Berisi lokakarya yang menggunakan Azure Portal, cara yang bagus untuk mulai mengevaluasi kemampuan AI.

## Selanjutnya

- Kasus opsional sebelumnya: [Azure DevOps dan YouTube](./UpdateADOItemsFromYT.md)
- Kasus opsional berikutnya: [Penerbitan sosial](./publora-social-publishing.md)
- Kembali ke: [Ikhtisar studi kasus](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->