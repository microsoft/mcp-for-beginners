# Pelayan stdio TypeScript

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan pelayan MCP setempat yang berkomunikasi melalui input dan output standard.
Hos memulakan pelayan sebagai subproses dan menukar permintaan JSON-RPC berstruktur
dan respons melalui strim tersebut.

## Perkara yang akan dipelajari

Temui dan panggil alat menggunakan pengangkutan stdio.

## Prasyarat

Gunakan Node.js 26.14.0 LTS dan SDK modular 2.4.0.
Sampel ini mengiringi [pelajaran stdio](../../README.md).

## Sediakan dan jalankan

Daripada direktori ini:

```sh
npm ci
npm run build
npm run inspector
```

Pilih era protokol moden dalam Inspector. Untuk semakan CLI sahaja:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Senarai alat termasuk `add`, `multiply`, `get_greeting`, dan `get_server_info`.
Contohnya, `add` dengan `a` ditetapkan kepada `2` dan `b` ditetapkan kepada `3` mengembalikan
`2 + 3 = 5`.

Jika pendaftaran pakej anda tidak dapat menemukan Inspector 2.18.0, gunakan
[arahan binaan sumber](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
untuk alternatif CLI sahaja.

Panggil `add(a,b)`, `multiply(a,b)`, `get_greeting(name)`, dan `get_server_info()`.
`serveStdio(createServer)` mengendalikan penemuan dan sampul permintaan moden
(maklumat yang mengiringi setiap permintaan). SDK menambah medan wayar `resultType`
dan cache untuk menerangkan kelengkapan dan penggunaan semula respons; pemanggil tidak
memulakan sesi MCP. Diagnostik permulaan dihantar ke stderr, bukan stdout.

`npm start` menunggu input JSON-RPC dan tidak membuka port HTTP. Hos
biasanya memulakan proses ini sendiri. Gunakan hos yang menyokong `2026-07-28`
penemuan dan tetapkan versi itu, bukannya mengandaikan tetapan lalai SDK.

## Penyelesaian masalah

Jika Inspector tidak dapat memulakan pelayan, pastikan bahawa `npm ci` dan `npm run build`
telah selesai dalam direktori ini sebelum mencuba semula.

## Uji pemahaman anda

Adakah `npm start` membuka port HTTP? Tidak. Pelayan menunggu mesej stdio.

## Ringkasan

Hos MCP memulakan pelayan sebagai subproses dan menukar mesej melalui stdio.

## Seterusnya

Teruskan dengan [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->