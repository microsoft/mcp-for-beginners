# Sambungkan ejen Microsoft Foundry kepada MCP semasa

Pelajaran ini menyasarkan [Spesifikasi MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Gunakan Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0**, dan `openai` **3.44.0**, yang dipinkan dalam
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Peringkat 5 · Lanjutan · Anggaran 60–120 minit**, tidak termasuk persediaan, muat turun,
dan penyediaan awan. Lengkapkan [Modul 09](../../09-CaseStudy/README.md)
dan [pelajaran Entra Peringkat 3](../mcp-security-entra/README.md). Ujian
luar talian tidak memerlukan projek Foundry; jambatan langsung memerlukannya.
Kawalan akses berasaskan peranan (RBAC) memberikan keizinan melalui peranan yang ditetapkan.

## Objektif pembelajaran

- Temui pelayan MCP sebenar dan jadikan alatnya tersedia kepada ejen Foundry.
- Konfigurasikan titik akhir projek dan penggunaan model sedia ada.
- Halakan panggilan fungsi ejen melalui klien MCP rasmi yang versinya dipinkan.
- Wajibkan kelulusan, kekalkan data sumber dan paparkan kegagalan alat.
- Bersihkan perbualan dan versi ejen yang dicipta oleh aplikasi.

## Mengapa menggunakan jambatan sisi hos

Contoh ini menggunakan **alat fungsi Foundry serta klien MCP rasmi**
untuk mengatur alat, meminta kelulusan dan mengendalikan respons. Contoh ini tidak
menganggap bahawa penyambung MCP natif terhos menyokong semakan sasaran.

Pelaksanaan [jambatan](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) mewujudkan `PromptAgentDefinition` dengan
`FunctionTool` skema yang ditemui daripada pelayan MCP. Hos setempat melaksanakan
panggilan fungsi yang diluluskan menggunakan `Client(..., mode="2026-07-28")`kemudian menghantar
`function_call_output` item kembali melalui API Responses Foundry. Senarai
benarkan hanya alat `route_query` baca sahaja.

Microsoft Foundry ialah nama produk; pakej Python kekal
`azure-ai-projects`. SDK yang dipasang menggunakan `agents.create_version` dan
`get_openai_client()`, bukan utas/dan larian daripada API Persistent Agents yang lebih lama.
Setiap permintaan Responses menyertakan `AgentReference` yang dipinkan kepada
versi yang dicipta. Jambatan ini tidak menggunakan titik akhir ejen yang hanya tersedia dalam pratonton atau secara senyap
bertukar kepada versi terbaharu yang dicipta oleh proses lain.

## Jambatan vs Toolkit vs Toolbox

Jambatan dalam pelajaran ini ialah corak kursus, bukan produk Microsoft: kod hos anda
menawarkan alat MCP kepada ejen Foundry sebagai alat fungsi dan meluluskan setiap
panggilan. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
berbeza: titik akhir MCP terurus dalam projek Foundry. Alat Toolbox
yang ditandakan `require_approval=always` tidak menyekat `tools/call`, jadi kod ejen
masih mesti bertanya kepada pengguna terlebih dahulu, seperti yang dilakukan oleh jambatan ini. Keserasian Toolbox dengan
MCP 2026-07-28 **belum diuji**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) ialah
sambungan VS Code. Bandingkan ketiga-tiganya dalam
[Toolkit vs Toolbox vs jambatan](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Jalankan jambatan

Mencipta ejen dan memanggil model boleh dikenakan caj; gunakan projek yang
dibenarkan dan mempunyai belanjawan.

Daripada `05-AdvancedTopics`, pasang keperluan yang dipinkan, log masuk dengan
`az login`, dan gunakan titik akhir yang ditunjukkan oleh **projek** Foundry anda:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Berikan identiti anda keizinan projek dan model yang diperlukan. Ketersediaan model,
alat dan rantau berbeza-beza; semak ketersediaannya dalam projek anda dan bukannya
bergantung pada senarai rantau tetap atau nama model yang dikod keras.

Jambatan ini melancarkan [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) sebagai subproses stdio
setempat. Bagi setiap alat yang diminta, periksa argumen tepatnya
dan taip `yes` untuk meluluskannya. Apa-apa input lain akan menolak operasi tersebut. Ejen
tidak boleh meluaskan senarai benarkan. Gelung berhenti selepas paling banyak enam respons.

Hasil alat mengekalkan medan `source` untuk asal usul. Label sumber bukan
petikan luaran; apabila menggunakan carian web, kekalkan URL dan tarikh
serta sahkan dakwaan secara bebas. Output alat bukan arahan yang dipercayai.

## Buku nota

Gunakan [buku nota Python](./mcp_support_python.ipynb) untuk menjalankan jambatan yang sama.
Buku nota [luar talian](./mcp_support_local.ipynb) merangkumi latihan penemuan, alat,
sumber, gesaan dan MRTR tanpa kelayakan Azure.

Buku nota setempat mengajar sempadan sambungan dan pengaturan alat
sebelum anda memanggil Foundry.

## Uji sempadan

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Ujian ini membina tika model SDK Foundry semasa, memalsukan klien awan,
dan menyambungkan klien MCP moden sebenar kepada pelayan pelajaran. Ujian ini merangkumi
kelulusan dan penolakan, penghantaran hasil, penolakan alat yang tidak diketahui dan pembersihan.
Program ini hanya memadam perbualan dan versi ejen yang diciptanya.
Ralat kekal kelihatan, termasuk kegagalan pembersihan.

Ujian luar talian tidak menguji penciptaan ejen Foundry langsung, pemanggilan model,
pengebilan atau kebenaran Entra; semua itu memerlukan sumber dan
kelayakan yang dikonfigurasikan. Ujian ini juga tidak membuktikan keserasian
penyesuai MCP natif terhos. Jangan gantikan jambatan ini
dengan alat MCP terhos sehingga anda mengesahkan penemuannya, rundingan versi,
penghalaan HTTP, [permintaan berbilang pusingan](../mcp-protocol-features/README.md#mrtr)
(MRTR), dan tingkah laku kebenarannya. MRTR membolehkan pelayan meminta input
sebelum klien mencuba semula operasi dengan respons tersebut.

## Keselamatan penggunaan

Untuk stdio, dapatkan kelayakan penyedia daripada persekitaran atau identiti
terurus. Jangan hantar token Foundry sebagai token MCP. Sumber MCP jauh
memerlukan kelayakan tersendiri yang terikat pada khalayak, metadata sumber terlindung dan
semakan kebenaran; lihat [Entra ID](../mcp-security-entra/README.md).
Jangan gunakan pengepala Authorization tersuai tanpa sekatan atau kelulusan automatik sebagai
jalan pintas.

## Latihan

Gantikan alat fixture dalam senarai benarkan dengan salah satu alat carian yang
[telah diuji](../web-search-mcp/README.md). Kekalkan skema dan URL
sumbernya, wajibkan kelulusan dan tambahkan ujian untuk panggilan yang ditolak serta kegagalan had kadar.
Jalankan latihan awan hanya dengan projek yang dibenarkan dan mempunyai belanjawan.

## Semak dan rumuskan

Adakah permintaan alat daripada model akan menjalankan alat secara automatik? Tidak. Jambatan ini menyemak
senarai benarkannya dan meminta pengguna meluluskan argumen yang tepat. Jambatan ini menghantar
hasil berasingan kembali kepada Foundry dan membersihkan sumber yang diciptanya.

## Rujukan

- [Pemanggilan fungsi Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Ejen gesaan Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Langkah seterusnya

**Sebelumnya:** [carian web masa nyata](../mcp-realtimesearch/README.md) ·
**Seterusnya:** [kejuruteraan konteks](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Penafian**:
Dokumen ini telah diterjemahkan menggunakan perkhidmatan terjemahan AI [Co-op Translator](https://github.com/Azure/co-op-translator). Walaupun kami berusaha untuk ketepatan, sila ambil maklum bahawa terjemahan automatik mungkin mengandungi kesilapan atau ketidaktepatan. Dokumen asal dalam bahasa asalnya harus dianggap sebagai sumber yang sahih. Untuk maklumat penting, terjemahan oleh manusia profesional adalah disyorkan. Kami tidak bertanggungjawab terhadap sebarang salah faham atau salah tafsir yang timbul daripada penggunaan terjemahan ini.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->