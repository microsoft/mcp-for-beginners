# Bermula

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Bina Pelayan MCP Pertama Anda](../../../translated_images/ms/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Klik imej di atas untuk menonton video pelajaran ini)_

## Laluan pembelajaran anda

Mula-mula, lengkapkan [Konsep teras](../01-CoreConcepts/README.md). Kemudian ikuti pelajaran ini mengikut turutan
Pelajaran ini mengikut turutan. Pelayan **pelayan** mendedahkan alat atau data; klien **klien** bersambung
dengannya. Model bahasa besar (LLM) adalah pilihan untuk dua pelajaran pertama.
Stdio bermaksud input dan output standard: strim yang digunakan oleh hos untuk bertukar-tukar
mesej dengan proses pelayan setempat.

1. [Bina pelayan pertama anda](01-first-server/README.md).
2. [Cipta klien](02-client/README.md).
3. [Tambahkan LLM pada klien anda](03-llm-client/README.md).
4. [Gunakan pelayan dalam Visual Studio Code](04-vscode/README.md).
5. [Gunakan pengangkutan stdio setempat](05-stdio-server/README.md).
6. [Gunakan HTTP Boleh Strim](06-http-streaming/README.md).
7. [Periksa dan nyahpepijat pelayan](13-mcp-inspector/README.md).

