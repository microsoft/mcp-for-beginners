# Makmal 4&#58; Automatikkan aliran kerja GitHub dan VS Code

Bina alat MCP yang mengklon repositori GitHub yang kebenarannya diberikan secara jelas dan membuka
folder yang terhasil dalam VS Code dengan MCP SDK **2.3.0**.
Pelajaran ini menyasarkan [spesifikasi MCP 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).
**&#42;&#42;Tahap&#42;&#42;:** Pertengahan&#46; **&#42;&#42;Tempoh&#42;&#42;:** 45–90 minit, tidak termasuk persediaan, muat turun,
dan penyediaan awan&#46;

## Objektif pembelajaran

- Asingkan niat model daripada kebenaran operator&#46;
- Hadkan akses sistem fail dan proses sebelum menambahkan alat kepada ejen&#46;
- Pulangkan hasil bertip dan ralat pelaksanaan yang jelas&#46;
- Uji alat yang mempunyai kesan sampingan melalui laluan MCP sebenar dengan lekapan yang diasingkan&#46;
- Bezakan kod pengajaran setempat daripada perkhidmatan pengeluaran yang disahkan&#46;

## Prasyarat

Selesaikan [Makmal 1–3](../README.md#learning-path)&#46; Pasang CPython **3.13.17**
dan Git&#46; Pelancaran editor sebenar juga memerlukan VS Code atau VS Code
Insiders serta kelulusan operator yang jelas&#46; Penyahpepijatan menggunakan debugpy pilihan
**1.8.22** dan [Inspector **2.18.0**](../inspector/README.md).
Langganan model tidak diperlukan untuk ujian&#46;

## Reka bentuk alat

Baca [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py)&#46; Fail ini menyediakan
`git_clone_repo` dan `open_in_vscode`; alat cuaca yang disalin telah dialih keluar&#46;
Alat ini memulangkan model Pydantic supaya klien menerima output yang boleh dibaca mesin&#46;

Operator (orang yang menjalankan pelayan) mengkonfigurasi
`MCP_WORKSPACE`&#46; Senarai benarkan ialah set nilai yang dibenarkan secara jelas&#46;
Setiap folder yang diminta mesti diselesaikan sepenuhnya di dalamnya&#46; Pengklonan juga
memerlukan URL GitHub HTTPS yang tepat dalam `MCP_ALLOWED_REPOSITORIES`.
Sasaran sedia ada ditolak&#46; Proses Git tidak mengklon submodul secara rekursif
dan mempunyai had masa&#46; Tiada shell digunakan&#46;

Membuka projek ialah kesan sampingan yang berasingan&#46; Wajibkan `MCP_ALLOW_EDITOR=1`
dan boleh laku natif yang dipercayai dalam `MCP_VSCODE_EXE` atau
`MCP_VSCODE_INSIDERS_EXE`&#46; Alat ini tidak menukar laluan yang dibekalkan model menjadi
arahan shell atau bergantung pada perkaitan fail Windows&#46;

Anotasi seperti `destructiveHint: false` ialah metadata deskriptif, bukannya
pemberian kebenaran&#46; Penggunaan yang disahkan masih memerlukan kebenaran
setiap pengguna dan aliran pengesahan sebelum mengklon atau melancarkan editor&#46;

## Jalankan contoh

Ikuti [persediaan dan arahan tepat bagi contoh](code/github_mcp_server/README.md).
Secara lalai, penemuan berfungsi tetapi kedua&#45;dua alat menolak kesan sampingan&#46; Kekalkan
tetapan lalai itu semasa meneroka skema dan hasil ralat dalam Inspector&#46;
Cuba `git_clone_repo` dengan URL GitHub HTTPS dan folder relatif baharu
tanpa mengkonfigurasi senarai benarkan&#46; Anda sepatutnya mendapat ralat yang menyatakan repositori tiada
dalam `MCP_ALLOWED_REPOSITORIES`; pengklonan tidak sepatutnya bermula&#46;

Untuk Agent Builder desktop atau mod ejen Copilot, tambahkan titik akhir HTTP Streamable setempat
secara manual atau konfigurasikan proses stdio&#46; Gunakan versi hos
sahaja yang menyokong protokol sasaran dan luluskan hanya alat yang dimaksudkan&#46;
Pilih model yang tersedia dalam akaun anda; jangan bergantung pada nama model daripada
bengkel lama&#46;

Selepas operator mengkonfigurasi ruang kerja, senarai benarkan repositori dan editor,
contoh gesaan ialah&#58;

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Gesaan alat tidak menggantikan pengesahan yang dikuatkuasakan oleh hos&#46; Jangan berikan
kelayakan atau jalankan gesaan ini terhadap repositori sebenar semasa pengesahan
automatik&#46;

## Uji tanpa perubahan luaran

Daripada [persekitaran pengesahan akar modul](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Ujian Git mencipta dan mengklon repositori setempat sementara&#46; Ia hanya menggantikan
sumber GitHub jauh, jadi tingkah laku Git dan sistem fail sebenar dijalankan dalam
lekapan&#46; Ujian editor menangkap pemanggilan proses natif yang tepat
tanpa membuka aplikasi&#46; Kes sasaran berulang, URL tidak sah, laluan keluar daripada direktori,
kebenaran dan tamat masa memulangkan ralat yang jelas melalui MCP&#46;

Ujian ini bukan bukti pengklonan GitHub sebenar atau GUI desktop&#46; Jalankan pemeriksaan sebegitu
hanya dengan kebenaran berasingan dalam direktori khusus&#46; Lihat
[sempadan pengeluaran](../README.md#connect-and-deploy-safely) sebelum menggunakan
sebarang perkhidmatan yang melancarkan proses&#46;

## Semak dan selesaikan masalah

Mengapakah gesaan contoh tidak mencukupi sebagai kebenaran? Model boleh meminta
alat, tetapi pelayan menguatkuasakan ruang kerja, senarai benarkan URL dan suis
editor; hos pengeluaran juga memerlukan pengesahan khusus pengguna&#46; Jika panggilan
ditolak selepas kelulusan, semak URL tepat, ruang kerja sedia ada dan
folder relatif menggunakan [arahan contoh](code/github_mcp_server/README.md#troubleshooting).

## Hasil bengkel

Anda telah berlatih memilih model, penemuan alat moden, automasi pelayar,
keupayaan cuaca bertip dan alat aliran kerja yang mengambil kira kebenaran&#46;
Sebelumnya&#58; [Makmal 3&#58; Bina dan nyahpepijat pelayan cuaca](../lab3/README.md).
Teruskan ke
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), atau lihat semula
[gambaran keseluruhan Modul 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->