# Microsoft Entra ID dan kebenaran MCP

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Latihan Python tempatan menggunakan Python **3.13.17**, `mcp` **2.3.0**, dan
`azure-identity` **1.27.0**. Contoh Java yang dilindungi
[Contoh Java](../mcp-oauth2-demo/README.md) menggunakan Java **25.0.5.1+2**,
Spring AI **2.1.0**, dan MCP Java SDK **2.2.0**.

**Peringkat 3 · Pertengahan · Anggaran 60–120 minit**, tidak termasuk persediaan,
muat turun dan penyediaan awan. Lengkapkan dahulu [keselamatan Modul 02](../../02-Security/README.md),
[pengesahan ringkas](../../03-GettingStarted/11-simple-auth/README.md),
dan [pelajaran OAuth tempatan](../mcp-oauth2-demo/README.md).

Microsoft Entra ID ialah penyedia identiti. Ia mengeluarkan token yang boleh disahkan oleh pelayan MCP yang
dikonfigurasikan secara berasingan; mendaftarkan aplikasi sahaja tidak
melindungi titik akhir.

Aliran di bawah menggunakan istilah ini:

| Istilah | Maksud |
| --- | --- |
| Penerbit | Pelayan kebenaran yang mengeluarkan token |
| Audiens | Sumber yang menjadi tujuan token |
| Skop atau peranan | Kebenaran yang diminta atau diberikan untuk sesuatu operasi |
| JWT | JSON Web Token yang mengandungi tuntutan bertandatangan seperti penerbit dan audiens |
| OIDC | OpenID Connect, lapisan identiti yang dibina berasaskan OAuth |
| SSRF | Pemalsuan permintaan sebelah pelayan, iaitu keadaan apabila pelayan dipujuk untuk mengambil data daripada destinasi yang tidak dimaksudkan |
| PKCE | Proof Key for Code Exchange, yang mengikat kod kebenaran kepada klien yang memintanya |
| CIMD | Client ID Metadata Documents, cara untuk menerbitkan maklumat pendaftaran klien |
| DCR | Dynamic Client Registration, mekanisme pendaftaran yang tidak digunakan lagi dalam spesifikasi MCP semasa |

## Objektif pembelajaran

- Bezakan klien OAuth awam dan sulit daripada pelayan MCP.
- Rancang pendaftaran Entra untuk sumber MCP jauh.
- Sahkan audiens, penerbit, skop dan peranan aplikasi bagi setiap operasi.
- Asingkan kebenaran MCP daripada kelayakan Foundry hiliran.
- Uji sempadan kebenaran tempatan sebelum penggunaan yang bergantung pada kelayakan.

## Peranan dan aliran

Pelayan MCP ialah sumber yang dilindungi. Klien MCP mendapatkan token akses
untuk sumber tersebut. Entra ID ialah penyedia identiti dan kebenaran luaran;
model bukan salah satu daripada komponen ini.

Aplikasi desktop atau pelayar biasanya ialah klien **awam**, sama ada
pelayan MCP adalah tempatan atau jauh. Ia tidak dapat menyimpan rahsia klien dengan selamat.
Daemon dengan kelayakan yang dilindungi ialah klien **sulit**. Lokasi pelayan
sahaja tidak menentukan jenis klien.

Untuk klien HTTP interaktif:

1. Baca cabaran 401 pelayan dan Protected Resource Metadata RFC 9728.
2. Temukan pelayan kebenaran yang dipilih melalui metadata OAuth yang disahkan/dan OIDC.
3. Gunakan klien yang telah didaftarkan atau CIMD jika penyedia menyokongnya.
4. Minta kod kebenaran bersama PKCE S256, dengan perlindungan state dan
   penunjuk `resource` RFC 8707 untuk sumber MCP ini.
5. Sebelum menebus kod, bandingkan sebarang respons kebenaran yang hadir
   `iss` dengan tepat dengan penerbit yang direkodkan. Jika metadata mengiklankan sokongan
   penerbit, tolak jika `iss` tiada juga.
6. Sertakan penunjuk sumber yang sama dalam permintaan token.
7. Hantar token akses yang terikat pada audiens dengan setiap permintaan HTTP MCP.

Jangan normalkan penerbit dalam respons kebenaran sebelum membuat perbandingan.
Simpan kelayakan di bawah pelayan kebenaran yang mengeluarkannya, bukan sekadar
nama paparan pelayan. DCR tidak lagi digunakan; jika mengekalkannya untuk keserasian,
gunakan pendaftaran yang betul `application_type` dan terikat pada penerbit.

Pendaftaran aplikasi Entra dan parameter token yang disokong bergantung pada
tenant dan aliran yang dipilih. Sahkan penyepaduan berdasarkan panduan Entra
dan MCP semasa; jangan dakwa pematuhan protokol hanya kerana token pembawa OAuth
generik berfungsi.

## Konfigurasikan sumber jauh dengan teliti

Daftarkan aplikasi sumber dan dedahkan kebenaran terdelegasi yang berskop sempit
serta/atau peranan aplikasi. Daftarkan klien secara berasingan dengan jenis
awam atau/sulit yang sesuai dan URI ubah hala yang tepat. Gunakan penerbit dipercayai khusus
tenant melainkan anda telah melaksanakan dan
menguji dasar kepercayaan berbilang tenant secara jelas.

