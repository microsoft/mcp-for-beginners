# Bina aliran kerja MCP dengan Microsoft Foundry Toolkit

Pelajaran terdahulu dalam perjalanan ini: [Modul 07: Pengajaran daripada penggunaan awal](../07-LessonsfromEarlyAdoption/README.md).
Gunakan konsep MCP pada ejen pelayar, pelayan cuaca dan aliran kerja
Git yang dibenarkan/editor.
Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ini ialah **peringkat pertengahan** lanjutan laluan peringkat permulaan. Selesaikan
pelajaran terdahulu tentang klien, pelayan dan alat MCP terlebih dahulu. Setiap makmal mengambil masa
**45–90 minit**, tidak termasuk persediaan perisian, muat turun dan sebarang
penyediaan awan. Makmal ini dibina secara berurutan; halaman Inspector ialah
rujukan pilihan yang digunakan oleh Makmal 2–4.

Sesuatu **ejen** ialah aplikasi yang menggunakan model dan alat untuk melaksanakan
tugas. **hos** menjalankan ejen, klien MCP **klien** menyambungkannya kepada
**pelayan**, dan pelayan mendedahkan keupayaan seperti alat. Alat melaksanakan
operasi; sumber menyediakan data; gesaan membekalkan mesej boleh guna semula
templat. Sesuatu **pelaksanaan** ialah tika bernama model daripada pembekal anda.
Contohnya, ejen Python dalam makmal pelayar ialah hos, `mcp.Client` ialah klien,
dan penyesuai pelayar ialah pelayan.
**stdio** menyambungkan klien dan pelayan setempat melalui input dan output standard.
Streamable HTTP menggunakan permintaan HTTP; sebaliknya, `127.0.0.1` ialah alamat gelung balik
komputer semasa, bukannya alamat rangkaian awam.

## Laluan pembelajaran

| Makmal | Perkara yang akan dipelajari | Sampel boleh dijalankan |
| --- | --- | --- |
| [1: Terokai model dan ejen](lab1/README.md) | Bandingkan pelaksanaan, reka bentuk gesaan dan kenal pasti sempadan hos/klien/pelayan | Tiada pelayan MCP dalam latihan UI sahaja ini |
| [2: Sambungkan ejen pelayar](lab2/README.md) | Temui alat, automatikkan Chromium dan terjemahkan panggilan alat kepada pembekal model | [Penyesuai pelayar dan ejen](lab2/code/README.md) |
| [3: Bina pelayan cuaca](lab3/README.md) | Terbitkan alat, sumber dan gesaan bertip; nyahpepijat stdio dan HTTP | [Sampel cuaca](lab3/code/weather_mcp/README.md) |
| [4: Automatikkan aliran kerja pembangunan](lab4/README.md) | Benarkan pengklonan GitHub dan pelancaran editor; uji tanpa penulisan luaran | [Sampel/editor Git](lab4/code/github_mcp_server/README.md) |

