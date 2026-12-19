# Alirkan progres perhitungan MCP melalui HTTP

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan server dan klien Java yang mengalirkan progres perhitungan melalui HTTP.

## Prasyarat

Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 dan MCP Java SDK 2.2.0.
Tinjau [pelajaran Streamable HTTP](../../README.md) terlebih dahulu.

## Yang akan Anda pelajari

- Menyediakan operasi aritmetika sebagai alat MCP sungguhan melalui Streamable HTTP.
- Mengirim notifikasi progres sebelum perhitungan selesai.
- Mengonsumsi progres yang dialirkan dan hasil akhir dengan SDK resmi.
- Mengembalikan kesalahan alat secara eksplisit untuk operasi yang tidak valid.

**Catatan lama:** Demonstrasi ad-hoc sebelumnya `GET /calculate` SSE telah
digantikan oleh `POST /mcp`. SSE tetap membingkai respons POST yang dialirkan; SSE
bukan transport lama terpisah ataupun koneksi GET yang dapat dilanjutkan.

## Penyiapan

Di dalam `calculator-server` direktori:

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Server terikat pada `127.0.0.1:8080` dan hanya mengizinkan header Host dan Origin loopback
. Server tidak memerlukan sesi atau jabat tangan inisialisasi.
Contoh lokal ini tidak memiliki autentikasi; jangan publikasikan.

Di terminal lain, dari `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Di macOS dan Linux, gunakan `/` di jalur JAR.

## Cara kerja streaming

`CalculatorController.calculate` adalah sebuah `@McpTool` metode. Parameternya
`McpSyncNotifier` memberi tahu Spring AI untuk mengalirkan respons.
`notifier.progress` mengirim notifikasi progres sebelum alat mengembalikan
hasil MCP akhir. SDK menangani pembingkaian HTTP dan metadata permintaan.

Klien menemukan server dan memanggil:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Anda akan melihat `Calculating: 7.0 mul 5.0`, `Calculation complete`, dan
hasil alat yang berisi `35.0`. Setiap hasil membawa `resultType`.

## Operasi dan kesalahan

Alat `calculate` memerlukan nilai numerik untuk `a`, nilai numerik untuk `b`, dan sebuah `op` string:
`add`, `sub`, `mul`, atau `div`. Pembagian dengan nol dan operasi yang tidak dikenal menghasilkan
kesalahan alat, bukan `NaN`.

## Pengujian

`mvn clean verify` di server akan memulai port lokal acak dan menjalankan klien
SDK resmi. Pengujian ini memeriksa penemuan, daftar alat, keempat operasi,
peristiwa progres yang berurutan, kasus kesalahan, dan daftar sumber daya serta/prompt yang kosong.
Tidak diperlukan kredensial atau layanan eksternal.

Saat server berjalan, periksa alat dari baris perintah:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

Era protokol yang ditentukan secara eksplisit menghindari nilai bawaan Inspector yang lebih lama untuk target
ad-hoc. Konten alat akhir adalah `35.0`.

Klien menggunakan `127.0.0.1:8080` sebagai endpoint tetapnya. Jika port 8080
sedang digunakan, hentikan layanan lain jika Anda memilikinya, lalu mulai server. Hentikan
aplikasi dengan Ctrl+C di terminal tempat aplikasi tersebut berjalan.

## Pemecahan masalah

Jika klien tidak dapat terhubung, periksa apakah server berjalan di
`127.0.0.1:8080`. Jika perintah Maven tidak ditemukan, instal Maven 3.9.16 dan
pastikan Maven tercantum di PATH.

## Periksa pemahaman Anda

Kapan klien menerima notifikasi progres? Selama permintaan berlangsung,
sebelum hasil alat akhir.

## Ringkasan

Server mengalirkan notifikasi progres sebelum mengembalikan hasil alat.

## Selanjutnya

Lanjutkan dengan [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->