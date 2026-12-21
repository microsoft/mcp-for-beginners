# Strim kemajuan pengiraan MCP melalui HTTP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan dan klien Java yang menstrim kemajuan pengiraan melalui HTTP.

## Prasyarat

Gunakan Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 dan MCP Java SDK 2.2.0.
Semak [pelajaran HTTP Boleh Distrim](../../README.md) terlebih dahulu.

## Apa yang akan anda pelajari

- Dedahkan aritmetik sebagai alat MCP sebenar melalui Streamable HTTP.
- Hantar pemberitahuan kemajuan sebelum pengiraan selesai.
- Gunakan SDK rasmi untuk menggunakan kemajuan yang distrim dan hasil akhir.
- Pulangkan ralat alat yang jelas untuk operasi tidak sah.

**Nota legasi:** Demonstrasi ad hoc terdahulu `GET /calculate` telah
digantikan dengan `POST /mcp`. SSE masih membingkaikan respons POST penstriman; ia
bukan pengangkutan legasi yang berasingan atau sambungan GET yang boleh disambung semula.

## Persediaan

Dalam direktori `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Pelayan diikat pada `127.0.0.1:8080` dan hanya membenarkan pengepala Host dan Origin daripada loopback
. Ia tidak memerlukan sesi atau jabat tangan pemulaan.
Contoh setempat ini tidak mempunyai pengesahan; jangan dedahkannya kepada umum.

Dalam terminal lain, dari `calculator-client`:

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Pada macOS dan Linux, gunakan `/` dalam laluan JAR.

## Cara penstriman berfungsi

`CalculatorController.calculate` ialah `@McpTool` kaedah
`McpSyncNotifier` parameternya memberitahu Spring AI supaya menstrim respons.
`notifier.progress` mengeluarkan pemberitahuan kemajuan sebelum alat memulangkan
hasil MCP akhir. SDK mengendalikan pembingkaian HTTP dan metadata permintaan.

Klien menemui pelayan dan memanggil:

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Anda akan melihat `Calculating: 7.0 mul 5.0`, `Calculation complete`, dan hasil akhir
alat yang mengandungi `35.0`. Setiap hasil membawa `resultType`.

## Operasi dan ralat

Alat `calculate` memerlukan `a`berangka, `b`serta `op` rentetan:
`add`, `sub`, `mul`, atau `div`. Pembahagian dengan sifar dan operasi yang tidak diketahui menghasilkan
ralat alat dan bukannya `NaN`.

## Ujian

`mvn clean verify` dalam pelayan memulakan port setempat rawak dan menjalankan klien SDK rasmi. Ia menyemak penemuan, senarai alat, keempat-empat operasi,
peristiwa kemajuan mengikut turutan, kes ralat dan senarai sumber kosong
serta senarai prompt kosong./Tiada kelayakan atau perkhidmatan luaran diperlukan.
Dengan pelayan berjalan, periksa alat daripada baris perintah:

Era protokol yang dinyatakan secara jelas mengelakkan lalai Inspector yang lebih lama untuk sasaran ad hoc

```powershell
npx @modelcontextprotocol/inspector@2.18.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

. Kandungan alat akhir ialah
Klien menggunakan `35.0`.

sebagai titik akhir tetapnya. Jika port 8080 `127.0.0.1:8080` sedang digunakan, hentikan perkhidmatan lain jika anda pemiliknya, kemudian mulakan pelayan. Hentikan
aplikasi dengan Ctrl+C dalam terminal masing-masing.
Penyelesaian masalah

## Jika klien tidak dapat menyambung, pastikan pelayan berjalan pada

. Jika arahan Maven tidak ditemui, pasang Maven 3.9.16 dan
`127.0.0.1:8080`pastikan ia berada dalam laluan anda.
Uji kefahaman anda

## Bilakah klien menerima pemberitahuan kemajuan? Semasa permintaan,

sebelum hasil alat akhir.
Ringkasan

## Pelayan menstrim pemberitahuan kemajuan sebelum memulangkan hasil alat.

Seterusnya

## Teruskan dengan

MCP Inspector [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->