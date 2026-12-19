# Layanan MCP Kalkulator Dasar

Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) dengan C resmi# SDK 2.4.1.

Layanan ini menyediakan operasi kalkulator dasar melalui Model Context Protocol (MCP). Layanan ini dirancang sebagai contoh sederhana bagi pemula yang mempelajari implementasi MCP.

Untuk informasi selengkapnya, lihat [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)

## Yang akan Anda pelajari

Menghubungkan host ke kalkulator lokal dan memeriksa hasil alat.

## Prasyarat dan pengujian otomatis

Gunakan [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Dari klon repositori lengkap, ikuti [petunjuk pengujian .NET](../../tests/dotnet/README.md) untuk membangun sampel dan menjalankan pengujian unit aritmetika serta pengujian `2026-07-28` stdio
Tinjau [pelajaran server pertama](../../01-first-server/README.md).

SDK menangani penemuan, metadata per permintaan, dan amplop hasil. Pengujian smoke memanggil setiap alat dan memverifikasi bahwa pembagian dengan nol menghasilkan kesalahan alat.

## Fitur

Layanan kalkulator ini menawarkan kemampuan berikut:

1. **Operasi Aritmetika Dasar**:
   - Penjumlahan dua angka
   - Pengurangan satu angka dari angka lainnya
   - Perkalian dua angka
   - Pembagian satu angka dengan angka lainnya (dengan pemeriksaan pembagian dengan nol)

## Konfigurasi

Untuk sesi Copilot baru, ikuti [pelajaran VS Code](../../04-vscode/README.md)
untuk menambahkan **Command (stdio)** server. Gunakan `dotnet run --project` diikuti oleh
jalur absolut ke `03-GettingStarted/samples/csharp/src/calculator.csproj`
di checkout Anda. Apit jalur dengan tanda kutip jika mengandung spasi.

Konfigurasi berikut yang dikelola editor ditujukan untuk
harness Local yang sudah usang. Prompt masukannya tidak dapat diteruskan ke Copilot. Lihat
[referensi konfigurasi](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
sebelum menggunakannya kembali.

1. **Konfigurasikan server MCP lama**:
   - Buka ruang kerja Anda di VS Code.
   - Buat `.vscode/mcp.json` file di folder ruang kerja Anda untuk mengonfigurasi server MCP. Contoh konfigurasi:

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

   - Anda akan diminta memasukkan root repositori GitHub, yang dapat diperoleh dari perintah `git rev-parse --show-toplevel`.

## Menggunakan Layanan

Layanan ini menyediakan endpoint API berikut melalui protokol MCP:

- `add(numberA, numberB)`: Jumlahkan dua angka
- `subtract(numberA, numberB)`: Kurangi angka kedua dari angka pertama
- `multiply(numberA, numberB)`: Kalikan dua angka
- `divide(numberA, numberB)`: Bagi angka pertama dengan angka kedua (dengan pemeriksaan pembagian dengan nol)
- `is_prime(number)`: Periksa apakah suatu angka adalah bilangan prima

## Menguji dengan Github Copilot Chat di VS Code

1. Coba kirim permintaan ke layanan menggunakan protokol MCP. Misalnya, Anda dapat bertanya:
   - "Jumlahkan 5 dan 3"
   - "Kurangi 10 dari 4"
   - "Kalikan 6 dan 7"
   - "Bagi 8 dengan 2"
   - "Apakah 37854 bilangan prima?"
2. Pilih alat server kalkulator yang dikonfigurasi di Copilot. Tinjau
   detail pemanggilan alat dan hasilnya untuk memastikan alat tersebut dijalankan.


## Versi dalam Kontainer

Solusi sebelumnya sangat cocok jika Anda telah memasang .NET SDK dan semua dependensi tersedia. Namun, jika Anda ingin membagikan solusi atau menjalankannya di lingkungan yang berbeda, Anda dapat menggunakan versi dalam kontainer.

1. Jalankan Docker dan pastikan Docker aktif.
1. Dari terminal, pindah ke folder `03-GettingStarted\samples\csharp\src` 
1. Untuk membangun image Docker lokal bagi layanan kalkulator, jalankan:
   ```bash
   docker build -t mcp-calculator .
   ``` 

Menerbitkan image bersifat opsional dan memerlukan registry serta akses yang sesuai.
Contoh lokal ini tidak memerlukan pengunggahan.

## Menggunakan Versi Docker dengan konfigurasi lama

Contoh berikut `servers` dan `envFile` dikelola editor dan bukan konfigurasi Copilot
native. Untuk sesi Copilot baru, tambahkan perintah
`docker run --rm -i mcp-calculator` menggunakan **MCP: Add Server** sebagai gantinya.

1. Di dalam `.vscode/mcp.json` file, ganti konfigurasi server dengan yang berikut:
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
   Flag `--rm` menghapus kontainer setelah kontainer berhenti, sedangkan flag `-i` menjaga
   input standar tetap terbuka untuk pesan MCP. Argumen terakhir adalah image lokal.

## Menguji Versi dalam Kontainer

Dalam konfigurasi lama yang dikelola editor, mulai server menggunakan tindakan
**Start** . Dalam sesi Copilot, gunakan perintah yang dikonfigurasi sebagai gantinya.
Lalu minta kalkulator melakukan operasi dan periksa hasil alat.

## Pemecahan Masalah

Jika server tidak dapat dimulai, periksa jalur proyek dan .NET SDK yang dipilih.
Untuk opsi kontainer, pastikan Docker aktif dan image lokal
berhasil dibuat.

## Uji pemahaman Anda

Mengapa perintah Docker menggunakan `-i`? Flag ini menjaga input standar tetap terbuka untuk
pesan MCP.

## Ringkasan

Kalkulator lokal menyediakan alat aritmetika dan pemeriksaan bilangan prima melalui stdio.

## Selanjutnya

Lanjutkan dengan [klien pertama Anda](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->