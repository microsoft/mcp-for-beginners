# Integracija MCP-a s poslovnim AI uslugama

Ova je lekcija namijenjena [Specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, i
`azure-ai-ml` **1.35.2**, fiksiranom u [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5. faza · Napredno · Procijenjeno trajanje 60–120 minuta**, ne uključujući postavljanje, preuzimanja
i dodjelu resursa u oblaku. Dovršite [Modul 09](../../09-CaseStudy/README.md)
prije povratka na ovu lekciju. Za lokalno testno okruženje slijedite upute za
[postavljanje modula](../README.md#run-and-validate).
Kontrola pristupa temeljena na ulogama (RBAC) dodjeljuje dopuštenja putem dodijeljenih uloga.
Microsoft Foundry pruža usluge za izradu AI aplikacija. Azure
Machine Learning (Azure ML) pruža usluge za upravljanje ML zadacima i modelima.

## Ciljevi učenja

- Pozvati konfigurirani model Azure OpenAI/Foundry iz alata MCP.
- Povezati agenta Microsoft Foundryja s alatima putem službenog klijenta MCP.
- Poslati cjevovod Azure ML konfiguriranog od strane operatera i izložiti metapodatke modela.
- Zadržati vjerodajnice u oblaku i odabir resursa izvan unosa kojim upravlja model.

## Odaberite primjer

Ove izvorne datoteke upotrebljavaju aktualne SDK-ove. Njihovi testovi koriste lažne pružatelje i
službene klijente MCP-a:

| Integracija | Izvor | Granica |
| --- | --- | --- |
| Izravno generiranje modela | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Alat MCP poziva konfiguriranu implementaciju Responses API-ja |
| Orkestracija agenta Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Domaćin mapira odobrene pozive funkcija na moderni MCP |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Lokalni poslužitelj izlaže pregledani zadatak i točnu registriranu verziju modela |

MCP prenosi zahtjeve, sheme i rezultate. Zaključivanje modela, stanje razgovora agenta
i ML računalni resursi ostaju usluge izvan protokola.
Ni otkrivanje ni napomena o alatu ne daju dopuštenje za njihovu upotrebu.

## Izravno postavljanje modela i agenta

Slijedite upute za [generiranje putem izravnog pružatelja](../mcp-sampling/README.md) za
krajnju točku kompatibilnu s OpenAI-jem i [integraciju s Foundryjem](../mcp-foundry-agent-integration/README.md)
za krajnju točku projekta. Upotrijebite stvarni naziv implementacije iz svog resursa,
a ne naziv modela preuzet iz vodiča. Vrste krajnjih točaka nisu međusobno zamjenjive.

`DefaultAzureCredential` upotrebljava vaš ovlašteni razvojni identitet ili
upravljani identitet implementacije. Dodijelite samo uloge koje su potrebne svakoj usluzi.
Token nositelja usluge modela nije pristupni token MCP-a; nemojte ga prosljeđivati
drugom resursu.

## Konfiguracija Azure ML-a

Primjer ML-a ne prihvaća proizvoljnu pretplatu, model, putanju datotečnog sustava
ni izvršnu datoteku zadatka kao argumente alata. Operater postavlja:

| Varijabla | Vrijednost |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Pretplata koja sadrži radni prostor |
| `AZURE_RESOURCE_GROUP` | Grupa resursa radnog prostora |
| `AZURE_ML_WORKSPACE` | Postojeći radni prostor |
| `AZURE_ML_JOB_FILE` | Apsolutna putanja do pregledanog zadatka/YAML cjevovoda |
| `AZURE_ML_MODEL_NAME` | Naziv postojećeg registriranog modela |
| `AZURE_ML_MODEL_VERSION` | Točna verzija registriranog modela |

Iz `05-AdvancedTopics`, s instaliranim fiksiranim zahtjevima i
ovlaštenim identitetom:

```powershell
python samples\ml_server.py
```

Konfigurirajte domaćina MCP-a tako da pokrene tu naredbu stdio. `model_metadata` čita
identitet i verziju konfiguriranog modela. `submit_pipeline` poziva
`MLClient.jobs.create_or_update` s učitanim zadatkom iz `load_job`; alat
vraća naziv, ID i status slanja, a ne tvrdi da je zadatak dovršen.
Pregledani YAML mora upućivati na ovlaštene računalne resurse, okruženja i unose.

**Slanje cjevovoda ima nuspojave i može uzrokovati troškove.** Prije izvršavanja zahtijevajte odobrenje domaćina
i RBAC za Azure. Destruktivne/neidempotentne
napomene služe kao smjernice, a ne kao mehanizam provedbe. Nemojte izlagati ovaj lokalni
proces kao udaljenu uslugu bez provjere autentičnosti niti automatski ponavljati
slanje čiji je ishod neizvjestan. Uvođenje nove krajnje točke mrežnog modela
namjerno je zadatak operatera, a ne nuspojava skrivena u otkrivanju modela.

## Provjera i vježba

```powershell
python -m pytest tests\test_providers.py -q
```

Testovi upotrebljavaju aktualne vrste modela SDK-a i lažne objekte za plaćene/operacije u oblaku.
Ne provjeravaju generiranje uživo u Foundryju, stvaranje agenata, slanje zadataka u Azure ML-u,
pristup modelima ni uvođenje. Testirajte to pomoću vjerodajnica i
dodijeljenih resursa; ponašanje lažnih objekata ne dokazuje stvarna dopuštenja ni dostupnost
modela.

Odaberite jednu integraciju i odredite granice identiteta, privole, zadržavanja podataka i
troškova. Prije izvođenja vježbe uživo testirajte kvar pružatelja i odbijenu operaciju.
Sačuvajte vraćene ID-ove zadataka kako bi operater mogao pregledati ili
otkazati posao bez ponovnog slanja.

## Provjera i sažetak

Ako `submit_pipeline` vrati ID zadatka, znači li to da je treniranje dovršeno? Ne. ID
potvrđuje slanje, a ne dovršetak; zasebno provjerite status zadatka. Domaćin
mora odobriti nuspojavu, a vjerodajnice u oblaku ostaju odvojene od
autorizacije MCP-a.

## Reference

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Pozivanje funkcija u Foundryju](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Podrška za Azure OpenAI SDK](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Što slijedi

**Prethodno:** [Studija slučaja za modul 09](../../09-CaseStudy/README.md) ·
**Sljedeće:** [multimodalni sadržaj](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->