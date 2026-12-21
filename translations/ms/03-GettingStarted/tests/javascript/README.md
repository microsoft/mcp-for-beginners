# Semakan protokol JavaScript dan TypeScript

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Perkara yang akan dipelajari

Gunakan rujukan pilihan peringkat pertengahan ini bersama
[Pengujian dan penyahpepijatan](../../08-testing/README.md).
Ini termasuk dalam anggaran 45–90 minit untuk pelajaran itu, tidak termasuk persediaan.
Anda akan menjalankan ujian sampel, kemudian menyemak sama ada pelayan memberikan respons dengan betul
kepada klien MCP sebenar.

## Prasyarat

Selesaikan [Pelayan pertama TypeScript](../../01-first-server/solution/typescript/README.md).
Untuk mengulang kaji alat, sumber dan prompt, lihat
[Konsep teras](../../../01-CoreConcepts/README.md).
Gunakan Node.js 26.14.0 LTS dan npm. Perintah di bawah menggunakan Bash (Git Bash pada
Windows) dari akar repositori. Baca [Modul 02](../../../02-Security/README.md)
sebelum menggunakan sampel pengesahan. Ujian ini tidak memerlukan bukti kelayakan sebenar.

## Cara semakan ini berfungsi

Setiap sampel mempunyai kebergantungannya sendiri. Pelancar kongsi mengimport SDK 2.4.0
daripada sampel first-server dan bukannya memasang salinan lain. Penyesuai Node
ialah 2.1.2; sampel yang menggunakan sambungan MCP Apps menetapkan versi 2.0.4.

## Langkah 1: Pasang dan bina

Pasang pakej yang ditetapkan dengan tepat dalam setiap fail lock sebelum membina. Induk
[MCP Apps](../../15-mcp-apps/README.md) pelancar juga membina `my-app` jadi kedua-duanya
memerlukan pakejnya terlebih dahulu. Jalankan blok ini dalam Bash:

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

## Langkah 2: Uji sampel secara berasingan

Jalankan ujian tersendiri bagi sampel dari akar repositori:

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

## Langkah 3: Uji pelayan bersama-sama

Jalankan suite protokol kongsi sekali, dari akar repositori:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

Pastikan tiada kegagalan dalam ringkasan ujian akhir Node. Jika pelancar melaporkan
pakej SDK yang tiada atau `build/index.js`, semak sampel yang dinamakan oleh ralat itu.
Selesaikan kedua-dua gelung dalam langkah 1 sebelum menjalankan semula langkah 3.

Pelancar memulakan sembilan pelayan yang menggunakan input dan output standard (stdio),
tiga sasaran HTTP dan hos ujian untuk MCP Apps. Kliennya menggunakan
`2026-07-28` revisi tersebut tanpa beralih kepada versi yang lebih lama. Klien menemui
ciri, menyenaraikan dan memanggil alat, serta membaca sumber, templat dan prompt
jika tersedia. Semakan lain memeriksa mesej secara langsung: contohnya,
versi yang tidak disokong memulangkan `-32022` dan sumber yang tiada memulangkan `-32602`.

Suite yang sama mentranspil dan melaksanakan
`02-client/client_example_typescript.ts`, serta menjalankan klien asas yang dibina
.

Semakan HTTP meliputi pengepala penghalaan, semakan Host dan Origin setempat,
kegagalan pengesahan dan semakan token daripada
[Pengesahan ringkas](../../11-simple-auth/README.md):
skop, pengguna, penerbit, khalayak dan tempoh luput. Semakan ini juga memastikan
tiada pengepala sesi protokol dan mengesahkan bahawa tiada strim GET
tersendiri.
Latihan JWT menggunakan nama fail yang dibekalkan secara jelas, bukannya keadaan sambungan.
Makmal JWT kendiri ialah latihan menandatangani token, bukannya pelayan MCP.

Ujian klien model mensimulasikan penyedia sambil menjalankan pelayan MCP sebenar.
Kelayakan awan, penggunaan ke persekitaran produksi atau perkhidmatan berbayar tidak diperlukan.
Paparan pelayar, panggilan penyedia secara langsung, integrasi editor luaran dan
kontena/penggunaan ke persekitaran awan memerlukan pengesahan berasingan.

## Inspector

Gunakan Inspector 2.18.0 dengan `--protocol-era modern`. Jika pendaftaran memulangkan 404
untuk versi ini, bina
[keluaran rasmi](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
dan bukannya menggantikannya dengan pakej yang lebih lama. Ujian SDK bukanlah penggunaan Inspector.

Inspector memudahkan output yang dipaparkannya. Ujian kongsi juga menyemak
medan dalam mesej protokol asal.

## Semak pemahaman anda

Adakah ujian klien model yang lulus bermakna penyedia langsung anda telah dikonfigurasi?
Tidak. Respons model disimulasikan; klien masih memanggil pelayan MCP
setempat yang sebenar.

## Ringkasan dan langkah seterusnya

Ujian tertumpu menyemak sampel secara berasingan. Suite kongsi menyemak
mesej yang ditukar antara klien dan pelayan. Kembali ke
[Pengujian dan penyahpepijatan](../../08-testing/README.md) untuk merancang ujian anda sendiri.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->