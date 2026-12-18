# Paghahanda ng kapaligiran

Nilalayon ng araling ito ang [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Gamitin ang CPython **3.13.17**, **mcp 2.3.0**, at opsyonal na Inspector **2.18.0**.
Ang [pagsasaayos ng solusyon](../solution/README.md) ang opisyal na runbook para sa pagpapatakbo.
Maglaan ng 45–90 minuto para sa lab, hindi kasama ang mga download at provisioning ng cloud.
Basahin muna ang [seguridad](../02-Security/README.md) at ihanda ang Python, Git, at isang
editor. Opsyonal ang database at Azure para sa offline na pagsasanay.

## Mga layunin sa pagkatuto

- Mag-install at mag-configure ng mga tool para sa development.
- I-provision ang mga resource ng Azure na kailangan para sa mga opsyonal na pagsasanay ng provider.
- I-set up ang PostgreSQL at mga opsyonal na container.
- Tiyakin ang pagkakakonekta bago gamitin ang MCP.
- Lutasin ang mga problema sa configuration at mga pagkabigo sa dependency.
- Unawain ang istruktura ng file at workflow ng development.

## Magsimula nang offline

I-install ang sinusuportahang release ng CPython mula sa
[mga download ng Python](https://www.python.org/downloads/release/python-31317/).
Gumamit ng Git at editor. Mula sa root ng repository sa PowerShell:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Tiyaking ipinapakita ng interpreter ang `3.13.17`. Gumagamit ang offline suite ng mga dependency na para lamang sa pagsubok at ng aktuwal na MCP SDK. Hindi nito kailangan ng mga kredensyal sa database o
mga/cloud
. Inaasahang lalaktawan ang isang live na RLS test kapag walang
`TEST_DATABASE_URL`; hindi ito nangangahulugang pumasa ang RLS.

Sa/macOS o Linux, gamitin ang parehong mga command at `.venv/bin/python` sa halip na ang
path ng executable sa Windows at syntax ng environment variable para sa direktoryo ng iyong shell./Huwag i-disable ang pag-verify ng certificate para ayusin ang pag-download ng package.
Huwag i-disable ang pag-verify ng certificate para ayusin ang pag-download ng package.

## Mag-configure ng aktuwal na database

Gumamit ng **nakalaang pansamantalang** PostgreSQL database na may naka-install na pgvector.
Nag-iiba-iba ang availability ng mga bersyon ng PostgreSQL at pgvector ayon sa provider at
pag-install. Gamitin ang
[lab para sa database](../04-Database/README.md) upang gawin ang schema, punan ito ng paunang data, at
gumawa ng login na may limitadong pahintulot. Pinoprotektahan ng Transport Layer Security (TLS) ang trapiko sa network
sa pagitan ng app at serbisyo ng database.

Kopyahin ang `.env.example` papunta sa `.env` bilang sanggunian para sa sarili mong configuration. Hindi awtomatikong nilo-load ng Python
ang file na ito. Magbigay ng mga value sa pamamagitan ng shell o
mekanismo ng secret ng/iyong host. `.env` Hindi isinasama ng Git ang file na ito at hindi rin ito isinasama sa
konteksto ng container build. Ang environment variable ay isang pinangalanang value na ibinibigay sa isang proseso; ang data source name
(pangalan ng pinagmumulan ng data) (DSN) ay isang connection string na tumutukoy sa
database at login.

Itakda ang `DATABASE_URL` sa DSN ng limitadong runtime login, at itakda ang
`ALLOWED_STORES=seattle` sa pinagkakatiwalaang configuration ng proseso. Huwag ilagay ang mga password
sa history ng command o sa sinusubaybayang file. Sa VS Code, gamitin ang configuration na may prompt sa
lab [09](../09-VS-Code/README.md).

## Idagdag lang ang Microsoft Foundry kung kailangan

Hindi kailangan ng mga tool para sa kalusugan ng sales/schema/ang deployment ng embedding. Kailangan ito ng paghahanap at
pag-ingest. Gamitin ang aprubadong proseso ng provisioning ng inyong organisasyon:

1. Piliin ang nilalayong Azure subscription, rehiyon, resource group, at badyet.
1. Mag-provision ng Azure OpenAI resource sa Microsoft Foundry at mag-deploy ng
   embedding model na sumusuporta sa 1536 dimensyong hinihingi ng sample.
1. Bigyan ang runtime/identity para sa ingestion ng pinakamababang kinakailangang pahintulot, gaya ng
   `Cognitive Services OpenAI User`, na limitado sa resource na iyon.
1. Itakda ang `AZURE_OPENAI_ENDPOINT` sa endpoint ng resource at
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` sa **pangalan ng deployment mo**.
1. Mag-sign in nang lokal gamit ang aprubadong Azure CLI identity mo, o gumamit ng managed
   identity sa aprubadong kapaligiran ng Azure.

Hindi URL ng Foundry project ang endpoint ng resource. Huwag hulaan ang pangalan
ng deployment ng model, availability, limitasyon ng token, o gastos batay sa isang halimbawa.
Sundin ang [kasalukuyang gabay para sa embeddings](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Opsyonal na pagsasanay ang provisioning ng cloud at mga tawag na may bayad; hindi bahagi ang mga ito ng
default na test command.

## Opsyonal na workflow ng container

Gamitin ang [ibinigay na Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) bilang lokal na pagsasanay sa pag-package gamit ang stdio. Basahin ang
mga limitasyon sa deployment [bago ito patakbuhin. Hindi kailangan para sa offline na paraan ang pag-install ng Docker, pagpapagana ng virtualization, o pag-deploy ng](../10-Deployment/README.md)
imprastraktura sa cloud.
Hindi kailangan para sa offline na paraan ang pag-install ng Docker, pagpapagana ng virtualization, o pag-deploy ng imprastraktura sa cloud.

## Mag-troubleshoot nang paisa-isang layer

| Sintomas | Suriin |
| --- | --- |
| Error sa pag-import ng SDK | Tiyakin ang napiling interpreter at `mcp==2.3.0` ang nasa kapaligirang iyon. |
| Kulang na environment variable | Magbigay ng pinagkakatiwalaang `DATABASE_URL` at `ALLOWED_STORES`; huwag magdagdag ng mga default na maluwag ang pahintulot. |
| Hindi makakonekta sa database | Hiwa-hiwalay na tiyakin ang password, TLS, ruta ng network, pagiging miyembro ng role, schema, at pag-install ng pgvector. |
| Walang laman ang ulat | Tiyakin ang synthetic seed data, mga petsa, at awtorisadong store. Huwag i-disable ang RLS. |
| 401 mula sa provider/403 | Tiyakin ang hiwalay na audience ng provider token at ang role ng identity na nakatali sa resource. |
| 404 mula sa provider | Tiyakin ang endpoint ng resource at ang aktuwal na pangalan ng deployment. |
| Error sa dimensyon ng vector | Itugma ang schema, ingestion, mga query vector, at configuration ng deployment. Muling mag-ingest pagkatapos magpalit ng model. |
| Gumagamit ang host ng lumang protocol | I-update ang host o gamitin ang opisyal na client; huwag ibalik ang sample na ito sa handshake. |

## Pagsasanay

Patakbuhin ang offline na paraan sa bagong virtual environment. Itala ang interpreter,
bersyon ng SDK, resulta ng command, at mga tahasang nilaktawang pagsubok. Pagkatapos, magpasya kung
magpo-provision ng mga panlabas na serbisyo; ihiwalay ang mga resultang iyon sa ebidensyang nakuha offline.

Suriin ang resulta mo: dapat matapos ang pytest nang walang pagkabigo. Kung wala ang
`TEST_DATABASE_URL`, nilalaktawan ang live na database test; hindi patunay ang paglaktaw na iyon
na gumagana ang isolation ng PostgreSQL.

## Ang mga natutuhan mo

Nagsisimula ang mahusay na setup sa isang lokal na pagsusuring madaling ulitin, hindi sa pag-deploy sa cloud.
[Nakaraan: seguridad](../02-Security/README.md) |
[Susunod: disenyo ng database](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->