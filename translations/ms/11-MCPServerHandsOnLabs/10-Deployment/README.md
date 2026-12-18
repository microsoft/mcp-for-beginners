# Strategi penggunaan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gunakan CPython **3.13.17**, **mcp 2.3.0**, dan Inspector pilihan **2.18.0**.
Peringkat ini memaketkan [aplikasi setempat yang dikongsi](../solution/README.md), kemudian
mentakrifkan latihan penerimaan penggunaan jauh yang berasingan.
Peruntukkan 45–90 minit, tidak termasuk persediaan dan penyediaan sumber. Baca
[pengujian](../08-Testing/README.md) dahulu. Membina imej pilihan memerlukan
Docker; akses pangkalan data sebenar memerlukan lab 04. Penggunaan jauh ialah latihan reka bentuk
yang memerlukan pelaksanaan tambahan dan sumber Azure yang diluluskan.

## Objektif pembelajaran

- Paketkan pelayan dengan binaan bekas berperingkat.
- Rancang penggunaan Azure Container Apps dengan rangkaian selamat.
- Konfigurasikan ketersediaan dan pemulihan PostgreSQL.
- Reka bentuk saluran paip penggunaan dan gerbang promosi.
- Skala berdasarkan had sumber yang diukur.
- Pantau penggunaan dan amalkan pemulangan semula.

## Paketkan aplikasi stdio

Baca [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) dan
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Binaan ini menggunakan CPython 3.13.17,
memasang kebergantungan langsung yang dipinkan dalam persekitaran maya peringkat binaan,
dan hanya menyalin sumber masa jalan ke imej akhir bukan root. Ia mengecualikan `.env`,
fail ujian, cache dan persekitaran maya setempat.

Daripada `solution`, pada mesin tempat anda memilih untuk memasang Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Arahan kedua ialah proses stdio yang menunggu klien MCP. Ia tidak
menerbitkan port atau mencipta perkhidmatan HTTP. Minta hos yang serasi melancarkannya
`docker run --rm --interactive` dengan pemajuan persekitaran, atau hantarkan permintaan kepadanya
melalui klien ujian. Jangan gunakan pseudo-TTY kerana ia boleh merosakkan pembingkaian stdio.

Laluan pangkalan data mesti boleh dicapai **dari dalam bekas**; bekas
`localhost` bukan pendengar PostgreSQL hos. Gunakan sambungan peribadi yang diluluskan
dan konfigurasi TLS yang betul. Jangan dedahkan pangkalan data kongsi pada
semua antara muka hanya supaya contoh ini dapat disambungkan.

jualan/skema/alat kesihatan tidak memerlukan kelayakan penyedia. Carian bekas
juga memerlukan kelayakan Entra bukan interaktif yang diluluskan atau
identiti terurus pada hos yang sesuai. Log masuk Azure CLI pada hos pembangun
tidak wujud secara automatik dalam imej. Jangan sekali-kali benamkan kelayakan dalam lapisan.

Bina, jalankan dan imbas bekas dalam persekitaran anda. Dockerfile yang sah dari segi sintaks
bukan bukti bahawa imej asas, roda binari atau rangkaian bekas
berfungsi pada setiap platform.

## Reka bentuk penggunaan Container Apps jauh

Azure Container Apps menjangkakan beban kerja pendengar ingress;/proses stdio
bukan pelayan rangkaian. Jangan gunakan imej ini di sebalik ingress awam dan
mendakwa ia sebagai titik akhir MCP yang berfungsi. **Ingress** ialah laluan yang digunakan oleh permintaan rangkaian untuk
memasuki perkhidmatan; suatu **pendengar** menerima permintaan tersebut pada port.

