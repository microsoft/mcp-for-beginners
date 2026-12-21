# Klien Python MCP

Pelajaran ini ditujukan kepada [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Jalankan klien yang memulakan dan berkomunikasi dengan pelayan MCP setempat.

## Perkara yang akan anda pelajari

Temui keupayaan pelayan, baca sumber dan panggil alat.

## Prasyarat

Gunakan CPython **3.13.17** dan **mcp==2.3.0**.

## Sediakan dan jalankan

Dari direktori ini:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Pada macOS atau Linux, aktifkan dengan `source .venv/bin/activate`.
Klien melancarkan `server.py` melalui stdio dengan `sys.executable`, menemui
pelayan, menyenaraikan alat dan sumber, membaca `greeting://World`, dan memanggil
`add(1, 7)`. Hasil alat ialah `{"result": 8}`.
Stdio bermaksud proses bertukar-tukar mesej melalui input dan output standard;
`sys.executable` mengenal pasti penterjemah Python yang menjalankan klien.

## Perkara yang anda pelajari

`Client(..., mode="2026-07-28")` menghalang sandaran automatik kepada satu
jabat tangan legasi (pertukaran rundingan protokol awal). Mod Pinned menyimpan cache bagi satu
hasil penemuan sintetik: nilai yang dijana
secara setempat dan bukannya diterima daripada pelayan. Hasilnya,
`session.discover()` boleh memulangkan hasil tanpa menghubungi pelayan. Klien
menggunakan secara eksplisit `send_discover("2026-07-28")`mengesahkan `DiscoverResult`dan
menggunakan hasil yang dipulangkan untuk permintaan seterusnya.
Objek hasil bertip mendedahkan `.tools`, `.resources`dan `.resource_templates`;
ia bukan sekadar senarai biasa.

Dari direktori akar repositori, jalankan
[ujian Python yang dikongsi](../../../tests/python/README.md).
Ujian ini juga menjalankan klien dari direktori kerja yang berbeza.

Untuk latihan pilihan carian kod setempat, lihat
[carian kod melalui stdio](./code-lookup/README.md). Ia meneroka perbezaan
antara memilih folder, kebenaran proses dan pendedahan data model.

Corak sumber: [pengangkutan klien SDK rasmi](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Penyelesaian masalah

Jika klien tidak dapat mengimport `mcp`, aktifkan persekitaran tempat anda memasang
keperluan. Jika pengesanan gagal, semak output ralat dan sahkan bahawa
fail klien dan pelayan berada dalam direktori penyelesaian ini.

## Semak pemahaman anda

Mengapa klien ini menghantar permintaan penemuan secara eksplisit? Mod dipinkan sahaja boleh
memulangkan hasil sintetik yang tersimpan dalam cache dan bukannya menghubungi pelayan.

## Ringkasan

Klien memulakan pelayan, menemui keupayaannya dan memanggil alat.

## Apa seterusnya

Teruskan dengan [pelajaran klien LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->