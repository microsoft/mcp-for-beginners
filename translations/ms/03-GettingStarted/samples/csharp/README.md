# Perkhidmatan MCP Kalkulator Asas

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C# SDK 2.4.1 rasmi.

Perkhidmatan ini menyediakan operasi kalkulator asas melalui Model Context Protocol (MCP). Perkhidmatan ini direka sebagai contoh ringkas untuk pemula yang mempelajari pelaksanaan MCP.

Untuk mendapatkan maklumat lanjut, lihat [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Perkara yang akan anda pelajari

Sambungkan hos kepada kalkulator setempat dan periksa hasil alat.

## Prasyarat dan ujian automatik

Gunakan [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Daripada klon repositori penuh, ikut [arahan ujian .NET](../../tests/dotnet/README.md) untuk membina sampel dan menjalankan ujian unit aritmetik serta ujian ketat `2026-07-28` stdio.
Semak [pelajaran pelayan pertama](../../01-first-server/README.md).

SDK mengendalikan penemuan, metadata bagi setiap permintaan dan sampul hasil. Ujian stdio memanggil setiap alat dan mengesahkan bahawa pembahagian dengan sifar mengembalikan ralat alat.

## Ciri-ciri

Perkhidmatan kalkulator ini menawarkan keupayaan berikut:

1. **Operasi Aritmetik Asas**:
   - Penambahan dua nombor
   - Penolakan satu nombor daripada nombor yang lain
   - Pendaraban dua nombor
   - Pembahagian satu nombor dengan nombor yang lain (dengan semakan pembahagian sifar)

## Konfigurasi

Untuk sesi Copilot baharu, ikut [pelajaran VS Code](../../04-vscode/README.md)
untuk menambah pelayan **Command (stdio)** . Gunakan `dotnet run --project` diikuti dengan
laluan mutlak ke `03-GettingStarted/samples/csharp/src/calculator.csproj`
dalam salinan kerja anda. Letakkan tanda petik pada laluan jika terdapat ruang.

Konfigurasi berikut yang diurus editor adalah untuk
harness Local yang telah ditamatkan. Gesaan inputnya tidak boleh dihantar kepada Copilot. Lihat
[rujukan konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
sebelum menggunakannya semula.

1. **Konfigurasikan pelayan MCP legasi**:
   - Buka ruang kerja anda dalam VS Code.
   - Cipta fail `.vscode/mcp.json` dalam folder ruang kerja anda untuk mengkonfigurasikan pelayan MCP. Contoh konfigurasi:

     ```jsonc
     {
       "inputs": [
         {
           "type": "promptString",
           "id": "repository-root",
           "description": "The absolute path to the repository root"
         }
       ],
       "servers": {
         "calculator-mcp-dotnet": {
           "type": "stdio",
           "command": "dotnet",
           "args": [
             "run",
             "--project",
             "${input:repository-root}/03-GettingStarted/samples/csharp/src/calculator.csproj"
           ]
         }
       }
     }
     ```

   - Anda akan diminta memasukkan akar repositori GitHub, yang boleh diperoleh daripada perintah `git rev-parse --show-toplevel`.

## Menggunakan Perkhidmatan

Perkhidmatan ini mendedahkan titik akhir API berikut melalui protokol MCP:

- `add(numberA, numberB)`: Tambahkan dua nombor
- `subtract(numberA, numberB)`: Tolak nombor kedua daripada nombor pertama
- `multiply(numberA, numberB)`: Darabkan dua nombor
- `divide(numberA, numberB)`: Bahagikan nombor pertama dengan nombor kedua (dengan semakan sifar)
- `is_prime(number)`: Semak sama ada nombor ialah nombor perdana

## Uji dengan Github Copilot Chat dalam VS Code

1. Cuba buat permintaan kepada perkhidmatan menggunakan protokol MCP. Contohnya, anda boleh bertanya:
   - "Tambahkan 5 dan 3"
   - "Tolak 10 daripada 4"
   - "Darabkan 6 dengan 7"
   - "Bahagikan 8 dengan 2"
   - "Adakah 37854 nombor perdana?"
2. Pilih alat pelayan kalkulator yang dikonfigurasikan dalam Copilot. Semak
   butiran panggilan alat dan hasilnya untuk mengesahkan bahawa alat itu telah dijalankan.


## Versi Berbekas

Penyelesaian sebelumnya sangat sesuai apabila anda memasang SDK .NET dan semua kebergantungan tersedia. Namun, jika anda ingin berkongsi penyelesaian atau menjalankannya dalam persekitaran lain, anda boleh menggunakan versi berbekas.

1. Mulakan Docker dan pastikan ia sedang berjalan.
1. Daripada terminal, pergi ke folder `03-GettingStarted\samples\csharp\src` 
1. Untuk membina imej Docker setempat bagi perkhidmatan kalkulator, jalankan:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Penerbitan imej adalah pilihan dan memerlukan registri serta akses yang sesuai.
Contoh setempat tidak memerlukan muat naik.

## Gunakan Versi Docker dengan konfigurasi legasi

Contoh berikut `servers` dan `envFile` diurus editor dan bukan konfigurasi Copilot
asli. Untuk sesi Copilot baharu, tambah perintah
`docker run --rm -i mcp-calculator` menggunakan **MCP: Add Server** sebaliknya.

1. Dalam fail `.vscode/mcp.json` , gantikan konfigurasi pelayan dengan yang berikut:
   ```json
    {
      "servers": {
        "mcp-calculator": {
          "command": "docker",
          "args": [
            "run",
            "--rm",
            "-i",
            "mcp-calculator"
          ],
          "envFile": "",
          "env": {}
        }
      }
    }
   ```
   Bendera `--rm` mengalih keluar bekas selepas ia berhenti, manakala bendera `-i` memastikan
   input standard kekal terbuka untuk mesej MCP. Argumen terakhir ialah imej setempat.

## Uji Versi Docker

Dalam konfigurasi legasi yang diurus editor, mulakan pelayan menggunakan tindakan
**Start** . Dalam sesi Copilot, gunakan perintah yang dikonfigurasikan sebagai ganti.
Kemudian minta kalkulator melakukan operasi dan periksa hasil alat.

## Penyelesaian masalah

Jika pelayan tidak bermula, semak laluan projek dan SDK .NET yang dipilih.
Bagi pilihan bekas, sahkan bahawa Docker sedang berjalan dan imej setempat
telah berjaya dibina.

## Uji pemahaman anda

Mengapakah perintah Docker menggunakan `-i`? Perintah itu memastikan input standard kekal terbuka untuk
mesej MCP.

## Ringkasan

Kalkulator setempat mendedahkan alat aritmetik dan semakan nombor perdana melalui stdio.

## Langkah seterusnya

Teruskan dengan [klien pertama anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->