Untuk latihan sambungan jauh, mula-mula laksanakan dan uji
[sempadan keizinan HTTP](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Gunakan aplikasi Streamable HTTP tanpa keadaan terkini daripada SDK rasmi dengan identiti berskop permintaan.
Pastikan metadata keizinan boleh diakses umum seperti yang diperlukan, lindungi laluan alat,
dan sahkan Host/Origin pada lapisan yang sesuai. Jangan gunakan
kelekatan sambungan, kuki sesi atau penyewa global kejadian untuk membawa kuasa.

Dengan menggunakan alat Azure yang diluluskan dan templat infrastruktur yang telah disemak:

1. Pilih langganan/kumpulan sumber, rantau, rangkaian peribadi,
   pendaftaran dan belanjawan yang dimaksudkan. Semak perubahan yang dicadangkan sebelum mencipta sumber.
1. Bina/imbas imej untuk sambungan HTTP yang disahkan; rekodkan
   digest tidak berubahnya, penyelesaian kebergantungan, semakan sumber dan bukti protokol.
1. Sediakan PostgreSQL Flexible Server menggunakan sambungan peribadi dan TLS,
   dayakan versi sambungan pgvector yang diluluskan, dan asingkan identiti
   penyediaan, penyerapan dan masa jalan baca sahaja.
1. Konfigurasikan identiti terurus untuk akses Azure OpenAI dan rujukan rahsia bagi
   sebarang kelayakan yang masih tinggal. Jangan simpan rentetan sambungan dalam kawalan sumber.
1. Konfigurasikan pendengar Container Apps/port sasaran, dasar ingress yang jelas,
   tamat masa permintaan, had sumber dan metadata pelayan keizinan.
1. Gunakan ke persekitaran pementasan terhad dan jalankan ujian protokol, token,
   Origin/Host, pengasingan penyewa, pembatalan dan kegagalan kebergantungan.
1. Promosikan hanya selepas semakan tersebut lulus; kekalkan imej terdahulu/konfigurasi
   untuk pemulangan semula. Alih keluar sumber latihan yang tidak digunakan menggunakan proses yang diluluskan.

Ini ialah tugasan berpandukan operator, bukannya arahan penyediaan yang telah dilaksanakan atau
templat infrastruktur sedia produksi. Tiada sumber Azure atau penggunaan
yang dikenakan bayaran diwujudkan oleh ujian lab lalai.

## Hadkan penskalaan dan ketersediaan

Anggarkan jumlah keseluruhan sambungan berpotensi sebagai **bilangan replika didarab dengan maksimum pool**,
dengan menyediakan ruang lebihan untuk pentadbiran, migrasi dan penyerapan. Skala berdasarkan
kerja serentak, penantian pool, kependaman dan kuota penyedia yang diukur, bukan
bilangan CPU sahaja. Elakkan ribut percubaan semula selepas pendikitan penyedia atau failover pangkalan data.

Dayakan ketersediaan tinggi PostgreSQL yang diwajibkan oleh organisasi (HA),
pemulihan titik dalam masa,
tetingkap penyelenggaraan dan pengekalan sandaran. Uji pemulihan dan failover pada
peringkat perkhidmatan sebenar; ketersediaan HA bukan jaminan ketepatan aplikasi.
Transaksi aplikasi baca sahaja masih memerlukan percubaan semula yang selamat dan
dasar pembatalan.

## Takrifkan saluran paip penggunaan

Gunakan CI untuk memasang/menguji aplikasi, menghuraikan konfigurasi SQL/, membina dan mengimbas
imej, serta menerbitkan artifak tidak berubah. Kekalkan penggunaan dalam peringkat terlindung
dengan kelulusan persekitaran yang jelas, identiti berskop dan kriteria pemulangan semula.
Jangan serahkan rahsia terlindung kepada tugas yang menjalankan kod tidak dipercayai.

Selepas penggunaan, pantau kadar ralat alat, kependaman p95, penantian pool pangkalan data,
pendikitan penyedia dan penolakan pengasingan stor. Sahkan semula semakan protokol
pada ingress sebenar; ujian SDK setempat tidak membuktikan tingkah laku get laluan.

## Latihan

Tulis rekod penerimaan bagi penggunaan pementasan: semakan sumber, digest imej,
penerbit pengesahan/audien/skop, peranan pangkalan data, replika
dan had sambungan, ujian negatif yang dijalankan, bukti pemulihan dan pemilik
pemulangan semula. Jangan gambarkan penggunaan itu sebagai sedia produksi sehingga semakan yang diperlukan
selesai.

Semak pemahaman anda: imej yang dibekalkan menggunakan stdio dan tiada pendengar HTTP.
Ingress awam sahaja tidak boleh menjadikannya pelayan MCP yang disahkan.

## Elektif: jalankan panggilan yang sama pada dua replika sebenar

[Jalankan panggilan yang sama pada dua replika sebenar](two-replicas/README.md) (45-60 minit)
memulakan dua proses pelayan berasingan di belakang proksi round-robin dengan satu
stor kongsi. Anda mengitar semula replika di tengah-tengah urutan, mencuba semula dengan selamat menggunakan
kunci operasi, menjejaki satu jejak W3C merentasi kedua-dua replika dan menukar kiraan yang diukur
menjadi input kos. Templat Azure Container Apps adalah pilihan dan
dihadkan oleh belanjawan; semakan penilaian dijalankan secara setempat.

## Perkara yang anda pelajari

Pemaketan, penyediaan perkhidmatan rangkaian, pengesahan dan operasi awan merupakan
tugas yang berbeza. [Sebelumnya: integrasi VS Code](../09-VS-Code/README.md) |
[Seterusnya: pemantauan](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->