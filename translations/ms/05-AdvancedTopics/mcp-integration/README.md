# Mengintegrasikan MCP dengan perkhidmatan AI perusahaan

Pelajaran ini menyasarkan [spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, dan
`azure-ai-ml` **1.35.2**, yang dipinkan dalam [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
sebelum kembali kepada pelajaran ini. Untuk persekitaran ujian setempat, ikuti
[persediaan modul](../README.md#run-and-validate).
Kawalan akses berasaskan peranan (RBAC) memberikan kebenaran melalui peranan yang ditetapkan.
Microsoft Foundry menyediakan perkhidmatan untuk membina aplikasi AI. Azure
Pembelajaran Mesin (Azure ML) menyediakan perkhidmatan untuk mengurus tugas dan model ML.

## Objektif pembelajaran

- Panggil model Azure OpenAI/Foundry yang dikonfigurasikan daripada alat MCP.
- Sambungkan ejen Microsoft Foundry kepada alat melalui klien MCP rasmi.
- Serahkan saluran paip Azure ML yang dikonfigurasikan oleh operator dan dedahkan metadata model.
- Pastikan kelayakan awan dan pemilihan sumber tidak termasuk dalam input yang dikawal model.

## Pilih contoh

Fail sumber ini menggunakan SDK semasa. Ujiannya menggunakan penyedia olokan dan
klien MCP rasmi:

| Integrasi | Sumber | Sempadan |
| --- | --- | --- |
| Penjanaan model langsung | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Alat MCP memanggil penggunaan Responses API yang dikonfigurasikan |
| Orkestrasi ejen Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Hos memetakan panggilan fungsi yang diluluskan kepada MCP moden |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Pelayan setempat mendedahkan tugas yang telah disemak dan versi model berdaftar yang tepat |

MCP mengangkut permintaan, skema dan hasil. Inferens model, keadaan
perbualan ejen dan pengkomputeran ML kekal sebagai perkhidmatan di luar protokol.
Penemuan mahupun anotasi alat tidak memberikan kebenaran untuk menggunakannya.

## Persediaan model dan ejen langsung

Ikuti [penjanaan penyedia langsung](../mcp-sampling/README.md) untuk
titik akhir yang serasi dengan OpenAI dan [integrasi Foundry](../mcp-foundry-agent-integration/README.md)
untuk titik akhir projek. Gunakan nama penggunaan sebenar daripada sumber anda,
bukan nama model yang disalin daripada tutorial. Jenis titik akhir tidak boleh saling menggantikan.

`DefaultAzureCredential` menggunakan identiti pembangunan anda yang dibenarkan atau identiti terurus bagi
penggunaan. Berikan hanya peranan yang diperlukan oleh setiap perkhidmatan.
Token pembawa perkhidmatan model bukan token akses MCP; jangan hantarkannya
kepada sumber lain.

## Konfigurasi Azure ML

Contoh ML tidak menerima langganan, model, laluan sistem fail
atau tugas boleh laku sewenang-wenangnya dalam argumen alatnya. Operator menetapkan:

| Pemboleh ubah | Nilai |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Langganan yang mengandungi ruang kerja |
| `AZURE_RESOURCE_GROUP` | Kumpulan sumber ruang kerja |
| `AZURE_ML_WORKSPACE` | Ruang kerja sedia ada |
| `AZURE_ML_JOB_FILE` | Laluan mutlak ke tugas yang telah disemak/YAML saluran paip |
| `AZURE_ML_MODEL_NAME` | Nama model berdaftar sedia ada |
| `AZURE_ML_MODEL_VERSION` | Versi model berdaftar yang tepat |

Daripada `05-AdvancedTopics`, dengan keperluan yang dipinkan telah dipasang dan identiti yang
dibenarkan:

```powershell
python samples\ml_server.py
```

Konfigurasikan hos MCP anda untuk melancarkan arahan stdio itu. `model_metadata` membaca
identiti dan versi model yang dikonfigurasikan. `submit_pipeline` memanggil
`MLClient.jobs.create_or_update` dengan tugas yang dimuatkan oleh `load_job`; alat itu
memulangkan nama, ID dan status penyerahan, bukannya mendakwa tugas telah selesai.
YAML yang telah disemak mesti merujuk kepada pengkomputeran, persekitaran dan input yang dibenarkan.

**Penyerahan saluran paip ialah kesan sampingan dan boleh dikenakan caj.** Wajibkan kelulusan hos
dan RBAC Azure sebelum pelaksanaan. Anotasi yang memusnahkan dan/tidak idempoten
ialah petunjuk, bukan mekanisme penguatkuasaan. Jangan dedahkan proses setempat ini
sebagai perkhidmatan jauh tanpa pengesahan atau cuba semula secara automatik bagi penyerahan yang
tidak pasti. Penggunaan titik akhir model dalam talian yang baharu sengaja dijadikan
tugas operator, bukannya kesan sampingan yang tersembunyi dalam penemuan model.

## Pengesahan dan latihan

```powershell
python -m pytest tests\test_providers.py -q
```

Ujian menggunakan jenis model SDK semasa dan olokan untuk operasi awan/berbayar.
Ujian tersebut tidak menjalankan penjanaan Foundry langsung, penciptaan ejen, penyerahan
Azure ML, akses model atau penggunaan. Uji perkara ini dengan kelayakan dan
sumber yang telah disediakan; tingkah laku olokan bukan bukti kebenaran langsung atau
ketersediaan model.

Pilih satu integrasi dan lukiskan sempadan identiti, persetujuan, pengekalan data dan
kosnya. Uji kegagalan penyedia dan operasi yang dinafikan sebelum menjalankan
latihan langsung. Simpan ID tugas yang dipulangkan supaya operator boleh memeriksa atau
membatalkan tugas tanpa menghantarnya sekali lagi.

## Semakan dan rumusan

Jika `submit_pipeline` memulangkan ID tugas, adakah latihan telah selesai? Tidak. ID itu
mengesahkan penyerahan, bukan penyelesaian; periksa status tugas secara berasingan. Hos
mesti meluluskan kesan sampingan itu, dan kelayakan awan kekal berasingan daripada
pengesahan MCP.

## Rujukan

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Panggilan fungsi Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Sokongan Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Langkah seterusnya

**Sebelumnya:** [Kajian kes Modul 09](../../09-CaseStudy/README.md) ·
**Seterusnya:** [kandungan multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->