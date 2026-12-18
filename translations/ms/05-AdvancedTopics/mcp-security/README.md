# Amankan aplikasi MCP lanjutan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Contoh Python menggunakan **3.13.17** dan `mcp` **2.3.0**. Contoh Java yang dilindungi
menggunakan Java **25.0.5.1+2**, Spring AI **2.1.0**, dan MCP Java SDK **2.2.0**.
Lihat [tetapan versi Python](../../../../05-AdvancedTopics/requirements.txt) dan
[contoh OAuth](../mcp-oauth2-demo/README.md) untuk persediaan lengkap.

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Selesaikan dahulu [keselamatan Modul 02](../../02-Security/README.md),
[pengesahan asas](../../03-GettingStarted/11-simple-auth/README.md),
dan [pelajaran OAuth](../mcp-oauth2-demo/README.md) serta
[ID Entra](../mcp-security-entra/README.md) dalam Peringkat 3.

Keputusan kebenaran menentukan sama ada pemanggil yang disahkan boleh melakukan
sesuatu operasi. Persetujuan merekodkan kebenaran seseorang; ia tidak menggantikan
pemeriksaan kebenaran pada pelayan. Pemalsuan permintaan sisi pelayan (SSRF) berlaku
apabila penyerang menyebabkan pelayan mengambil data daripada destinasi rangkaian yang tidak dimaksudkan.
Pemalsuan permintaan silang tapak (CSRF) memperdaya pelayar supaya menghantar
permintaan yang tidak diingini menggunakan kelayakan sedia ada pengguna.
Permintaan berbilang pergi balik (MRTR) membolehkan pelayan meminta input sebelum klien
mengulangi operasi dengan respons.

## Objektif pembelajaran

- Bezakan pengesahan, kebenaran, persetujuan dan keselamatan model.
- Gunakan penemuan OAuth semasa dan keperluan token yang terikat kepada sumber.
- Cegah tingkah laku wakil yang keliru, penghantaran terus token, SSRF dan penyalahgunaan pemegang.
- Hadkan pelaksanaan alat dan anggap arahan yang diperoleh sebagai data tidak dipercayai.
- Rancang pemantauan operasi dan kawalan rantaian bekalan tanpa membuat dakwaan perlindungan yang berlebihan.

## Kenal pasti sempadan amanah

Hos MCP mengandungi komponen klien yang berkomunikasi dengan pelayan. Model mungkin
mencadangkan panggilan alat, tetapi hos dan pelayan tetap bertanggungjawab terhadap dasar.
Perihalan alat, gesaan dan anotasi output bukan kebenaran.
Sahkan pemanggil, semak kebenaran operasinya, sahkan
argumennya, dapatkan persetujuan yang diperlukan, kemudian barulah laksanakannya.

Untuk stdio, hos melancarkan proses setempat dan menyediakan kelayakan melalui
mekanisme persekitaran atau rahsianya. Aliran OAuth HTTP bukan mekanisme
pengesahan stdio. Proses setempat masih memerlukan pengasingan sistem fail,
keistimewaan minimum dan konfigurasi pelancaran yang telah disemak.

## Senarai semak kebenaran HTTP

