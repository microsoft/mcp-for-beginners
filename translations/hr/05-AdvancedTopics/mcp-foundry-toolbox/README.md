# Izradite hostanog agenta uz Foundry Toolbox

**Neobavezno – potreban je oblak.** Ova je lekcija izvan besplatnog programa za početnike.

**Faza 5 · Napredno · Neobavezno.** **Procijenjeno trajanje:** 60–90 minuta,
ne uključujući postavljanje resursa u oblaku. **Preduvjet:**
[Što je Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lekcija 3.16) i
[Integrirajte MCP s agentima Foundryja](../mcp-foundry-agent-integration/README.md)
(lekcija 5.13).

> [!WARNING]
> **Potreban je Azure (resursi koji se plaćaju).** Potreban vam je Azure račun,
> [projekt Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> s alatnim okruženjem i implementiranim modelom. Ti resursi mogu stvarati troškove
> dok postoje. Preskočite ovu lekciju ako pratite besplatni program za
> početnike; ništa u nastavku tečaja ne ovisi o njoj. Kad završite, slijedite upute za
> [čišćenje nakon završetka](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Ova lekcija namijenjena je specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Napomena o hostanoj krajnjoj točki:** Taj se cilj odnosi na lokalni kod i alate u ovom tečaju,
a ne na Microsoftovu hostanu uslugu. Ova lekcija ne potvrđuje koju verziju MCP-a
koristi hostana krajnja točka Foundry Toolboxa, a tečaj nije
testirao tu krajnju točku u odnosu na `2026-07-28`. Primjeri ovdje pozivaju alatno okruženje
putem Microsoftovih agentnih biblioteka pa ne ispisuju verziju protokola.
Prije nego što se oslonite na bilo kakvo `2026-07-28` ponašanje, provjerite
[dokumentaciju za Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
i pokrenite
[skriptu za ispis popisa iz lekcije 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
koja ispisuje verziju koju vaše alatno okruženje dogovori. Napredak pratite u
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Što ćete naučiti

Na kraju ove lekcije moći ćete:

- Pokrenuti hostanog agenta u Pythonu ili .NET-u koji alate dobiva iz
  alatnog okruženja Foundry.
- Pokazati da `require_approval=always` samo po sebi ne zaustavlja poziv alata te
  dodati provjeru odobrenja na strani pozivatelja koja najprije pita korisnika.
- Prikvačiti agenta na jednu verziju alatnog okruženja i objasniti kako funkcionira promocija.
- Objasniti kada uključiti pretraživanje alata za veliko alatno okruženje.
- Opisati kako se alatno okruženje prijavljuje u nizvodni alat u ime korisnika.

## Toolkit, Toolbox i most nisu isto

**Foundry Toolkit** je proširenje za VS Code koje može generirati početni kod za
alatno okruženje. **Foundry Toolbox** je upravljana MCP krajnja točka koju koristi ova lekcija.
**MCP most** u [lekciji 5.13](../mcp-foundry-agent-integration/README.md) jest
obrazac u ovom tečaju u kojem vaš kod prosljeđuje MCP alate agentu. Pogledajte
[usporednu tablicu](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
i pojmove u pojmovniku za
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) i
[MCP most](../../00-Introduction/glossary.md#mcp-bridge).

## Kako su dijelovi primjera povezani

Svaki primjer sadrži dva programa:

- A **hostani agent** koji poslužuje protokol Responses na
  `http://localhost:8088`. Povezuje se s vašim alatnim okruženjem putem MCP-a uz token Microsoft Entra i prepušta modelu odabir alata.
  Koristi token Microsoft Entra i prepušta modelu odabir alata.
- Mali **pozivatelj** koji agentu šalje pitanje. Kad agent želi
  pokrenuti alat za koji je potrebno odobrenje, pozivatelj prikazuje naziv alata i
  argumente te vas pita `y/N` prije nego što se išta pokrene.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Tekstualni opis:* postavite pitanje pozivatelju, a pozivatelj ga šalje
hostanom agentu. Agent dohvaća popis alata iz alatnog okruženja. Kad model odabere
alat za koji je potrebno odobrenje, agent umjesto pozivanja vraća zahtjev za odobrenje.
Pozivatelj vam prikazuje naziv alata i argumente te traži `y`.
vaš odgovor. Vaš odgovor šalje natrag u istom razgovoru. Agent poziva alat
samo ako ste dali odobrenje; u suprotnom odgovara bez upotrebe alata.

| Jezik | Hostani agent | Pozivatelj | Provjera odobrenja |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Upute za postavljanje i pokretanje nalaze se u datoteci [README za Python](python/README.md) i u datoteci
[README za .NET](dotnet/README.md).

## Odobrenje mora provoditi vaš kod

U alatnom okruženju alat možete označiti kao `require_approval=always`
([Configure require_approval za alat](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Ta je postavka **metapodatak**. MCP krajnja točka alatnog okruženja **ne blokira**
`tools/call` poziv tog alata pa ga agent i dalje može pozvati, a da se ikoga ne
pita. Ni rečenica u sistemskom upitu, poput „uvijek prvo pitaj”, ništa ne
provodi. Kod koji pokreće agenta mora ga zaustaviti, pitati
korisnika i nastaviti tek nakon potvrdnog odgovora. Pogledajte
[Provedba odobrenja za alate](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Agentski okviri pomažu, ali oni nisu mehanizam provjere:

- U Pythonu, `FoundryToolbox` čita `require_approval` metapodatke alata
  ako ne postavite `approval_mode`, a poziv tog alata pretvara u
  `mcp_approval_request`.
- U .NET-u, `AddFoundryToolboxes` omata `always` alate tako da generiraju
  zahtjev za odobrenje umjesto da se pokrenu.

Oboje samo **stvaraju** zahtjev. Netko ga ipak mora prikazati osobi
i poslati odgovor natrag. U ovim je primjerima to pozivatelj, a odluku
donosi jedna mala funkcija koju možete testirati:

- Odobrava samo ako upišete `y` ili `yes`.
- Odbija **sve ostalo, uključujući prazan redak.** Odbija
- ako nema nikoga koga bi se moglo pitati **primjerice, ako se ulaz prosljeđuje putem cijevi ili se** program pokreće u CI okruženju (primjerice, ulaz se prosljeđuje putem cijevi ili se
  program pokreće u CI okruženju).
- Odbacuje **zahtjev koji nije primio** ili zahtjev kojem nedostaje naziv alata ili
  argumenti koji nisu JSON objekt.
- Odgovor šalje kao `mcp_approval_response` s odgovarajućim
  `approval_request_id`, u istom razgovoru (`previous_response_id`).

Python (`approval.py`, skraćena verzija; puna verzija ispisuje i razlog odbacivanja):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) primjenjuje ista pravila u `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Nemojte isključivati pohranu odgovora.** Agent na hostingu čuva svaki neriješeni
> zahtjev za odobrenje kako bi ga mogao povezati s vašim odgovorom. Ako pozivatelj pošalje
> `"store": false`, Pythonov host ne sprema to stanje, pa se vaš
> `mcp_approval_response` ne može povezati. U primjerima se nikad ne postavlja `store`.

Learn preporučuje upotrebu `require_approval: never` osim ako se vaše okruženje izvođenja može pauzirati,
prikupiti odgovor i nastaviti izvođenje. Ovi primjeri to mogu, zbog čega zadržavaju
`always`. Usporedite to s ostalim materijalima tečaja o odobravanju:

- Smjernice za odobravanje u lekciji [Dodavanje LLM-a klijentu](../../03-GettingStarted/03-llm-client/README.md).
- Tipizirano`yes` odobravanje u lekciji [5.13](../mcp-foundry-agent-integration/README.md).
- [Odobravanje je zadaća vašeg agenta](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  u lekciji 3.16.
- Modul [o sigurnosti](../../02-Security/README.md).

## Prikvačite verziju skupa alata

Svaka promjena skupa alata stvara novu, nepromjenjivu **verziju**
([Upravljanje verzijama skupa alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
Prva verzija postaje `default_version`skupa alata. Kasnije verzije ne
dolaze do agenata dok ne
[postavite jednu kao zadanu](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Skup alata ima dvije krajnje točke
([Dohvat krajnje točke MCP-a skupa alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Uloga | Krajnja točka | Ponašanje |
| --- | --- | --- |
| Potrošač | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Uvijek poslužuje trenutačnu `default_version` |
| Razvojni programer | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Poslužuje točno tu verziju |

Odaberite onu koja vam odgovara
([Odabir krajnje točke skupa alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Slijedite zadanu verziju** (krajnja točka za potrošača). Promicanjem nove verzije mijenja se
  alat vašeg agenta bez ponovne implementacije. Oba primjera to rade prema zadanim postavkama.
- **Prikvačite verziju** (krajnja točka za razvojne programere). Agent zadržava iste alate
  dok ne promijenite njegovu konfiguraciju. Upotrijebite to za testiranje verzije prije nego što je
  promovirate ili za uvođenje promjena po jedan agent.

U primjeru za Python prikvačite verziju tako da postavite `TOOLBOX_ENDPOINT` na
razvojnu krajnju točku; ona ima prednost pred `TOOLBOX_NAME`. Primjer za .NET
upotrebljava `AddFoundryToolboxes` s nazivom skupa alata, što se povezuje s krajnjom točkom za potrošača
i prati zadanu verziju.

## Pronalaženje alata u velikom skupu alata

Kad skup alata sadrži mnogo alata, slanje svih njihovih opisa modelu
rasipa kontekst i povećava vjerojatnost pogrešnih odabira.
[Pretraživanje alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
rješava taj problem. Dodajte `{"type": "toolbox_search"}` u skup alata ili odaberite **Pretraživanje
alata** u Foundry Toolkitu. Zatim `tools/list` skriva alate skupa alata i
umjesto njih vraća dva pomoćna alata
([Kako funkcionira pretraživanje alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` prima upit na prirodnom jeziku `query` i neobavezni broj `limit`
  (zadano 5, najviše 10) te vraća definicije alata koje se najbolje podudaraju,
  poredane prema BM25.
- `call_tool` pokreće otkriveni alat prema nazivu.

Learn predlaže pretraživanje alata kada skup alata sadrži više od 10–15 alata. Kako bi
važne alate bilo lakše pronaći, postavite `pin` ili `additional_search_text` na alat
([Precizno podešavanje otkrivanja alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Odobravanje se i dalje primjenjuje: provjera pozivatelja prikazuje **stvarni** naziv alata i
argumente u zahtjevu za odobrenje, stoga ih pažljivo pročitajte prije nego što odobrite
`call_tool` zahtjev. Za upotrebu pretraživanja alata nije potrebno mijenjati kod primjera.

## Prijava u ime korisnika

Vaš se agent uvijek prijavljuje u skup alata vlastitim identitetom Entra (vjerodajnicu vašeg
razvojnog programera kada ga pokrećete lokalno). Neki daljnji alati također moraju
znati **koji** korisnik šalje zahtjev, primjerice kako bi čitali samo njegovu poštu ili
datoteke. To postavljate u **povezivanju projekta**, alata, a ne u
kodu agenta ([Konfiguriranje delegiranja korisnika u Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Odaberite vrstu provjere autentičnosti za povezivanje
([Odabir vrste provjere autentičnosti](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Vrsta provjere autentičnosti | Tko djeluje | Napomene |
| --- | --- | --- |
| `UserEntraToken` | Foundry ili identitet agenta, u ime korisnika | Upotrebljava korisnički kontekst iz dolaznog zahtjeva agenta |
| `AgentOnBehalfOfUser` (**Pretpregled**) | Identitet agenta, u ime korisnika | Zahtijeva `AgentBlueprint` shemu krajnje točke |
| `OAuth2` | Korisnik se tijekom razgovora prijavljuje u alat | Korisnik zasebno daje suglasnost za OAuth |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Tekstualni opis:* korisnik se prijavljuje u klijentsku aplikaciju, koja šalje
zahtjev agentu na hostingu. Agent poziva skup alata vlastitim tokenom i
ID-jem poziva zahtjeva. Skup alata traži povezivanje alata, dohvaća
delegirani token tog korisnika i poziva daljnji alat. Alat vraća
samo podatke koje taj korisnik smije vidjeti.

Imajte na umu sljedeća pravila:

- Integracije s agentom na hostingu prosljeđuju ID poziva zahtjeva skupu alata
  umjesto vas (zaglavlju `x-agent-foundry-call-id` zahtjeva). Nikad ga nemojte tvrdo kodirati ni ponovno upotrebljavati
  iz drugog zahtjeva.
- [Alati OpenAPI ne podržavaju prosljeđivanje OAuth identiteta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  čak ni u skupu alata. Za njih upotrijebite anonimnu provjeru autentičnosti, provjeru autentičnosti ključem ili upravljanim identitetom
  .
- Testirajte s dva različita korisnika i potvrdite da svaki vidi samo svoje podatke.
  Nemojte zapisivati tokene ni poveznice za davanje suglasnosti.

Pojedinosti o konceptima potražite u odjeljcima
[Mogućnosti delegiranja korisnika](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
i
[Povezivanje agenta sa skupom alata](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Značajke u pretpregledu

Ove značajke alata nalaze se u **pretpregledu**. Mogu se promijeniti i možda neće
biti dostupne u svim regijama:

- **Vještine** (**Pretpregled**):
  [Vještine](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Upravljani konektori** (**Pretpregled**): upravljani MCP poslužitelji koje pokreću
  [prostori naziva konektora](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Dugotrajni zadaci** (**Pretpregled**):
  [Dugotrajne operacije](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn povezuje ovu značajku sa specifikacijom MCP-a `2025-11-25`. Ovaj
  nije testiran u odnosu na `2026-07-28`; pogledajte
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autentifikaciju (**Pretpregled**): pogledajte
  [Prijavite se u ime korisnika](#sign-in-on-the-users-behalf).

Primjeri ne ovise ni o jednoj značajci u pretpregledu.

## Pokretanje primjera

1. Izradite toolbox ili ponovno upotrijebite postojeći, s najmanje jednim alatom. Da biste vidjeli funkcionira li provjera odobrenja,
   označite jedan alat `require_approval=always`. Slijedite upute iz odjeljka
   [Dohvaćanje krajnje točke toolboxa](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   u lekciji 3.16.
2. Slijedite upute u datoteci [README za Python](python/README.md) ili datoteci
   [README za .NET](dotnet/README.md) za postavljanje `.env`, pokrenite agenta i izvršite
   pozivatelja.
3. Postavite pitanje za koje je potreban alat za odobrenje. Odgovorite `n` najprije i potvrdite da se alat
   ne pokreće. Zatim ponovite pitanje i odgovorite `y`.
4. Pokrenite izvanmrežne testove. Oni provjeravaju pravila odobravanja bez Azurea.

## Drugi jezici

Microsoft održava integracije toolboxa samo za **Python i .NET** , stoga ova
lekcija ne uključuje primjere za TypeScript, Javu ni Rust. Za drugi jezik
bio bi potreban običan MCP klijent za Streamable HTTP, vlastita prijava u Entra za
`https://ai.azure.com/.default`i vlastita implementacija ugovora o izvođenju
okruženja hostiranog agenta
([Upotrijebite toolbox s hostiranim agentom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Planirani su primjeri za druge jezike. Čekaju testiranje u odnosu na
specifikaciju MCP-a `2026-07-28`; pratite napredak na stranici
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Čišćenje nakon završetka

Izbrišite ono što ste izradili kako biste prestali plaćati za to. Upotrijebite
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` verzije 1.25 ili novije s `microsoft.foundry` proširenjem):

1. Zaustavite lokalnog agenta (Ctrl+C) i izbrišite svoju `.env`
   datoteku. Ako ste pokrenuli host za Python, možete izbrisati i njegovu lokalnu mapu stanja
   (`~/.agentserver/state_stores`, odnosno mapu u `AGENTSERVER_STATE_ROOT`).
2. Izbrišite toolbox. Njegova krajnja točka nakon toga prestaje raditi:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Ako je toolbox deklariran u vašoj `azure.yaml`, `azd deploy --all`
   ponovno će ga izraditi; uklonite ga i iz `azure.yaml` .
3. Izbrišite sve veze koje ste izradili samo za ovu lekciju:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Ako je `azd` izradio projekt Foundry za ovu lekciju, pokrenite `azd down` iz te
   mape. Time se trajno brišu grupa resursa projekta i
   sve što se u njoj nalazi, stoga to nemojte pokretati za zajednički projekt. Ako ste odabrali
   postojeći **projekt** , `azd down` ostavlja projekt, njegovu grupu resursa
   i sve implementirane hostirane agente; zasebno izbrišite one koji vam više nisu potrebni
   zasebno (na primjer, na portalu Foundry).
5. Ako ste izradili grupu resursa samo za ovu lekciju, možete je izbrisati na
   portalu Azure.

Pogledajte [Čišćenje resursa](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Otklanjanje poteškoća

| Simptom | Što provjeriti |
| --- | --- |
| Agent se zatvara uz pogrešku o nedostajućoj postavci | Kopirajte `.env.example` u `.env` i unesite sve vrijednosti. |
| HTTP 401 ili 403 od toolboxa | Ponovno se prijavite pomoću `az login`i provjerite svoju ulogu u projektu. Pogledajte [Autentifikacija agenta za toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| Agent se pokrene, ali nema alata | Provjerite `TOOLBOX_NAME` i provjerite sadrži li zadana verzija alate. Pogledajte [Otklanjanje poteškoća s vezom](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Ne pojavljuje se upit za odobrenje | Alat nije označen `require_approval=always` u verziji koju agent upotrebljava. Provjerite verziju ili je fiksno odaberite. |
| Odgovor na zahtjev za odobrenje odbijen je | Pozivatelj je poslao odgovor u novom razgovoru ili pohrana nije bila uključena. Pošaljite ga pomoću `previous_response_id` i nemojte postaviti `store` na `false`. |
| Pozivatelj odbija bez pitanja | Unos nije interaktivan (preusmjeren ili CI). Pokrenite pozivatelja u terminalu. |
| Nešto drugo | Pogledajte [otklanjanje poteškoća u lekciji 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) i [Otklanjanje poteškoća](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Nikada nemojte uključivati tokene u zahtjeve za podršku. |

## Provjerite svoje razumijevanje

1. Alat je označen kao `require_approval=always`. Što sprječava neodobreni poziv?
   *Vaš kod: pozivatelj pita korisnika i samo izričito potvrdan odgovor daje odobrenje.
   Krajnja točka toolboxa ne blokira poziv.*
2. Pozivatelj se pokreće u CI okruženju bez terminala. Što bi provjera odobrenja trebala učiniti?
   *Odbiti poziv.*
3. Izradili ste 3. verziju toolboxa, ali agenti i dalje upotrebljavaju 2. verziju. Zašto?
   *Treća verzija nije postavljena kao zadana. Postavite je kao zadanu ili fiksno odredite agentima
   razvojnu krajnju točku 3. verzije.*
4. Kada biste trebali uključiti pretraživanje alata? *Kada toolbox sadrži mnogo alata (Učenje
   predlaže više od 10–15).*

## Sažetak i sljedeći korak

Pokrenuli ste hostiranog agenta koji alate dobiva iz toolboxa servisa Foundry i
dodali provjeru odobrenja u vlastiti kod jer toolbox ne provodi
`require_approval`. Vidjeli ste i kako fiksno odabrati verzije, pretraživati velike toolboxe,
te se prijaviti u ime korisnika. Ne zaboravite [očistiti resurse](#clean-up-when-you-finish),
a zatim se vratite na [pregled naprednih tema](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->