Video asal [video bengkel](https://youtu.be/r34Csn3rkeQ) dan tangkap layar
mendahului migrasi ini. Gunakan kod dan arahan yang disertakan dan bukannya
membina semula fail templat Toolkit lama.

## Versi dan prasyarat

Garis dasar yang boleh dihasilkan semula ialah CPython **3.13.17**, MCP Python SDK **2.3.0**,
OpenAI Python SDK **3.65.0**, Playwright **1.65.2**, debugpy **1.8.22**,
pytest **9.2.0**, dan Inspector pilihan **2.18.0** dengan Node.js **26.14.0 LTS**.
Versi tetap pembekal model dan pustaka pelayar ialah versi yang telah diuji dan tersedia,
bukannya dakwaan bahawa ia ialah pakej terkini yang diterbitkan.

Pasang Python dan Git terlebih dahulu. Untuk latihan visual, pasang VS Code,
sambungan Python dan Python Debugger, serta
[Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools).
GitHub Copilot adalah pilihan. Tiada sumber atau kelayakan Azure diperlukan untuk
aliran kerja pelayar/dan cuaca lalai atau ujian automatik.

**Microsoft Foundry** ialah nama produk semasa. Label UI Toolkit dan
ketersediaan pembekal bergantung pada versi sambungan dan akaun. Nama
pelaksanaan model adalah milik sumber anda; jangan gantikannya dengan nama model daripada
tangkap layar lama. Ejen pilihan menggunakan
[Azure OpenAI dalam API v1 Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/openai/api-version-lifecycle)
pada `/openai/v1/`, bukannya titik akhir GitHub Models yang telah dihentikan atau API pratonton bertarikh.

## Pasang dan uji modul lengkap

Jalankan arahan PowerShell ini dari direktori ini. Laluan persekitaran maya yang
pendek mengelakkan had panjang laluan maksimum lama Windows dalam `pywin32` kebergantungan.
Gunakan persekitaran baharu dan bukannya menggunakan semula penterjemah projek lain.

```powershell
python --version
python -m venv "$env:TEMP\mcp10-env"
$python = "$env:TEMP\mcp10-env\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python -m playwright install chromium
& $python -m pytest -q tests
& $python .\lab2\code\agent.py
```

Jangkakan bilangan ujian bukan sifar dan tiada kegagalan. Pelaksanaan lalai ejen melancarkan
Chromium, membuka halaman yang disertakan dan mencetak `resultType: "complete"` dengan
`structuredContent.title` sama dengan `MCP browser lesson`. Ia tidak memanggil model.
Pada macOS/dan Linux, gunakan `python3`, laluan pendek seperti `/tmp/mcp10-env`, dan persekitaran itu
punya `bin/python`; prasyarat sistem Linux Playwright mungkin memerlukan
`python -m playwright install --with-deps chromium`.

Fail kunci yang disertakan merekodkan versi dan cincangan kebergantungan yang tepat. Sebagai
alternatif kepada pip, pasang uv **0.13.10** dan jalankan:

```powershell
$env:UV_PROJECT_ENVIRONMENT = "$env:TEMP\mcp10-uv"
uv sync --frozen --extra dev --python 3.13.17
uv run --frozen python -m playwright install chromium
uv run --frozen python -m pytest -q tests
```

Ini ialah pelajaran yang dijalankan daripada kod sumber, bukannya pengedaran Python yang dipasang. Jika hos
pakej tidak tersedia, gunakan cermin yang diluluskan atau selesaikan
masalah TLS; jangan nyahdayakan pengesahan sijil. Lihat
[persediaan Inspector](inspector/README.md) untuk laluan binaan sumber pilihannya.

### Mengubah kebergantungan

Pastikan `pyproject.toml`, `uv.lock`, dan `requirements.lock` selaras. Selepas perubahan kebergantungan yang
disengajakan, gunakan versi uv yang didokumenkan untuk menjana semula
kedua-dua fail kunci dari direktori ini:

```powershell
uv lock
uv export --frozen --extra dev --no-emit-project -o requirements.lock
```

Kemas kini garis dasar versi di atas apabila perlu. Aliran kerja pengesahan Sample
menyemak bahawa manifes sepadan dengan `uv.lock` dan bahawa fail requirements yang disemak cincang sepadan dengan eksport beku. Kemudian ia menguji
kedua-dua laluan pemasangan yang didokumenkan dalam persekitaran bersih yang berasingan, termasuk ujian klien HTTP setempat
dan pelayan/serta aliran kerja halaman setempat lalai ejen pelayar. Semakan ini tidak
mengesahkan akses model langsung pilihan, log masuk Azure atau penulisan GitHub luaran.
Ia tidak mengesahkan akses model langsung pilihan, log masuk Azure atau penulisan GitHub luaran.

## Fahami sambungan

Dalam contoh ini, penemuan membolehkan klien mengetahui identiti pelayan,
versi yang disokong dan keupayaan. Klien menggunakan
`Client(..., mode="2026-07-28")` diikuti oleh
`client.session.send_discover("2026-07-28")`, mengesahkan respons bertip itu,
dan menggunakannya. Ini memintas cache penemuan sintetik yang diisi oleh
mod versi eksplisit. Ia menyemak versi yang diiklankan dan tidak pernah kembali
kepada `initialize`. SDK 2.3.0 mengendalikan versi bagi setiap permintaan, keupayaan klien,
serta metadata identiti, pengepala HTTP, `Mcp-Method`/`Mcp-Name` identiti pelayan,
petunjuk cache dan `resultType`. Setiap permintaan HTTP adalah kendiri;
contoh ini tidak menggunakan `Mcp-Session-Id`, SSE yang boleh disambung semula atau keadaan sambungan tersirat.

Ujian menggunakan laluan SDK untuk alat, sumber dan gesaan. Ujian ini menggunakan
cuaca sintetik, repositori Git setempat sementara, panggilan editor yang
dirakam dan respons pembekal simulasi. Ujian ini tidak mencipta repositori GitHub,
membuka editor, melaksanakan deployment ke Azure atau menanggung kos model.

## Sambung dan lakukan deployment dengan selamat

Utamakan stdio untuk alat desktop. HTTP hanya diikat pada `127.0.0.1`; senarai benarkan Host/dan Origin
didayakan. Ejen yang dihoskan di awan tidak dapat mencapai alamat gelung balik setempat anda.
Pelayan HTTP makmal tidak mempunyai pengesahan dan bukan
perkhidmatan pengeluaran. Jangan dedahkannya melalui terowong awam atau ubah alamat ikatan
kepada `0.0.0.0` sebagai jalan pintas.

Untuk pengeluaran, laksanakan TLS, kebenaran MCP dengan token yang terikat pada khalayak,
kebenaran alat bagi setiap pengguna, senarai benarkan asal yang eksplisit, kuota, tamat masa
dan pekerja terpencil. Jangan majukan kelayakan pembekal kepada pelayan MCP atau
terima teks halaman pelayan/sebagai kuasa untuk melakukan perubahan. Semak
[amalan terbaik keselamatan MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
sebelum deployment.

## Penyelesaian masalah

- Jika `python --version` bukan 3.13.17, pasang versi itu dan cipta semula
  persekitaran sebelum memasang fail kunci.
- Jika Chromium belum dipasang, jalankan semula arahan `playwright install chromium` itu
  dengan penterjemah yang sama `$python` yang digunakan untuk menjalankan ejen.
- Jika port 3001 sudah digunakan, hentikan pelayan lain sebelum memulakan
  pelayan seterusnya, atau tetapkan `PORT` dan kemas kini URL klien.
- Jika `server/discover` tamat masa, semak versi Python, persekitaran dan
  ralat pelayan. Pelaksanaan belum berjaya sehingga penemuan selesai.
- Ujian yang menggunakan lekapan tidak membuktikan bahawa pembekal langsung, pengklonan GitHub
  atau hos desktop berfungsi. Ikuti langkah langsung pilihan setiap makmal secara berasingan.

## Langkah seterusnya

Mulakan dengan [Makmal 1](lab1/README.md). Selepas Makmal 4, teruskan ke
[Modul 11: Makmal amali pelayan MCP](../11-MCPServerHandsOnLabs/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->