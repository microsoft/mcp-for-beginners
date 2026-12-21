# Contoh klien MCP mandiri

Pelajaran ini mengikuti [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Contoh mandiri ini melengkapi [tutorial klien](./README.md).
Pilih satu bahasa untuk melihat cara klien menemukan server dan memanggil alatnya.
Tidak semua contoh menyediakan operasi yang sama.

## Yang akan Anda pelajari

Mengenali transport, memulai klien, dan memeriksa hasil alatnya.

## Prasyarat

Selesaikan [server pertama](../01-first-server/README.md) dan
[klien pertama](./README.md) . Instal runtime bahasa dan
dependensi yang tercantum untuk contoh yang Anda pilih. Java terhubung ke server yang sudah
berjalan; contoh lainnya memulai server melalui input standar dan
output (stdio).

## Klien yang tersedia

### 1. Klien Java (`client_example_java.java`)

- **Transport**: HTTP yang dapat dialirkan
- **Server Tujuan**: `http://127.0.0.1:8080/mcp`
- **Fitur**:
  - Penemuan modern dan kapabilitas server
  - Daftar alat
  - Operasi kalkulator (tambah, kurang, kali, bagi, bantuan)
  - Mencetak hasil alat

**Untuk menjalankannya:**

File ini mendeklarasikan `SDKClient` dan menggunakan Java SDK modern resmi 2.2.0.
Mulai server Java pertama, lalu kompilasi salinan mandiri ini dengan Java 25
dan Maven 3.9.16 dari direktori ini. Contoh PowerShell ini menggunakan direktori
output sementara tanpa mengganti kode sumber solusi:

```powershell
mvn -B -ntp -f solution/java/pom.xml dependency:build-classpath "-Dmdep.outputFile=target/classpath.txt"
$classpath = Get-Content solution/java/target/classpath.txt -Raw
$output = Join-Path ([System.IO.Path]::GetTempPath()) ([Guid]::NewGuid().ToString())
New-Item $output -ItemType Directory | Out-Null
Copy-Item client_example_java.java "$output/SDKClient.java"
javac -cp $classpath -d $output "$output/SDKClient.java"
java -cp "$output$([System.IO.Path]::PathSeparator)$classpath" com.microsoft.mcp.sample.client.SDKClient
```

Hapus direktori sementara tersebut setelah selesai.
Output mencakup alat yang tersedia dan hasil untuk operasi
kalkulator serta alat bantuan.

### 2. C# Klien (`client_example_csharp.cs`)

- **Transport**: Stdio (Input Standar/Output)
- **Server Tujuan**: Server pertama .NET yang telah dikompilasi, dimulai dengan `dotnet`
- **Fitur**:
  - Memulai server secara otomatis melalui transport stdio
  - Daftar alat
  - Alat `add` tersebut (C# SDK menerbitkan metode `Add` sebagai `add`)
  - Ekstraksi hasil teks dari `CallToolResult`

**Untuk menjalankannya:** gunakan .NET SDK 10.0.404. Dari direktori ini, buat server,
lalu buat proyek konsol di samping contoh:

```bash
dotnet build ../01-first-server/solution/dotnet/dotnet.csproj --configuration Debug
dotnet new console -f net10.0 -o csharp-example
cd csharp-example
dotnet add package ModelContextProtocol --version 2.4.1
cp ../client_example_csharp.cs Program.cs
dotnet run
```

Daftar alat dan `Add 5 + 3 = Sum 8` akan muncul di output.
Pilih `csharp-example` direktori baru agar tidak menimpa file yang sudah ada.

### 3. Klien TypeScript (`client_example_typescript.ts`)

- **Transport**: Stdio (Input Standar/Output)
- **Server Tujuan**: Server TypeScript dari `01-first-server/solution/typescript`
- **Fitur**:
  - Daftar alat dan alat `add` tersebut
  - Daftar dan membaca templat sumber daya `greeting://World`
  - Daftar prompt dan prompt `review-code` tersebut
  - Menutup koneksi agar proses berakhir

**Untuk menjalankannya:** dengan Node.js 26.14.0, klien memulai server menggunakan
`node build/index.js`, jadi jalankan dari proyek TypeScript server pertama.
Pastikan `src/client_example_typescript.ts` belum ada sebelum menyalin:

```bash
cd ../01-first-server/solution/typescript
npm ci
cp ../../../02-client/client_example_typescript.ts src/
npm run build
node build/client_example_typescript.js
```

Output mencakup `Add 5 + 3 = 8`, sumber daya sapaan, dan prompt ulasan.
Salinan berada di direktori `src` proyek server pertama.

### 4. Klien Python (`client_example_python.py`)

- **Transport**: Stdio (Input Standar/Output)  
- **Server Tujuan**: Server Python dari `01-first-server/solution/python`
- **Fitur**:
  - Pola asinkron/await untuk operasi
  - Penemuan alat serta alat `add` dan `subtract` alat
  - Daftar dan membaca templat sumber daya `greeting://World`

**Untuk menjalankannya:** dari direktori ini, gunakan CPython 3.13.17 dan lingkungan virtual
dengan MCP Python SDK terpasang. Lihat
[panduan server Python pertama](../01-first-server/solution/python/README.md).

```bash
python -m pip install "mcp==2.3.0"
python client_example_python.py
```

Output mencantumkan alat, hasil penjumlahan dan pengurangan, serta sapaan.
Representasi persis hasil terstruktur bergantung pada SDK.

## Perbedaan Utama antar-Implementasi

| Bahasa | Transport | Memulai server | Eksekusi | SDK |
| --- | --- | --- | --- | --- |
| Java | HTTP yang dapat dialirkan | Eksternal | Sinkron | Java MCP SDK |
| C# | Stdio | Otomatis | Asinkron/await | .NET MCP SDK |
| TypeScript | Stdio | Otomatis | Asinkron/await | Node MCP SDK |
| Python | Stdio | Otomatis | AsyncIO | Python MCP SDK |

## Uji pemahaman Anda

Contoh mana yang memerlukan server untuk dimulai secara terpisah? Klien Java; klien stdio
memulai servernya sendiri.

## Ringkasan

Klien-klien ini menunjukkan penemuan dan pemanggilan alat melalui HTTP atau stdio.

## Selanjutnya

Lanjutkan ke [pelajaran klien LLM](../03-llm-client/README.md).

## Pemecahan Masalah

### Masalah Umum

1. **Koneksi ditolak**: Untuk Java, periksa server dan titik akhir.
2. **Modul tidak ditemukan**: Instal MCP SDK yang diperlukan untuk bahasa Anda
3. **Akses ditolak**: Periksa izin file untuk transport stdio
4. **Alat tidak ditemukan**: Pastikan server mengimplementasikan alat yang diharapkan

### Kiat Debug

1. **Aktifkan pencatatan log terperinci** di MCP SDK Anda
2. **Periksa log server** untuk menemukan pesan kesalahan
3. **Pastikan nama dan tanda tangan alat** cocok antara klien dan server
4. **Uji terlebih dahulu dengan MCP Inspector** untuk memvalidasi fungsi server

## Dokumentasi Terkait

- [Tutorial Klien Utama](./README.md)
- [Contoh Server MCP](../01-first-server/README.md)
- [MCP dengan Integrasi LLM](../03-llm-client/README.md)
- [Dokumentasi Resmi MCP](https://modelcontextprotocol.io/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->