Gunakan
[spesifikasi kebenaran](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
normatif bersama
[amalan terbaik keselamatan](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Sempadan | Tingkah laku pelaksanaan yang diperlukan |
| --- | --- |
| Penemuan sumber | Metadata RFC 9728 dan cabaran 401 awam |
| Penemuan penerbit | Sahkan RFC 8414/metadata penerbit OpenID Connect |
| Aliran pelayar | PKCE S256, state dan URI ubah hala berdaftar yang tepat |
| Penentuan sasaran token | RFC 8707 `resource` untuk sumber MCP kanonik |
| Respons kebenaran | Ikat penerbit yang dijangka; sahkan jika ada `iss` |
| Sokongan yang `iss` diiklankan | Tolak jika tiada `iss` apabila sokongan diiklankan |
| Pengesahan token | Tandatangan, penerbit, khalayak, tamat tempoh, skop atau peranan |
| Penyimpanan kelayakan | Asingkan kelayakan mengikut penerbit pelayan kebenaran |
| Pendaftaran klien | CIMD atau prapendaftaran; DCR tidak lagi disyorkan |

Gunakan aliran kod kebenaran dengan PKCE S256 untuk klien interaktif. Hantar
RFC 8707 `resource` dalam permintaan kebenaran dan token. Rekodkan
penerbit yang dijangka bersama transaksi PKCE dan bandingkan sebarang respons yang ada
`iss` menggunakan perbandingan rentetan tepat sebelum menebus kod. Jika metadata menetapkan
`authorization_response_iss_parameter_supported: true`, tolak juga jika tiada
`iss` . Sahkan token dan kebenaran khusus operasi pada setiap permintaan
sumber, bukan hanya semasa penemuan.

Utamakan Dokumen Metadata ID Klien (CIMD) jika disokong, atau gunakan
prapendaftaran. Jangan guna semula kelayakan klien selepas penerbit berubah.

CIMD tidak menjadikan metadata HTTPS sewenang-wenangnya selamat. Hadkan saiz dan tempoh pengambilan,
sahkan ubah hala, selesaikan dan sahkan semula alamat destinasi, serta sekat
sasaran peribadi, gelung balik, pautan setempat dan metadata awan melainkan dibenarkan secara jelas
oleh dasar pembangunan setempat yang berasingan. Gunakan kawalan SSRF yang sama
pada metadata sumber, metadata penerbit dan pengambilan URL yang dipacu alat.

Klien awam tidak boleh merahsiakan rahsia klien. Klien sulit mesti melindungi
kelayakannya, sebaik-baiknya melalui identiti terurus atau stor kelayakan
selamat. Jangan jadikan kebolehan model mengulangi rahsia sebagai pengesahan.

## Jangan hantar terus token

Pelayan MCP mesti menolak token yang tidak dikeluarkan untuk khalayak sumbernya sendiri.
Jangan terima token yang ditujukan kepada Microsoft Graph atau Foundry lalu majukannya
tanpa perubahan. Dapatkan kelayakan hiliran yang berasingan melalui pertukaran yang
dibenarkan secara jelas, aliran delegasi atau identiti beban kerja. Tegakkan kedua-dua
kebenaran operasi MCP dan kebenaran API hiliran.

Apabila bertindak sebagai proksi OAuth, dapatkan **persetujuan bagi setiap klien sebelum** memulakan
aliran huluan. Ikat persetujuan pada pengguna, ID klien, skop dan URI ubah hala
yang tepat. Kuki persetujuan sedia ada daripada penyedia huluan tidak membenarkan
klien MCP yang baru didaftarkan. Gunakan perlindungan CSRF, state sekali guna, kuki selamat
dan kawalan antirangka untuk persetujuan pelayar.

## Tanpa keadaan bukan bermaksud tanpa kebenaran

Tiada sesi protokol atau jabat tangan pemulaan dalam teras semasa.
Setiap permintaan membawa versi dan keupayaan dalam `_meta`; penghalaan HTTP menggunakan
`Mcp-Method` dan `Mcp-Name` jika diperlukan. Medan ini ialah metadata yang tidak dipercayai,
bukan identiti. Jangan sekali-kali memberikan kebenaran berdasarkan nama klien, ID sambungan atau sesi yang diingati.
Sesi.

Contoh [konteks](../../../../05-AdvancedTopics/samples/advanced_server.py) menunjukkan pemegang yang
dijana pelayan secara eksplisit, dengan tamat tempoh, pembatalan dan semakan pemilik. Pengikatan kepada pengguna OS
hanya untuk stdio setempat. Pelayan jauh mesti mengikat pemegang kepada prinsipal
yang disahkan dan mengesahkan semula setiap penggunaan terhadap stor kongsi. Rintangan
terhadap tekaan sahaja bukan kebenaran.

MRTR `requestState` dikawal oleh penyerang apabila dikembalikan oleh klien.
Lindungi keadaan yang mempengaruhi logik perniagaan dengan pengikatan integriti, prinsipal, operasi,
parameter dan tamat tempoh. Tambah penguatkuasaan sekali guna pada bahagian pelayan untuk
tindakan sekali sahaja. Jangan anggap permintaan mendapatkan maklumat borang sebagai pengganti
pengesahan atau kelulusan kesan sampingan.

## Kawalan pengangkutan setempat

Pelayan [fixture HTTP](../../../../05-AdvancedTopics/samples/http_server.py) diikat pada `127.0.0.1`
dan membolehkan senarai izin Host dan Origin yang jelas. Ia hanya mendedahkan operasi aritmetik
dan **bukan** titik akhir pengeluaran yang selamat. Pemeriksaan gelung balik dan Origin
mengurangkan risiko pengikatan semula DNS; pemeriksaan ini tidak menggantikan pengesahan.

Gunakan [salam OAuth](../mcp-oauth2-demo/README.md) untuk aliran mesin-ke-mesin setempat yang dilindungi.
Ujiannya melaksanakan pengeluaran token sebenar, penolakan sumber yang salah, semakan penerbit dan khalayak serta panggilan alat SDK rasmi.
Ia bukan pelayan kebenaran pengeluaran atau pelaksanaan log masuk pelayar.
Ia bukan pelayan kebenaran pengeluaran atau pelaksanaan log masuk pelayar.

## Keselamatan model dan alat

Anggap petikan carian, dokumen, output alat dan argumen ejen sebagai
data tidak dipercayai. Asingkan arahan, kekalkan asal usul, benarkan alat
dan destinasi secara senarai izin, serta perlukan kelulusan jelas untuk tindakan sensitif.
Hadkan saiz input, saiz output, keserentakan, masa pelaksanaan dan kos penyedia.
Gunakan pengasingan proses/dan kontena untuk beban kerja boleh laksana; jangan dedahkan alat
shell atau penulisan fail tanpa sekatan sebagai contoh untuk pemula.

Microsoft Prompt Shields dan Azure AI Content Safety boleh menambah isyarat
pengesanan; ia bukan bukti bahawa serangan suntikan gesaan dapat dicegah atau sempadan
kebenaran terjamin. Uji positif palsu, negatif palsu, gangguan dan keperluan pengekalan data
sebelum mengaktifkannya. Tiada integrasi Content Safety langsung
yang didakwa di sini.

## Pemantauan dan rantaian bekalan

Tulis log stdio ke stderr dan gunakan OpenTelemetry atau saluran paip telemetri yang diluluskan
untuk penggunaan. Kaburkan token, kunci API dalam rentetan pertanyaan, kandungan peribadi
dan pengecualian mentah penyedia. Rekodkan nama operasi, kod status yang selamat
tempoh, pengecam korelasi dan keputusan dasar. Hadkan
akses telemetri dan tetapkan tempoh pengekalan dengan teliti.

Kunci versi kebergantungan, semak keluaran huluan, jalankan pengimbasan kebergantungan natif
dan simpan fail kunci yang telah diuji apabila ekosistem menggunakannya. Ujian unit yang lulus
tidak membuktikan liputan imbasan kebergantungan. Semak penemuan keselamatan yang dilaporkan
melalui proses keselamatan peribadi repositori.

## Uji dan bukti

Daripada `05-AdvancedTopics`jalankan:

```powershell
python -m pytest tests -q
```

Periksa ujian terfokus untuk pemilik yang salah/pemegang tamat tempoh, Host dan
Origin tidak sah, ralat versi protokol, kegagalan penyedia dan kelulusan Foundry yang jelas.
Jalankan ujian contoh Java yang berasingan dari direktorinya seperti yang didokumenkan.
Ini ialah semakan tingkah laku, bukannya ujian penembusan atau pengesahan keselamatan.
Semakan ini tidak menguji panggilan langsung Entra, OAuth luaran, penggunaan Azure atau
perkhidmatan keselamatan; semua itu memerlukan sumber dan kelayakan yang dikonfigurasi.

## Semak dan rumuskan

Adakah token OAuth untuk API lain memadai untuk memanggil sumber MCP ini? Tidak.
Sahkan khalayak yang dituju token dan kebenaran bagi setiap operasi.
Metadata penemuan dan pemegang yang dibekalkan klien bukan bukti identiti.

## Langkah seterusnya

**Sebelumnya:** [penskalaan](../mcp-scaling/README.md) ·
**Seterusnya:** [carian web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->