Seterusnya, pelajari [keselamatan MCP](../02-Security/README.md), kemudian
[pengesahan ringkas](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md), dan
[keselamatan Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Kembali ke sini untuk [pengujian](08-testing/README.md) dan
[pengerahan](09-deployment/README.md), kemudian teruskan kepada
[pelaksanaan praktikal](../04-PracticalImplementation/README.md).

### Laluan pilihan

Terokai [Microsoft Foundry Toolkit](07-aitk/README.md) atau
[hos MCP lain](12-mcp-hosts/README.md) selepas anda dapat menjalankan pelayan setempat.
Selepas perjalanan teras, cuba [penggunaan pelayan lanjutan](10-advanced/README.md),
[permintaan tanpa keadaan dan pemegang eksplisit](17-stateless-core/README.md),
[input pengguna berbilang pusingan](18-multi-round-trip/README.md) (termasuk
mod URL: tanya dalam pelayar tanpa mendedahkan kelayakan),
[langganan dan peristiwa perubahan](19-subscriptions/README.md),
[migrasikan rakan setara November dan buktikan protokol yang dijalankan](20-migrate-legacy-peer/README.md), atau
[Aplikasi MCP](15-mcp-apps/README.md). Semua ini melangkaui laluan pemula.

Demo Sampling kendiri telah dialih keluar. Lihat
[tempat pelajaran 3.14 dipindahkan](14-sampling/README.md): tanya pengguna dalam 3.18, atau panggil
model secara langsung dalam 5.6.

**Pilihan – memerlukan awan:** [Apakah itu Foundry Toolbox?](16-foundry-toolbox/README.md)
menyenaraikan alat dalam kotak alat Microsoft Foundry. Ia memerlukan sumber Azure (berbayar)
dan berada di luar laluan pemula percuma.

Model Context Protocol (MCP) ialah protokol terbuka yang menyeragamkan cara aplikasi menyediakan konteks kepada LLM. Anggap MCP seperti port USB-C untuk aplikasi AI - ia menyediakan cara piawai untuk menyambungkan model AI kepada pelbagai sumber data dan alat.

## Objektif Pembelajaran

Pada akhir pelajaran ini, anda akan dapat:

- Menyediakan persekitaran pembangunan untuk MCP dalam C#, Java, Python, TypeScript dan JavaScript
- Membina dan menggunakan pelayan MCP asas dengan ciri tersuai (sumber, gesaan dan alat)
- Mencipta aplikasi hos yang bersambung kepada pelayan MCP
- Menguji dan menyahpepijat pelaksanaan MCP
- Memahami cabaran persediaan lazim dan penyelesaiannya
- Menyambungkan pelaksanaan MCP anda kepada perkhidmatan LLM popular

## Menyediakan Persekitaran MCP Anda

Sebelum mula bekerja dengan MCP, penting untuk menyediakan persekitaran pembangunan anda dan memahami aliran kerja asas. Bahagian ini akan membimbing anda melalui langkah persediaan awal bagi memastikan anda dapat bermula dengan lancar menggunakan MCP.

### Prasyarat

Sebelum memulakan pembangunan MCP, pastikan anda mempunyai:

- **Persekitaran Pembangunan**: Untuk bahasa pilihan anda (C#, Java, Python, TypeScript atau JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm atau mana-mana editor kod moden
- **Pengurus Pakej**: NuGet, Maven/Gradle, pip atau npm/yarn
- **Kunci API**: Hanya untuk contoh yang memanggil perkhidmatan AI luaran; pelayan setempat pertama
  dan klien tidak memerlukannya. Jangan masukkan kunci dalam kawalan sumber.


### SDK Rasmi

Dalam bab-bab akan datang, anda akan melihat penyelesaian yang dibina menggunakan Python, TypeScript,
Java dan .NET. Berikut ialah SDK rasmi.

Sokongan SDK untuk MCP `2026-07-28` dilancarkan secara berasingan mengikut bahasa.
Sebelum menjalankan contoh, semak versi pakejnya dan nota keluaran SDK
untuk mengetahui semakan protokol yang disokong. Lihat
[senarai SDK rasmi](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Diselenggarakan dengan kerjasama Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Diselenggarakan dengan kerjasama Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - Pelaksanaan TypeScript rasmi
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - Pelaksanaan Python rasmi (`MCPServer`, yang dipanggil `FastMCP` sebelum SDK 2.x)
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - Pelaksanaan Kotlin rasmi
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Diselenggarakan dengan kerjasama Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - Pelaksanaan Rust rasmi
- [SDK Go](https://github.com/modelcontextprotocol/go-sdk) - Pelaksanaan Go rasmi

## Uji pemahaman anda

1. Apakah perbezaan antara klien MCP dengan pelayan MCP?
2. Pengangkutan manakah yang memulakan pelayan setempat sebagai subproses?
3. Apakah yang patut anda pelajari sebelum mendedahkan pelayan kepada pengguna lain?

Klien MCP bersambung kepada pelayan, yang mendedahkan keupayaan seperti alat.
Pengangkutan stdio menggunakan subproses setempat. Pelajari peringkat keselamatan sebelum
menyediakan pelayan kepada orang lain.

## Perkara Utama

- Menyediakan persekitaran pembangunan MCP adalah mudah dengan SDK khusus bahasa
- Membina pelayan MCP melibatkan penciptaan dan pendaftaran alat dengan skema yang jelas
- Klien MCP bersambung kepada pelayan dan model untuk memanfaatkan keupayaan tambahan
- Pengujian dan penyahpepijatan penting untuk pelaksanaan MCP yang boleh dipercayai
- Pilihan pengerahan merangkumi pembangunan setempat hingga penyelesaian berasaskan awan

## Latihan

Kami menyediakan satu set sampel yang melengkapi latihan yang akan anda temui dalam semua bab di bahagian ini. Selain itu, setiap bab juga mempunyai latihan dan tugasan tersendiri

- [Kalkulator Java](./samples/java/calculator/README.md)
- [Kalkulator .NET](./samples/csharp/README.md)
- [Kalkulator JavaScript](./samples/javascript/README.md)
- [Kalkulator TypeScript](./samples/typescript/README.md)
- [Kalkulator Python](./samples/python/README.md)

## Sumber Tambahan

- [Bina Ejen menggunakan Model Context Protocol di Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Langkah seterusnya

Mulakan dengan pelajaran pertama: [Mencipta Pelayan MCP pertama anda](01-first-server/README.md)

Selepas Inspector, ikuti peringkat keselamatan dan pengujian dalam
[laluan pembelajaran anda](#your-learning-path) sebelum meneruskan ke Modul 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->