# Pengesahan perusahaan dalam Python

> Pelajaran ini menyasarkan [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan perwakilan pengguna, sambungan kelayakan klien dan Pengesahan Terurus Perusahaan
terhadap IdP setempat, pelayan kebenaran MCP setempat dan dua
pelayan MCP setempat. Baca [gambaran keseluruhan pelajaran](../../README.md) dahulu.

> [!CAUTION]
> Ini ialah kelengkapan pengajaran, bukan kod untuk pengeluaran. Ia menandatangani token menggunakan
> kunci ES256 sementara yang dijana dalam memori, menggunakan jam tetap dan menghalakan
> permintaan “HTTP” melalui panggilan fungsi. Ia tidak menerbitkan JWKS, memutarkan
> kunci, menyimpan rahsia dengan selamat atau membuka soket. Gunakan pembekal identiti anda dan
> sokongan OAuth MCP SDK dalam penggunaan sebenar.

## Prasyarat dan persediaan

Gunakan Python 3.13.17. Dalam direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Pada macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebaliknya.
Satu-satunya versi terkunci ialah MCP SDK 2.3.0. Ia turut memasang PyJWT dan `cryptography`, yang
digunakan oleh kelengkapan ujian untuk menandatangani token. Untuk menjalankan ujian dengan pytest, pasang juga
`"pytest>=9.2.0,<10"`. Pelaksana `unittest` pustaka standard juga boleh digunakan.

## Jalankan

```powershell
python -W error demo.py
```

Demo ini menjalankan lapan senario dan mencetak satu laporan JSON. Laporan itu tidak pernah
mengandungi token. Bandingkannya dengan
[output yang dijangka](../../README.md#expected-output).

Untuk menjana semula transkrip HTTP dalam `../../transcripts`, jalankan:

```powershell
python -W error demo.py --write-transcripts
```

Satu ujian membandingkan transkrip yang dikomitkan dengan output baharu, jadi jana semula transkrip tersebut
setiap kali anda mengubah kelengkapan ujian.

## Sahkan

```powershell
python -W error -m pytest -q
```

Atau, tanpa pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Jangkakan 33 ujian lulus. Ujian ini tidak memerlukan rangkaian: satu ujian menyahdayakan soket dan
menjalankan setiap senario. Setiap ujian berakhir dengan audit yang menyemak setiap token yang dikeluarkan atau
diterima berdasarkan had yang diambil daripada konfigurasi, maka aliran yang meluaskan
akses akan menyebabkan ujian yang menjalankannya gagal. Lihat
[Sahkan tingkah laku](../../README.md#verify-the-behavior) untuk ujian yang dipadankan
dengan setiap kriteria.

## Kandungan direktori ini

| Fail | Fungsinya |
| --- | --- |
| `idp.py` | IdP perusahaan. Mengesahkan pengguna, kemudian menukar token ID kepada ID-JAG (RFC 8693) di bawah dasar kumpulan. |
| `authorization_server.py` | Pelayan kebenaran MCP dengan penerbit yang mempunyai laluan. Menyokong `authorization_code` dengan PKCE, `refresh_token`, `client_credentials`dan geran pembawa JWT untuk ID-JAG. Menolak token muat semula melainkan dikonfigurasikan. |
| `resource_server.py` | Lapisan HTTP pelayan MCP. Menyemak `typ`, `iss`, `aud`, skop dan `Mcp-Method` serta `Mcp-Name` pengepala, dan menyediakan metadata sumber terlindung. |
| `discovery.py` | Membina URL metadata mengikut tertib SEP-2351 dan menyemak metadata `issuer`. |
| `client.py` | Tiga klien: perwakilan pengguna, perkhidmatan dan ejen EMA. Turut merangkumi semakan RFC 9207, rundingan sambungan, sandaran dan kelayakan yang dikunci mengikut penerbit. |
| `world.py` | Menghubungkan semua pihak dalam satu dunia dalam memori, menghalakan permintaan mengikut hos dan laluan, serta menolak sebarang hos yang bukan miliknya. |
| `tokens.py` | Pembantu penandatanganan dan pengesahan JWT untuk tujuan pengajaran sahaja. |
| `wire.py` | Jenis permintaan dan respons yang menyerupai HTTP. |
| `asgi.py` | Penyesuai ASGI supaya pembekal OAuth MCP SDK boleh memanggil kelengkapan ujian dalam proses yang sama. |
| `demo.py` | Menjalankan senario, mencetak laporan dan memaparkan transkrip. |
| `test_enterprise_auth.py` | Ujian. |

## Cuba tetapan kelengkapan ujian yang berbeza

`world.build_world()` menerima argumen kata kunci yang mengubah satu perkara pada satu masa.
Contohnya, nyahdayakan profil ID-JAG dalam metadata pelayan kebenaran
dan berikan klien sandaran kepada ejen EMA. Dari direktori ini:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Output yang dijangka:

```text
200 ['fallback:authorization_code']
```

Tanpa `fallback=`, ejen mencetuskan ralat `ExtensionUnavailable` sebelum menghantar
sebarang permintaan token. Baca `build_world` dalam `world.py` untuk tetapan lain, seperti
seperti `metadata_location`, `issue_refresh_tokens`, `include_iss`dan
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->