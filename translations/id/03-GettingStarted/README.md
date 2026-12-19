# Memulai

Pelajaran ini mengacu pada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Bangun Server MCP Pertama Anda](../../../translated_images/id/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Klik gambar di atas untuk menonton video pelajaran ini)_

## Jalur belajar Anda

Selesaikan terlebih dahulu [konsep inti](../01-CoreConcepts/README.md). Lalu ikuti pelajaran berikut
secara berurutan. Sebuah **server** menyediakan alat atau data; sebuah **klien** terhubung
dengannya. Model bahasa besar (LLM) bersifat opsional untuk dua pelajaran pertama.
Stdio berarti masukan dan keluaran standar: aliran data yang digunakan host untuk bertukar
pesan dengan proses server lokal.

1. [Bangun server pertama Anda](01-first-server/README.md).
2. [Buat klien](02-client/README.md).
3. [Tambahkan LLM ke klien Anda](03-llm-client/README.md).
4. [Gunakan server di Visual Studio Code](04-vscode/README.md).
5. [Gunakan transportasi stdio lokal](05-stdio-server/README.md).
6. [Gunakan HTTP Streamable](06-http-streaming/README.md).
7. [Periksa dan debug server](13-mcp-inspector/README.md).

Selanjutnya, pelajari [keamanan MCP](../02-Security/README.md), lalu
[autentikasi sederhana](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), dan
[keamanan Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Kembali ke sini untuk [pengujian](08-testing/README.md) dan
[penerapan](09-deployment/README.md), lalu lanjutkan ke
[implementasi praktis](../04-PracticalImplementation/README.md).

### Jalur opsional

Jelajahi [Microsoft Foundry Toolkit](07-aitk/README.md) atau
[host MCP lainnya](12-mcp-hosts/README.md) setelah Anda dapat menjalankan server lokal.
Setelah menempuh jalur inti, cobalah [penggunaan server tingkat lanjut](10-advanced/README.md),
[permintaan stateless dan pegangan eksplisit](17-stateless-core/README.md),
[masukan pengguna dengan beberapa kali bolak-balik](18-multi-round-trip/README.md) (termasuk
mode URL: ajukan pertanyaan di browser tanpa mengekspos kredensial),
[langganan dan peristiwa perubahan](19-subscriptions/README.md),
[migrasikan peer November dan buktikan protokol mana yang dijalankan](20-migrate-legacy-peer/README.md), atau
[MCP Apps](15-mcp-apps/README.md). Topik-topik ini melampaui jalur pemula.

Demo Sampling mandiri telah dihapus. Lihat
[perpindahan pelajaran 3.14](14-sampling/README.md): minta masukan pengguna di 3.18, atau panggil
model secara langsung di 5.6.

**Opsional – memerlukan cloud:** [Apa itu Foundry Toolbox?](16-foundry-toolbox/README.md)
menampilkan daftar alat dalam toolbox Microsoft Foundry. Fitur ini memerlukan sumber daya Azure (berbayar)
dan tidak termasuk dalam jalur pemula gratis.

Model Context Protocol (MCP) adalah protokol terbuka yang menstandardisasi cara aplikasi menyediakan konteks kepada LLM. Anggap MCP seperti port USB-C untuk aplikasi AI—protokol ini menyediakan cara standar untuk menghubungkan model AI ke berbagai sumber data dan alat.

## Tujuan Pembelajaran

Di akhir pelajaran ini, Anda akan mampu:

- Menyiapkan lingkungan pengembangan MCP untuk C#, Java, Python, TypeScript, dan JavaScript
- Membangun dan menerapkan server MCP dasar dengan fitur khusus (sumber daya, prompt, dan alat)
- Membuat aplikasi host yang terhubung ke server MCP
- Menguji dan men-debug implementasi MCP
- Memahami tantangan umum dalam penyiapan dan solusinya
- Menghubungkan implementasi MCP Anda ke layanan LLM populer

## Menyiapkan Lingkungan MCP Anda

Sebelum mulai bekerja dengan MCP, penting untuk menyiapkan lingkungan pengembangan dan memahami alur kerja dasarnya. Bagian ini akan memandu Anda melalui langkah-langkah penyiapan awal agar Anda dapat memulai dengan lancar menggunakan MCP.

### Prasyarat

Sebelum mulai mengembangkan MCP, pastikan Anda memiliki:

- **Lingkungan Pengembangan**: Untuk bahasa pilihan Anda (C#, Java, Python, TypeScript, atau JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm, atau editor kode modern lainnya
- **Manajer Paket**: NuGet, Maven/Gradle, pip, atau npm/yarn
- **Kunci API**: Hanya untuk contoh yang memanggil layanan AI eksternal; server
  dan klien lokal pertama tidak memerlukannya. Jangan masukkan kunci ke dalam kontrol versi sumber.


### SDK Resmi

Dalam bab-bab berikutnya, Anda akan melihat solusi yang dibuat menggunakan Python, TypeScript,
Java, dan .NET. Berikut adalah SDK resminya.

Dukungan SDK untuk MCP `2026-07-28` diluncurkan secara terpisah untuk tiap bahasa.
Sebelum menjalankan contoh, periksa versi paket dan catatan rilis SDK
untuk mengetahui revisi protokol yang didukung. Lihat
[daftar SDK resmi](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Dikembangkan bersama Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Dikembangkan bersama Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Implementasi resmi TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Implementasi resmi Python (`MCPServer`, yang disebut `FastMCP` sebelum SDK 2.x)
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Implementasi resmi Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Dikembangkan bersama Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Implementasi resmi Rust
- [SDK Go](https://github.com/modelcontextprotocol/go-sdk) - Implementasi resmi Go

## Uji pemahaman Anda

1. Apa perbedaan antara klien MCP dan server MCP?
2. Transportasi mana yang menjalankan server lokal sebagai subproses?
3. Apa yang perlu Anda pelajari sebelum mengekspos server kepada pengguna lain?

Klien MCP terhubung ke server, yang menyediakan kemampuan seperti alat.
Transportasi stdio menggunakan subproses lokal. Pelajari tahap keamanan sebelum
menyediakan server bagi orang lain.

## Inti Pembelajaran

- Menyiapkan lingkungan pengembangan MCP mudah dilakukan dengan SDK khusus untuk tiap bahasa
- Membangun server MCP melibatkan pembuatan dan pendaftaran alat dengan skema yang jelas
- Klien MCP terhubung ke server dan model untuk memanfaatkan kemampuan tambahan
- Pengujian dan debugging sangat penting untuk implementasi MCP yang andal
- Pilihan penerapan berkisar dari pengembangan lokal hingga solusi berbasis cloud

## Berlatih

Kami menyediakan serangkaian contoh yang melengkapi latihan di semua bab dalam bagian ini. Selain itu, setiap bab juga memiliki latihan dan tugasnya sendiri

- [Kalkulator Java](./samples/java/calculator/README.md)
- [Kalkulator .NET](./samples/csharp/README.md)
- [Kalkulator JavaScript](./samples/javascript/README.md)
- [Kalkulator TypeScript](./samples/typescript/README.md)
- [Kalkulator Python](./samples/python/README.md)

## Sumber Daya Tambahan

- [Membangun Agen menggunakan Model Context Protocol di Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Selanjutnya

Mulailah dengan pelajaran pertama: [Membuat Server MCP pertama Anda](01-first-server/README.md)

Setelah Inspector, ikuti tahap keamanan dan pengujian dalam
[jalur belajar Anda](#your-learning-path) sebelum melanjutkan ke Modul 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->