# Contoh klien MCP kendiri

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh kendiri ini melengkapi [tutorial klien](./README.md).
Pilih satu bahasa untuk melihat cara klien menemui pelayan dan memanggil alatnya.
Tidak semua contoh menawarkan operasi yang sama.

## Perkara yang akan anda pelajari

Kenal pasti pengangkutan, mulakan klien dan periksa hasil alatnya.

## Prasyarat

Selesaikan pelajaran [pelayan pertama](../01-first-server/README.md) dan
[klien pertama](./README.md) . Pasang masa jalan bahasa dan
kebergantungan yang disenaraikan untuk contoh yang anda pilih. Java bersambung ke pelayan yang sudah
berjalan; contoh lain memulakan pelayannya melalui input dan output
standard (stdio).

## Klien yang tersedia

### 1. Klien Java (`client_example_java.java`)

- **Pengangkutan**: HTTP Boleh Strim
- **Pelayan Sasaran**: `http://127.0.0.1:8080/mcp`
- **Ciri-ciri**:
  - Penemuan moden dan keupayaan pelayan
  - Penyenaraian alat
  - Operasi kalkulator (tambah, tolak, darab, bahagi, bantuan)
  - Memaparkan hasil alat

**Untuk menjalankan:**

Fail ini mengisytiharkan `SDKClient` dan menggunakan SDK Java moden rasmi 2.2.0.
Mulakan pelayan pertama Java, kemudian kompilasikan salinan kendiri ini dengan Java 25
dan Maven 3.9.16 dari direktori ini. Contoh PowerShell ini menggunakan direktori output sementara
tanpa menggantikan kod sumber penyelesaian:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Padam direktori sementara khusus itu apabila anda selesai.
Outputnya merangkumi alat yang tersedia dan hasil bagi operasi
kalkulator serta alat bantuan.

### 2. Klien# C# (`client_example_csharp.cs`)

- **Pengangkutan**: Stdio (Input Standard/Output)
- **Pelayan Sasaran**: Pelayan pertama .NET yang dikompil, dimulakan dengan `dotnet`
- **Ciri-ciri**:
  - Permulaan pelayan automatik melalui pengangkutan stdio
  - Penyenaraian alat
  - Alat `add` alat (SDK C## menerbitkan kaedah `Add` sebagai `add`)
  - Pengekstrakan hasil teks daripada `CallToolResult`

**Untuk menjalankan:** gunakan .NET SDK 10.0.404. Dari direktori ini, bina pelayan,
kemudian cipta projek konsol bersebelahan dengan contoh:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Senarai alat dan `Add 5 + 3 = Sum 8` dipaparkan dalam output.
Pilih direktori baharu `csharp-example` supaya anda tidak menulis ganti fail sedia ada.

### 3. Klien TypeScript (`client_example_typescript.ts`)

- **Pengangkutan**: Stdio (Input Standard/Output)
- **Pelayan Sasaran**: Pelayan TypeScript daripada `01-first-server/solution/typescript`
- **Ciri-ciri**:
  - Penyenaraian alat dan `add` alat
  - Penyenaraian dan pembacaan templat sumber `greeting://World`
  - Penyenaraian prompt dan `review-code` prompt
  - Menutup sambungan supaya proses ditamatkan

**Untuk menjalankan:** dengan Node.js 26.14.0, klien memulakan pelayan dengan
`node build/index.js`, jadi jalankannya dari projek TypeScript pelayan pertama.
Pastikan `src/client_example_typescript.ts` belum wujud sebelum menyalin:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Outputnya merangkumi `Add 5 + 3 = 8`, sumber sapaan dan prompt ulasan.
Salinan itu kekal dalam direktori `src` projek pelayan pertama.

### 4. Klien Python (`client_example_python.py`)

- **Pengangkutan**: Stdio (Input Standard/Output)  
- **Pelayan Sasaran**: Pelayan Python daripada `01-first-server/solution/python`
- **Ciri-ciri**:
  - Asinkron/corak await untuk operasi
  - Penemuan alat dan alat `add` serta `subtract` alat
  - Penyenaraian dan pembacaan templat sumber `greeting://World`

**Untuk menjalankan:** dari direktori ini, gunakan CPython 3.13.17 dan persekitaran maya
dengan SDK MCP Python dipasang. Rujuk
[panduan pelayan pertama Python](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Output menyenaraikan alat, hasil bagi penambahan dan penolakan, serta sapaan.
Perwakilan tepat bagi hasil berstruktur bergantung pada SDK.

## Perbezaan Utama antara Pelaksanaan

| Bahasa | Pengangkutan | Permulaan pelayan | Pelaksanaan | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP Boleh Strim | Luaran | Segerak | SDK MCP Java |
| C# | Stdio | Automatik | Asinkron/await | SDK MCP .NET |
| TypeScript | Stdio | Automatik | Asinkron/await | SDK MCP Node |
| Python | Stdio | Automatik | AsyncIO | SDK MCP Python |

## Uji pemahaman anda

Contoh manakah yang memerlukan pelayan dimulakan secara berasingan? Klien Java; klien
stdio memulakan pelayannya sendiri.

## Ringkasan

Klien ini menunjukkan penemuan dan panggilan alat menggunakan HTTP atau stdio.

## Langkah seterusnya

Teruskan ke [pelajaran klien LLM](../03-llm-client/README.md).

## Penyelesaian masalah

### Isu Lazim

1. **Sambungan ditolak**: Bagi Java, periksa pelayan dan titik akhir.
2. **Modul tidak ditemui**: Pasang SDK MCP yang diperlukan untuk bahasa anda
3. **Kebenaran ditolak**: Periksa kebenaran fail bagi pengangkutan stdio
4. **Alat tidak ditemui**: Sahkan bahawa pelayan melaksanakan alat yang dijangka

### Petua Penyahpepijatan

1. **Dayakan pengelogan terperinci** dalam SDK MCP anda
2. **Periksa log pelayan** untuk mesej ralat
3. **Sahkan nama dan tandatangan alat** sepadan antara klien dengan pelayan
4. **Uji dahulu dengan MCP Inspector** untuk mengesahkan kefungsian pelayan

## Dokumentasi Berkaitan

- [Tutorial Klien Utama](./README.md)
- [Contoh Pelayan MCP](../01-first-server/README.md)
- [MCP dengan Integrasi LLM](../03-llm-client/README.md)
- [Dokumentasi Rasmi MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->