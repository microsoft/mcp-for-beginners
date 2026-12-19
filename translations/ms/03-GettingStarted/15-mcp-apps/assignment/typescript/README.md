# Tugasan Aplikasi Batu-gunting-kertas

Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini ialah pemula stdio, bukannya sekumpulan fail untuk disalin ke projek lain.

## Perkara yang akan anda pelajari

Panjangkan paparan hasil alat dalam Apl MCP.

## Prasyarat

Semak [pelajaran MCP Apps](../../README.md) dan gunakan Node.js 26.14.0 LTS
dengan klon repositori penuh.

## Bina dan jalankan

Daripada direktori ini:

```sh
cd my-app
npm ci
npm run build
```

Daripada `my-app`, konfigurasikan hos moden yang menyokong MCP Apps untuk memulakan pelayan
dengan `node --import tsx main.ts`, atau gunakan Inspector untuk memulakannya dan memanggilnya:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Keputusan menunjukkan kemenangan, kekalahan atau seri; pilihan pelayan adalah rawak.
Hos atau Inspector memulakan pelayan menggunakan input dan output standard
(stdio), jadi jangan jalankan satu `npm start` berasingan untuk sambungan itu.

## Panjangkan aplikasi

Alat `play-rps` alat memaut ke sumber terbina dalam bernama `ui://get-time/mcp-app.html` itu.
Perluaskan paparan hasil dalam `src/mcp-app.ts`, kemudian bina semula. Gunakan
[contoh HTTP yang lengkap](../../code/typescript/README.md) untuk menyambungkan
hos pelayar yang disertakan dan bukannya mengkonfigurasikan hos stdio desktop.

## Penyelesaian masalah

Jika sumber UI tidak dapat dimuatkan, bina semula daripada `my-app` untuk menjana HTML-nya.
Jika Inspector tidak dapat dipasang daripada registry anda, lihat
[alternatif binaan daripada kod sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Semak pemahaman anda

Adakah projek permulaan stdio ini menyertakan hos pelayar? Tidak. Gunakan HTTP yang dipautkan sebagai
contoh dan hosnya untuk ujian pelayar.

## Ringkasan

Hos memaparkan sumber apl yang dipautkan kepada `play-rps` alat.

## Apa seterusnya

Bandingkan perubahan anda dengan [contoh HTTP yang lengkap](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->