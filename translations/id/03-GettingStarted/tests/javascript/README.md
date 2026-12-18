# Pemeriksaan protokol JavaScript dan TypeScript

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Yang akan Anda pelajari

Gunakan referensi opsional tingkat menengah ini bersama
[Pengujian dan debugging](../../08-testing/README.md).
Ini termasuk dalam estimasi 45–90 menit pelajaran tersebut, tidak termasuk penyiapan.
Anda akan menjalankan pengujian sampel, lalu memeriksa apakah server merespons dengan benar
ke klien MCP sungguhan.

## Prasyarat

Selesaikan [Server pertama TypeScript](../../01-first-server/solution/typescript/README.md).
Untuk mengulas tools, resources, dan prompts, lihat
[Konsep inti](../../../01-CoreConcepts/README.md).
Gunakan Node.js 26.14.0 LTS dan npm. Perintah di bawah menggunakan Bash (Git Bash di
Windows) dari root repositori. Baca [Modul 02](../../../02-Security/README.md)
sebelum mengerjakan sampel autentikasi. Pengujian tidak memerlukan kredensial sungguhan.

## Cara kerja pemeriksaan

Setiap sampel memiliki dependensinya sendiri. Runner bersama mengimpor SDK 2.4.0
dari sampel first-server, alih-alih menginstal salinan lain. Adapter Node
adalah 2.1.2; sampel yang menggunakan ekstensi MCP Apps menetapkan versi 2.0.4.

## Langkah 1: Instal dan build

Instal paket yang persis tercantum di setiap lockfile sebelum Anda melakukan build. Parent
[MCP Apps](../../15-mcp-apps/README.md) launcher melakukan build `my-app` juga, jadi keduanya
perlu paketnya terlebih dahulu. Jalankan blok ini di Bash:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## Langkah 2: Uji sampel satu per satu

Jalankan pengujian milik sampel dari root repositori:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## Langkah 3: Uji server secara bersamaan

Jalankan rangkaian protokol bersama sekali, dari root repositori:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Cari nol kegagalan dalam ringkasan pengujian akhir Node. Jika runner melaporkan
paket SDK yang hilang atau `build/index.js`, periksa sampel mana yang disebutkan oleh pesan kesalahan
tersebut. Selesaikan kedua loop di langkah 1 sebelum menjalankan ulang langkah 3.

Runner meluncurkan sembilan server yang menggunakan input dan output standar (stdio),
tiga target HTTP, dan host pengujian untuk MCP Apps. Kliennya menggunakan
`2026-07-28` revisi tersebut tanpa beralih ke versi yang lebih lama. Mereka menemukan
fitur, mencantumkan dan memanggil tools, serta membaca resources, templates, dan prompts
jika tersedia. Pemeriksaan lain memeriksa pesan secara langsung: misalnya,
versi yang tidak didukung menghasilkan `-32022` dan resource yang tidak ada menghasilkan `-32602`.

Rangkaian yang sama mentranspilasi dan menjalankan
`02-client/client_example_typescript.ts`yang sebenarnya, serta menjalankan basic
client yang sudah di-build.

Pemeriksaan HTTP mencakup header perutean, pemeriksaan Host dan Origin lokal,
kegagalan autentikasi, dan pemeriksaan token dari
[Autentikasi sederhana](../../11-simple-auth/README.md):
cakupan, pengguna, penerbit, audiens, dan kedaluwarsa. Pengujian juga memeriksa
ketiadaan header sesi protokol dan memastikan tidak ada
stream GET.
Latihan JWT menggunakan nama file yang diberikan secara eksplisit, bukan status koneksi.
Lab JWT mandiri adalah latihan penandatanganan token, bukan server MCP.

Pengujian klien model menyimulasikan penyedia sambil menjalankan server MCP
sungguhan. Kredensial cloud, deployment, atau layanan berbayar tidak diperlukan.
Perenderan browser, panggilan penyedia langsung, integrasi editor eksternal, dan
kontainer/deployment cloud memerlukan verifikasi terpisah.

## Inspector

Gunakan Inspector 2.18.0 dengan `--protocol-era modern`. Jika registry menghasilkan 404
untuk versi ini, build
[rilis resmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
alih-alih menggantinya dengan paket yang lebih lama. Pengujian SDK bukanlah proses Inspector.

Inspector menyederhanakan output yang ditampilkannya. Pengujian bersama juga memeriksa
field dalam pesan protokol asli.

## Periksa pemahaman Anda

Apakah pengujian klien model yang lulus berarti penyedia langsung Anda sudah dikonfigurasi?
Tidak. Respons model disimulasikan; klien tetap memanggil server MCP lokal
yang sungguhan.

## Ringkasan dan langkah berikutnya

Pengujian terfokus memeriksa sampel satu per satu. Rangkaian bersama memeriksa
pesan yang dipertukarkan klien dan server. Kembali ke
[Pengujian dan debugging](../../08-testing/README.md) untuk merencanakan pengujian Anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->