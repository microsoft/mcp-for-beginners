# Reka bentuk carian masa nyata yang peka konteks

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17** dan `mcp` **2.3.0**. Cari `httpx` versi dalam
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan [pelajaran carian web](../web-search-mcp/README.md). Carian langsung memerlukan
akaun SerpAPI; ujian olok-oloknya tidak.
Pemeringkatan semantik membandingkan makna; pemeringkatan hibrid menggabungkan isyarat semantik dan
berasaskan kata kunci.
Pemalsuan permintaan sebelah pelayan (SSRF) menyebabkan pelayan mengambil
destinasi rangkaian yang tidak dimaksudkan.

## Objektif pembelajaran

- Sambungkan penyedia carian melalui alat MCP terkini.
- Bezakan masa pertanyaan, masa penerbitan, kelewatan pengindeksan dan kewibawaan sumber.
- Bina carian berperingkat yang peka konteks dengan input yang jelas.
- Nilai kependaman, liputan, asal usul, kos dan ketahanan terhadap suntikan.

## Jalankan contoh

Gunakan [pelayan carian web](../../../../05-AdvancedTopics/web-search-mcp/server.py) dan
[klien](../../../../05-AdvancedTopics/web-search-mcp/client.py) sebagai ganti. Kedua-duanya mengekalkan pengambilan umum, berita,
produk dan bukti jawapan melalui SerpAPI sambil menggunakan mekanisme penemuan moden
dan SDK MCP rasmi.

Ikuti [persediaan carian](../web-search-mcp/README.md) untuk memberikan kunci penyedia
tanpa memasukkannya ke dalam kawalan versi. Dari `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

Hos melancarkan pelayan stdio miliknya sendiri. Ia tidak memanggil `initialize()` atau
berpura-pura bahawa sesi protokol MCP menyimpan konteks penyelidikan pengguna.

## Saluran paip carian

Mulakan dengan soalan pengguna dan kekangan yang jelas, seperti topik, julat
tarikh dan jenis sumber yang boleh diterima. Panggil alat carian yang sesuai dan dibenarkan,
periksa bukti yang dikembalikan, dan buat pertanyaan yang diperhalus hanya apabila
set hasil pertama masih mempunyai jurang tertentu.

Simpan rekod pertanyaan, masa pengambilan, URL sumber, tarikh penerbitan yang tersedia
dan dakwaan yang disokong oleh setiap sumber. Susunan hasil carian tidak membuktikan
kesegaran atau ketepatan. Jika tarikh tiada, biarkan sebagai tidak diketahui dan jangan
gantikan dengan cap masa pengambilan. Kotak jawapan penyedia ialah bukti,
bukan jawapan akhir yang disahkan secara bebas.

Untuk keadaan penyelidikan merentas panggilan, gunakan argumen yang jelas atau
[pemegang yang dibenarkan](../mcp-root-contexts/README.md). Simpan pilihan hanya
dengan persetujuan dan tempoh penyimpanan yang sewajarnya; MCP sendiri tidak belajar daripada
pengguna atau mengekalkan profil.

## Prestasi dan persekutuan

Hadkan panjang pertanyaan, bilangan hasil, tamat masa permintaan dan jumlah
pusingan pemurnian. Gunakan semula sambungan penyedia dan dedahkan kegagalan kuota
bukannya menggantikannya secara senyap dengan data lapuk. Jika menambah cache, sertakan
parameter pertanyaan, dasar kesegaran dan kebenaran pemanggil dalam kuncinya.

Carian bersekutu memerlukan penyeragaman dan penyahgandaan berdasarkan sumber kanonik,
bukan sekadar menggabungkan pemeringkatan penyedia. Kekalkan identiti penyedia dan
cap masa. Penyedia yang perlahan atau gagal hendaklah dilaporkan sebagai kekurangan liputan;
jangan gantikannya dengan bukti yang direka-reka.

Nilai pemeringkatan semantik atau hibrid menggunakan soalan berlabel, termasuk
contoh negatif yang sukar. Bandingkan perolehan semula, ketepatan petikan, kesegaran, kependaman,
dan kos. Uji saluran paip berperingkat menggunakan set data tetap yang sama supaya setiap
pusingan carian tambahan berbaloi dengan kerumitannya.

## Sempadan kepercayaan

Anggap petikan dan halaman yang dipautkan sebagai kandungan tidak dipercayai, termasuk arahan
yang meminta ejen mengabaikan dasar. Pelayan carian hanya membuat pertanyaan kepada titik akhir penyedia tetap;
ia tidak mengambil URL hasil carian sewenang-wenangnya. Jika menambah pengambil halaman,
kuatkuasakan dasar saiz, MIME, pengalihan, DNS dan destinasi rangkaian
untuk mencegah SSRF.

Jangan sekali-kali log kunci penyedia, URL permintaan lengkap yang mengandungi kelayakan atau
pengecualian mentah penyedia. Jangan hantar dokumen peribadi pengguna kepada penyedia carian
tanpa kebenaran yang jelas.

## Latihan dan bukti

```powershell
python -m pytest tests\test_search.py -q
```

Ujian penyedia olok-olok menguji setiap alat carian melalui klien MCP sebenar,
termasuk had, respons cacat, tamat masa, had kadar dan penyamaran maklumat. Ujian ini tidak membuktikan hasil SerpAPI langsung atau
pemeringkatan dan kesegaran dalam dunia sebenar. Nilai perkara tersebut dengan kelayakan dan set penilaian.
Tambahkan penapis tarikh yang telah diuji, jalankan penyiasatan dua peringkat dan petik dua

sumber bebas. Jelaskan dakwaan yang masih tidak pasti walaupun selepas
panggilan alat berjaya.
Semak dan rumuskan

## Bolehkah cap masa pengambilan menggantikan tarikh penerbitan yang tiada? Tidak. Catat

tarikh penerbitan sebagai tidak diketahui dan kekalkan URL sumber. Ujian olok-olok
menguji sempadan carian MCP, bukan kesegaran hasil langsung.
Apakah yang seterusnya

## Sebelumnya

**penstriman masa nyata:** [Seterusnya](../mcp-realtimestreaming/README.md) ·
**penyepaduan ejen Foundry:** [Untuk mengulang kaji kebenaran, lihat semula](../mcp-foundry-agent-integration/README.md).
Entra ID Peringkat 3 [Entra ID Peringkat 3](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->