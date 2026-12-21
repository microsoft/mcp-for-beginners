# Integrasikan MCP dengan layanan AI perusahaan

Pelajaran ini menargetkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, dan
`azure-ai-ml` **1.35.2**, yang dipatok di [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Tahap 5 · Lanjutan · Perkiraan 60–120 menit**, tidak termasuk penyiapan, unduhan,
dan penyediaan cloud. Selesaikan [Modul 09](../../09-CaseStudy/README.md)
sebelum kembali ke pelajaran ini. Untuk lingkungan pengujian lokal, ikuti
[penyiapan modul](../README.md#run-and-validate).
Kontrol akses berbasis peran (RBAC) memberikan izin melalui peran yang ditetapkan.
Microsoft Foundry menyediakan layanan untuk membangun aplikasi AI. Azure
Machine Learning (Azure ML) menyediakan layanan untuk mengelola tugas dan model ML.

## Tujuan pembelajaran

- Panggil model Azure OpenAI Foundry/yang dikonfigurasi dari alat MCP.
- Hubungkan agen Microsoft Foundry ke alat melalui klien MCP resmi.
- Kirim pipeline Azure ML yang dikonfigurasi operator dan tampilkan metadata model.
- Jauhkan kredensial cloud dan pemilihan sumber daya dari input yang dikendalikan model.

## Pilih contoh

Berkas sumber ini menggunakan SDK terkini. Pengujiannya menggunakan penyedia tiruan dan
klien MCP resmi:

| Integrasi | Sumber | Batasan |
| --- | --- | --- |
| Generasi model langsung | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Alat MCP memanggil deployment Responses API yang dikonfigurasi |
| Orkestrasi agen Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Host memetakan panggilan fungsi yang disetujui ke MCP modern |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Server lokal menampilkan tugas yang telah ditinjau dan versi model terdaftar yang persis |

MCP mengangkut permintaan, skema, dan hasil. Inferensi model, status
percakapan agen, dan komputasi ML tetap menjadi layanan di luar protokol.
Baik penemuan maupun anotasi alat tidak memberikan izin untuk menggunakannya.

## Penyiapan model dan agen langsung

Ikuti panduan [generasi penyedia langsung](../mcp-sampling/README.md) untuk
titik akhir yang kompatibel dengan OpenAI dan [integrasi Foundry](../mcp-foundry-agent-integration/README.md)
untuk titik akhir proyek. Gunakan nama deployment sebenarnya dari sumber daya Anda,
bukan nama model yang disalin dari tutorial. Jenis titik akhir tidak dapat dipertukarkan.

`DefaultAzureCredential` menggunakan identitas pengembangan Anda yang berwenang atau identitas terkelola
milik deployment. Berikan hanya peran yang diperlukan oleh tiap layanan.
Token bearer layanan model bukan token akses MCP; jangan teruskan token itu
ke sumber daya lain.

## Konfigurasi Azure ML

Contoh ML tidak menerima langganan, model, jalur sistem berkas,
atau tugas yang dapat dijalankan secara sembarang dalam argumen alatnya. Operator menetapkan:

| Variabel | Nilai |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Langganan yang berisi ruang kerja |
| `AZURE_RESOURCE_GROUP` | Grup sumber daya ruang kerja |
| `AZURE_ML_WORKSPACE` | Ruang kerja yang sudah ada |
| `AZURE_ML_JOB_FILE` | Jalur absolut ke tugas yang telah ditinjau/YAML pipeline |
| `AZURE_ML_MODEL_NAME` | Nama model terdaftar yang sudah ada |
| `AZURE_ML_MODEL_VERSION` | Versi persis model terdaftar |

Dari `05-AdvancedTopics`, dengan dependensi yang dipatok sudah terpasang dan identitas yang
berwenang:

```powershell
python samples\ml_server.py
```

Konfigurasikan host MCP Anda untuk menjalankan perintah stdio tersebut. `model_metadata` membaca
identitas dan versi model yang dikonfigurasi. `submit_pipeline` memanggil
`MLClient.jobs.create_or_update` dengan tugas yang dimuat oleh `load_job`; alat tersebut
mengembalikan nama, ID, dan status pengiriman, bukan menyatakan bahwa tugas telah selesai.
YAML yang telah ditinjau harus merujuk pada komputasi, lingkungan, dan input yang berwenang.

**Pengiriman pipeline adalah efek samping dan dapat menimbulkan biaya.** Wajibkan persetujuan host
dan RBAC Azure sebelum eksekusi. Anotasi yang bersifat merusak dan/tidak idempoten
hanyalah petunjuk, bukan mekanisme penegakan. Jangan tampilkan proses lokal ini
sebagai layanan jarak jauh tanpa autentikasi atau otomatis mencoba ulang pengiriman yang
statusnya tidak pasti. Deployment titik akhir model online baru sengaja dijadikan
tugas operator, bukan efek samping tersembunyi di dalam penemuan model.

## Validasi dan latihan

```powershell
python -m pytest tests\test_providers.py -q
```

Pengujian menggunakan jenis model SDK terkini dan tiruan untuk operasi cloud/berbayar.
Pengujian tidak menjalankan generasi Foundry langsung, pembuatan agen, pengiriman
Azure ML, akses model, atau deployment. Uji hal-hal tersebut dengan kredensial dan
sumber daya yang telah disediakan; perilaku tiruan bukan bukti izin langsung atau
ketersediaan model.

Pilih satu integrasi dan petakan batas identitas, persetujuan, retensi data, dan
biayanya. Uji kegagalan penyedia dan operasi yang ditolak sebelum menjalankan
latihan langsung. Simpan ID tugas yang dikembalikan agar operator dapat memeriksa atau
membatalkan pekerjaan tanpa mengirimkannya lagi.

## Pemeriksaan dan rangkuman

Jika `submit_pipeline` mengembalikan ID tugas, apakah pelatihan sudah selesai? Tidak. ID tersebut
mengonfirmasi pengiriman, bukan penyelesaian; periksa status tugas secara terpisah. Host
harus menyetujui efek samping tersebut, dan kredensial cloud tetap terpisah dari
otorisasi MCP.

## Referensi

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Pemanggilan fungsi Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Dukungan Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Berikutnya

**Sebelumnya:** [Studi kasus Modul 09](../../09-CaseStudy/README.md) ·
**Berikutnya:** [konten multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan layanan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Meskipun kami berupaya untuk mencapai akurasi, harap diketahui bahwa terjemahan otomatis mungkin mengandung kesalahan atau ketidakakuratan. Dokumen asli dalam bahasa aslinya harus dianggap sebagai sumber yang sah. Untuk informasi penting, disarankan menggunakan terjemahan profesional oleh manusia. Kami tidak bertanggung jawab atas kesalahpahaman atau penafsiran yang keliru yang timbul dari penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->