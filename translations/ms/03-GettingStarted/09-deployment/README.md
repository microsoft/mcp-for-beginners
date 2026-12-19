# Menggunakan pelayan MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Tahap:** Pertengahan. **Anggaran masa:** 60–120 minit, tidak termasuk persediaan
dan penyediaan. **Prasyarat:** [Pengujian](../08-testing/README.md) dan peringkat
keselamatan yang diterangkan dalam [laluan pembelajaran](../README.md#your-learning-path).

**Perjalanan:** [Sebelumnya: Pengujian](../08-testing/README.md) |
[Seterusnya: Pelaksanaan praktikal](../../04-PracticalImplementation/README.md).

Sediakan pakej untuk pelayan MCP semasa sebelum memilih platform pengehosan. Peningkatan pakej
sahaja tidak mencukupi: klien yang digunakan mesti menggunakan penemuan moden dan
menghantar metadata permintaan serta pengepala penghalaan HTTP pada setiap panggilan.

## Objektif pembelajaran

- Pilih antara subproses setempat dengan perkhidmatan rangkaian.
- Sediakan pakej untuk pelayan semasa yang disertakan dalam repositori menggunakan kontena.
- Kenal pasti kawalan kebenaran dan rangkaian yang diperlukan sebelum penggunaan awan.

## Subproses setempat

Hos stdio memulakan pelayan itu sendiri. Bina
[pelayan pertama TypeScript](../01-first-server/solution/typescript/README.md)
dengan Node.js 26.14.0 LTS:
Jalankan arahan ini dari `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Konfigurasikan hos untuk melancarkan `node` menggunakan laluan mutlak ke `build/index.js`.
Gunakan hos yang menyokong `2026-07-28`; klien tersuai mesti menetapkan revisi itu secara tetap.
Jangan letakkan diagnostik permulaan pada stdout.

## Kontena HTTP setempat

Gunakan [kalkulator Java](../samples/java/calculator/README.md),
yang disertakan dalam repositori, yang melaksanakan MCP moden dan bukannya pelayan cuaca lama yang tidak berkaitan.
Dockerfile-nya dibina menggunakan Java 25 dengan Maven 3.9.16.

Dari `03-GettingStarted/samples/java/calculator`, jalankan:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Penggantian alamat membolehkan perkhidmatan menerima trafik **di dalam kontena**.
Port hos kekal terhad kepada gelung balik sahaja. Jangan ubah pengikatan port hos kepada
`0.0.0.0` atau terbitkannya ke internet: kalkulator setempat ini bukan perkhidmatan jauh yang
mempunyai pengesahan.

Sambungkan Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

HTTP Streamable moden menggunakan permintaan POST kendiri, bukannya `/sse`,
`initialize`, ID sesi atau strim pemberitahuan GET kendiri. SDK
menetapkan `MCP-Protocol-Version`, `Mcp-Method`, dan bagi operasi bernama,
`Mcp-Name`, secara konsisten dengan isi JSON-RPC.

## Penggunaan awan

Perkhidmatan kontena, Kubernetes dan platform tanpa pelayan yang sesuai boleh mengehoskan
protokol yang sama. Sebelum mendedahkan contoh setempat ini, laksanakan dan sahkan:

1. HTTPS dan kebenaran mengikut
   [keperluan kebenaran semasa](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Dasar Host dan Origin dipercayai yang tepat untuk titik akhir yang digunakan.
1. Penyimpanan rahsia, pengesahan khalayak token dan kebenaran pada setiap operasi.
1. Had permintaan, pembatalan, tamat masa, prob kesihatan serta pengelogan stderr atau telemetri.
1. Storan tahan lama yang dikongsi untuk pemegang aplikasi yang dinyatakan secara jelas apabila diperlukan, dengan
   pengikatan kepada pemanggil, tempoh luput dan kebenaran bagi setiap operasi.

Jangan gunakan sesi protokol sebagai identiti atau kebenaran. Konfigurasikan
klien untuk `/mcp` titik akhir yang digunakan dan sahkan penemuan, setiap
alat yang didedahkan, penolakan pengepala penghalaan dan ralat versi yang tidak disokong `-32022`.

**Had pengesahan:** ujian protokol Java setempat boleh dijalankan tanpa sumber awan.
Pembinaan imej Docker, penyediaan platform, kemasukan awam dan kebenaran awan langsung
masih perlu diperiksa dalam persekitaran anda.
Latihan ini tidak merangkumi penggunaan awan atau penciptaan sumber yang dikenakan bayaran.

## Penyelesaian masalah

Jika kontena setempat tidak dapat dimulakan, periksa output Docker dan sama ada port
8080 sedang digunakan. Jika Inspector tidak dapat menyambung, periksa sama ada kontena
sedang berjalan dan port hos diikat kepada gelung balik.

## Uji pemahaman anda

1. Mengapakah contoh kontena mengikat port hos kepada `127.0.0.1`?
2. Adakah sesi protokol MCP mekanisme pengesahan?

Pengikatan gelung balik mengehadkan akses daripada hos lain. Sesi protokol bukan
mekanisme pengesahan; sebaliknya, gunakan kebenaran pada setiap operasi.

## Ringkasan

Jalankan pelayan setempat dengan pendedahan terhad, dan sahkan kawalan pengangkutan serta kebenaran
sebelum menggunakan pelayan untuk akses jauh.

## Sumber tambahan

- [Gambaran keseluruhan Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Keperluan pengangkutan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Amalan terbaik keselamatan MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Apa seterusnya

Teruskan ke [pelaksanaan praktikal](../../04-PracticalImplementation/README.md).
Untuk penerokaan lebih mendalam secara pilihan, terokai [topik pelayan lanjutan](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->