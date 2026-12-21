# Jalankan sampel ini

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C rasmi# SDK 2.4.1.

Jalankan klien .NET yang menyambungkan model kepada pelayan kalkulator setempat.

## Perkara yang akan dipelajari

Tukarkan alat MCP kepada takrifan alat model dan laksanakan alat yang dipilih.

## Prasyarat

> [!NOTE]
> Sebarkan model aktif seperti `gpt-5.1` dalam Microsoft Foundry dan konfigurasikan
> titik akhir, kunci API dan nama penggunaannya.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Gunakan [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (masa jalan 10.0.15).
Gunakan klon repositori penuh dan jalankan perintah dari direktori ini. Permintaan penyedia
mungkin dikenakan bayaran. Gesaan aritmetik tetap dan takrifan alat
dihantar kepada penyedia model; gunakan contoh yang tidak sensitif jika anda mengubahnya.
Argumen panggilan alat akan dicetak, jadi semak output sebelum berkongsi.

Klien MCP menetapkan versi protokol `2026-07-28` supaya penemuan dan metadata bagi setiap permintaan tidak beralih secara senyap kepada jabat tangan legasi. Klien OpenAI memanggil model secara langsung; sampel ini tidak menggunakan pensampelan MCP yang dimulakan oleh pelayan.

## Bina pelayan

Klien memulakan pelayan .NET yang telah dikompil daripada `02-client/solution/server`jadi bina pelayan itu terlebih dahulu:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Pasang pustaka

```sh
dotnet restore
```

Ini memasang klien OpenAI .NET dan SDK Model Context Protocol.

## Jalankan

```sh
dotnet run
```

Dengan model yang memilih alat `add` semak nama dan argumennya, kemudian
masukkan `y` untuk meluluskan. Penolakan atau input bukan interaktif akan ditolak secara lalai. Output
mungkin kelihatan seperti berikut; pilihan dan respons model mungkin berbeza.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

Klien menyenaraikan alat pelayan, membekalkan takrifannya kepada model,
dan mencetak hasil apabila model memilih alat. Sampel ini tidak menghantar
hasil alat kembali kepada model untuk mendapatkan respons lain.

## Uji tanpa kelayakan awan

Daripada klon repositori penuh, ikuti [arahan ujian .NET](../../../tests/dotnet/README.md). Suit ini memulakan titik akhir model olok-olok setempat, menyemak takrifan alat yang dijana dan mengesahkan bahawa panggilan alat bukan interaktif ditolak. Suit ini tidak membuat panggilan awan dan tidak memerlukan kelayakan.

Pelaksanaan langsung Microsoft Foundry memerlukan kelayakan dan penggunaan aktif.
Olok-olok ini tidak mengesahkan kebenaran awan atau ketersediaan model.

## Penyelesaian masalah

Jika klien tidak dapat memulakan pelayannya, pastikan `dotnet build` telah selesai dalam
direktori pelayan. Untuk ralat penyedia, semak titik akhir, nama penggunaan
dan kunci API dalam terminal yang sama; jangan kongsi kunci itu.

## Semak pemahaman anda

Adakah olok-olok luar talian mengesahkan akses kepada penggunaan awan anda? Tidak. Ia menguji
klien dan pelayan MCP tanpa membuat permintaan awan.

## Ringkasan

Klien membekalkan takrifan alat MCP kepada model dan memanggil pelayan.

## Langkah seterusnya

Teruskan dengan [menggunakan pelayan dalam VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->