Pelayan sumber mesti mengesahkan tandatangan JWT menggunakan kunci dipercayai penerbit,
penerbit, audiens yang dijangka, tuntutan masa dan skop atau peranan
yang diperlukan oleh setiap alat. Menerima sebarang token daripada tenant yang
dikenali tidak mencukupi. Simpan kunci dalam cache dengan selamat dan sokong penggiliran; jangan lumpuhkan pengesahan tandatangan
atau tempoh sah apabila pengambilan metadata gagal.

Terbitkan metadata sumber terlindung yang betul dan cabaran yang berguna melalui
aplikasi MCP atau gerbang anda. Pendaftaran aplikasi Entra sahaja
tidak menerbitkan metadata RFC 9728 untuk titik akhir MCP anda.

## Kawalan pengangkutan dan aplikasi

Sediakan titik akhir jauh melalui HTTPS. Untuk HTTP tempatan, ikat pada `127.0.0.1` alamat gelung balik
dan sahkan Host serta Origin terhadap senarai yang dibenarkan secara jelas untuk mengurangkan risiko pengikatan semula DNS. Anggap pengambilan metadata OAuth
dan/CIMD sebagai sempadan SSRF, termasuk pemeriksaan
ubah hala dan penyelesaian semula DNS.

Jangan teruskan token Foundry atau Graph yang masuk kepada MCP, atau token MCP
tanpa perubahan kepada sumber hiliran. Dapatkan kelayakan hiliran yang dibenarkan secara berasingan.
Jika bertindak sebagai proksi OAuth, kuatkuasakan persetujuan pengguna bagi setiap klien
sebelum aliran huluan; kuki persetujuan huluan yang sedia ada tidak mencukupi.

MCP tidak mempunyai keadaan: metadata klien bukan identiti. Apabila aplikasi menyimpan
keadaan antara permintaan, ikat akses kepada pemanggil yang disahkan dan semak semula
kebenaran pada setiap penggunaan. Peringkat 5 [senarai semak keselamatan](../mcp-security/README.md)
mengupas pemegang dan permintaan berbilang perjalanan pergi balik dengan lebih terperinci.

## Amalkan sempadan kebenaran

Gunakan [salam MCP yang dilindungi OAuth](../mcp-oauth2-demo/README.md) untuk mempelajari metadata,
token terikat sumber, penguatkuasaan penerbit/dan audiens serta panggilan alat moden.
Pelayan kebenaran dalam prosesnya ialah lekapan mesin-ke-mesin tempatan,
**bukan Entra ID**, dan tidak melaksanakan PKCE pelayar atau CIMD.

Jambatan [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
menggunakan `DefaultAzureCredential` untuk sambungan awan yang berasingan dan klien MCP moden rasmi untuk subproses tempatan. Ujiannya memalsukan Foundry
serta menguji sempadan kelulusan dan pembersihan tanpa kelayakan.
Latihan tempatan ini tidak merangkumi log masuk Entra secara langsung, persetujuan tenant, penemuan pelayan kebenaran luaran atau penggunaan Azure. Semua ini memerlukan tenant dan sumber yang

dikonfigurasikan. Lengkapkan ujian tersebut sebelum menyifatkan sesuatu penggunaan sebagai dilindungi oleh
Entra ID.
Lengkapkan ujian tersebut sebelum menyifatkan sesuatu penggunaan sebagai dilindungi oleh Entra ID.
oleh Entra ID.

## Latihan

Dokumentasikan penerbit yang dimaksudkan, URI sumber MCP,/audiens, skop terdelegasi atau
peranan aplikasi, URI ubah hala dan jenis klien. Uji penerbit yang salah, audiens yang salah, token tamat tempoh, skop tiada, metadata berubah dan persetujuan ditolak.
Jangan sekali-kali menampal token sebenar ke dalam kod sumber, buku nota, data lekapan ujian atau teks isu.
Jangan sekali-kali menampal token sebenar ke dalam kod sumber, buku nota, data lekapan ujian atau teks isu.

Untuk pemeriksaan tempatan, semak semula `mvn clean verify` arahan
Ujiannya sepatutnya berakhir dengan `BUILD SUCCESS` dan menunjukkan kebenaran terikat sumber tanpa tenant Entra. Jika pemeriksaan tempatan gagal, gunakan ralat Maven
dan langkah penyelesaian masalah dalam pelajaran OAuth sebelum meneruskan.
dan langkah penyelesaian masalah dalam pelajaran OAuth sebelum meneruskan.

## Semak pemahaman anda

Adakah token yang sah daripada tenant anda secara automatik membenarkan akses kepada setiap alat MCP?
Tidak. Pelayan juga mesti mengesahkan audiens yang dimaksudkan dan memeriksa skop
atau peranan yang diperlukan bagi setiap operasi. Latihan tempatan ini tidak mengesahkan penggunaan Entra secara langsung.
Latihan tempatan ini tidak mengesahkan penggunaan Entra secara langsung.

## Rujukan

- [Kebenaran MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Amalan terbaik keselamatan MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Platform identiti Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Pengesahan Entra Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Langkah seterusnya

**Sebelumnya:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Seterusnya:** [menguji pelaksanaan MCP](../../03-GettingStarted/08-testing/README.md),
kemudian penggunaan.
Semak semula [penyepaduan ejen Foundry](../mcp-foundry-agent-integration/README.md)
dalam Peringkat 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->