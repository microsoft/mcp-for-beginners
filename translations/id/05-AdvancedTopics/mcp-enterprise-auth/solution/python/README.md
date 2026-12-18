# Autentikasi enterprise di Python

> Pelajaran ini menargetkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan delegasi pengguna, ekstensi kredensial klien, dan Enterprise-Managed
Authorization terhadap IdP lokal, server otorisasi MCP lokal, dan dua
server MCP lokal. Baca [ikhtisar pelajaran](../../README.md) terlebih dahulu.

> [!CAUTION]
> Ini adalah fixture untuk pengajaran, bukan kode produksi. Fixture ini menandatangani token dengan
> kunci ES256 sementara yang dibuat di memori, menggunakan jam tetap, dan mengarahkan
> permintaan "HTTP" melalui pemanggilan fungsi. Fixture ini tidak menerbitkan JWKS, merotasi
> kunci, menyimpan rahasia dengan aman, atau membuka soket. Gunakan penyedia identitas Anda dan
> dukungan OAuth dari MCP SDK dalam deployment nyata.

## Prasyarat dan penyiapan

Gunakan Python 3.13.17. Di direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Di macOS/Linux, aktifkan dengan `source .venv/bin/activate` sebagai gantinya.
Satu-satunya versi yang dikunci adalah MCP SDK 2.3.0. SDK ini juga memasang PyJWT dan `cryptography`, yang
digunakan fixture untuk menandatangani token. Untuk menjalankan pengujian dengan pytest, pasang juga
`"pytest>=9.2.0,<10"`. Runner dari pustaka standar `unittest` juga dapat digunakan.

## Jalankan

```powershell
python -W error demo.py
```

Demo menjalankan delapan skenario dan mencetak satu laporan JSON. Laporan tersebut tidak pernah
berisi token. Bandingkan dengan
[keluaran yang diharapkan](../../README.md#expected-output).

Untuk membuat ulang transkrip HTTP di `../../transcripts`, jalankan:

```powershell
python -W error demo.py --write-transcripts
```

Sebuah pengujian membandingkan transkrip yang tersimpan dengan keluaran baru, jadi buat ulang transkrip tersebut
setiap kali Anda mengubah fixture.

## Verifikasi

```powershell
python -W error -m pytest -q
```

Atau, tanpa pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Harapkan 33 pengujian berhasil. Pengujian ini tidak memerlukan jaringan: satu pengujian menonaktifkan soket dan
menjalankan semua skenario. Setiap pengujian diakhiri dengan audit yang memeriksa setiap token yang diterbitkan atau
diterima berdasarkan batas yang diambil dari konfigurasi, sehingga alur yang memperluas
akses akan membuat pengujian yang menjalankannya gagal. Lihat
[Verifikasi perilaku](../../README.md#verify-the-behavior) untuk melihat pengujian yang dipetakan
ke setiap kriteria.

## Isi direktori ini

| File | Fungsinya |
| --- | --- |
| `idp.py` | IdP enterprise. Mengautentikasi pengguna, lalu menukar token ID dengan ID-JAG (RFC 8693) berdasarkan kebijakan grup. |
| `authorization_server.py` | Server otorisasi MCP dengan issuer yang memiliki path. Mendukung `authorization_code` dengan PKCE, `refresh_token`, `client_credentials`, dan grant pembawa JWT untuk ID-JAG. Menolak token refresh kecuali dikonfigurasi. |
| `resource_server.py` | Lapisan HTTP server MCP. Memeriksa `typ`, `iss`, `aud`, cakupan, dan `Mcp-Method` serta `Mcp-Name` header, dan menyajikan metadata sumber daya yang dilindungi. |
| `discovery.py` | Membangun URL metadata dengan urutan SEP-2351 dan memeriksa metadata `issuer`. |
| `client.py` | Tiga klien: delegasi pengguna, layanan, dan agen EMA. Juga pemeriksaan RFC 9207, negosiasi ekstensi, fallback, dan kredensial yang dikaitkan dengan issuer. |
| `world.py` | Menghubungkan semua pihak ke dalam satu lingkungan dalam memori, mengarahkan permintaan berdasarkan host dan path, serta menolak host mana pun yang bukan miliknya. |
| `tokens.py` | Helper penandatanganan dan verifikasi JWT khusus untuk pengajaran. |
| `wire.py` | Tipe permintaan dan respons berbentuk HTTP sederhana. |
| `asgi.py` | Adapter ASGI agar penyedia OAuth MCP SDK dapat memanggil fixture di dalam proses. |
| `demo.py` | Menjalankan skenario, mencetak laporan, dan merender transkrip. |
| `test_enterprise_auth.py` | Pengujian. |

## Coba pengaturan fixture lain

`world.build_world()` menerima argumen kata kunci yang mengubah satu hal pada satu waktu.
Misalnya, nonaktifkan profil ID-JAG di metadata server otorisasi
dan berikan klien cadangan kepada agen EMA. Dari direktori ini:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Keluaran yang diharapkan:

```text
200 ['fallback:authorization_code']
```

Tanpa `fallback=`, agen akan memunculkan `ExtensionUnavailable` sebelum mengirim
permintaan token apa pun. Baca `build_world` di `world.py` untuk pengaturan lainnya, seperti
seperti `metadata_location`, `issue_refresh_tokens`, `include_iss`dan
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->