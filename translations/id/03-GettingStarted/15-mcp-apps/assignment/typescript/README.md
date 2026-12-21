# Tugas Aplikasi Batu-Gunting-Kertas

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini adalah proyek awal stdio, bukan kumpulan berkas untuk disalin ke proyek lain.

## Yang akan Anda pelajari

Perluas penyajian hasil alat dalam Aplikasi MCP.

## Prasyarat

Tinjau [pelajaran MCP Apps](../../README.md) dan gunakan Node.js 26.14.0 LTS
dengan klon repositori lengkap.

## Build dan jalankan

Dari direktori ini:

```sh
cd my-app
npm ci
npm run build
```

Dari `my-app`, konfigurasikan host modern yang mendukung MCP Apps untuk menjalankan server
dengan `node --import tsx main.ts`, atau gunakan Inspector untuk menjalankan dan memanggilnya:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Hasilnya menunjukkan kemenangan, kekalahan, atau seri; pilihan server bersifat acak.
Host atau Inspector memulai server melalui input dan output standar
(stdio), jadi jangan jalankan secara terpisah `npm start` untuk koneksi tersebut.

## Perluas aplikasi

Sang `play-rps` merupakan alat yang menautkan ke paket bawaan `ui://get-time/mcp-app.html` sumber daya.
Perluas penyajian hasil di `src/mcp-app.ts`, lalu bangun ulang. Gunakan
[contoh HTTP lengkap](../../code/typescript/README.md) untuk menghubungkan
host browser yang disertakan alih-alih mengonfigurasi host stdio desktop.

## Pemecahan Masalah

Jika resource UI tidak dapat dimuat, bangun ulang dari `my-app` untuk menghasilkan HTML-nya.
Jika Inspector tidak dapat diinstal dari registry Anda, lihat
[alternatif build dari sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Periksa pemahaman Anda

Apakah starter stdio ini menyertakan host browser? Tidak. Gunakan HTTP yang tertaut
contoh dan host-nya untuk pengujian browser.

## Ringkasan

Host merender sumber daya aplikasi yang ditautkan ke `play-rps` alat.

## Apa selanjutnya

Bandingkan perubahan Anda dengan [contoh HTTP lengkap](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->