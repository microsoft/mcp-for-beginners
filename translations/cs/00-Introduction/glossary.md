# Slovníček MCP

Tento slovníček použijte, když nějakému termínu nerozumíte, a pak se vraťte k
[studijní příručce](../study_guide.md) nebo [úvodu](./README.md).
Definice popisují MCP, nikoli rozhraní konkrétní hostitelské aplikace.
Poslední tři položky označují produkty Microsoft Foundry a vzor používaný v kurzu.

Tato lekce se zaměřuje na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Níže uvedené odkazy na protokol byly ověřeny 3. prosince 2026.

## Najít termín

[MCP](#model-context-protocol-mcp), [Hostitel](#host), [Klient](#client),
[Server](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Nástroj](#tool), [Zdroj](#resource), [Výzva](#prompt),
[Kontext](#context), [Přenos](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Schéma](#schema), [SDK](#software-development-kit-sdk),
[Zjišťování](#discovery), [Schopnost](#capability),
[Metadata požadavku](#request-metadata), [Typ výsledku](#result-type),
[Bezstavový](#stateless), [Vyžádání vstupu](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Rozšíření](#extension),
[Úloha](#task), [Ověřování](#authentication),
[Autorizace](#authorization), [OAuth](#oauth), [Token](#access-token),
[Rozsah oprávnění](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Vložení výzvy](#prompt-injection), [Anotace nástroje](#tool-annotation),
[Stránkování](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Vložení](#embedding), [Kořeny](#roots), [Vzorkování](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Most MCP](#mcp-bridge)

## Model Context Protocol (MCP)

Otevřený protokol pro výměnu kontextu a vyvolávání funkcí mezi
aplikacemi a servery. MCP standardizuje rozhraní mezi klientem a/serverem, nikoli
rozhraní API používané k volání modelu. Začněte [úvodem](./README.md).

## Hostitel

Aplikace, která koordinuje uživatelské rozhraní, přístup k modelu, oprávnění
a klienty MCP. Hostitelem může být například editor. Hostitel rozhoduje, zda
odeslat volání nástroje navržené modelem; model sám není klientem MCP.

## Klient

Komponenta protokolu vytvořená hostitelem ke komunikaci s jedním serverem MCP.
Hostitel může spravovat několik klientů, z nichž každý je přiřazen k jinému serveru.
Rozdíl se dozvíte v části [základní pojmy](../01-CoreConcepts/README.md).

## Server

Místní proces nebo vzdálená služba, která zpřístupňuje funkce MCP, například nástroje,
zdroje a výzvy. Server kalkulačky může nabízet `add` bez
spuštění LLM. Vyzkoušejte [první server](../03-GettingStarted/01-first-server/README.md).

## Velký jazykový model (LLM)

Model, který zpracovává a generuje jazyk. Aplikace může LLM poskytnout
popisy nástrojů a požádat ho o návrh volání. Aplikace však stále řídí
provádění i to, které výsledky se sdílejí s modelem.

## Agent

Pracovní postup aplikace, který využívá model k výběru akcí vedoucích k cíli.
Agent může používat nástroje MCP, ale MCP nedefinuje jeho plánovací cyklus ani mu
automaticky neuděluje oprávnění jednat.

## Nástroj

Pojmenovaná operace, kterou může klient vyvolat pomocí strukturovaných argumentů, například
`add(a, b)` nebo vyhledávání v dokumentech. Nástroje mohou mít vedlejší účinky. Vstupní schéma
popisuje platné argumenty; neuděluje oprávnění k jejich použití.

## Zdroj

Data zpřístupněná serverem prostřednictvím URI, například dokument nebo schéma databáze.
Šablona zdroje popisuje skupinu URI s parametry. Znalost URI
zdroje neuděluje přístup k jeho obsahu.

## Výzva

V běžném použití AI jde o vstup nebo pokyny poskytnuté modelu. Výzva **MCP**
je opakovaně použitelná šablona zprávy poskytovaná serverem, kterou si klient může načíst,
případně s argumenty. Samotné načtení výzvy nevyvolá model.
Porovnejte [nástroje, zdroje a výzvy](../04-PracticalImplementation/README.md).

## Kontext

Informace poskytované modelu nebo aplikaci na podporu plnění úlohy, například
úryvek dokumentu nebo výsledek nástroje. Kontext není automaticky důvěryhodný a
nemá přednost před oprávněními. Prozkoumejte
[explicitní kontext](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Přenos

Mechanismus, kterým se přenášejí zprávy protokolu. MCP definuje vazby stdio a Streamable
HTTP; obě používají stejnou sémantiku základních zpráv. Viz oficiální
[přehled přenosů](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardní vstup a standardní výstup používané k výměně zpráv s podprocesem
spuštěným klientem. Diagnostické protokoly posílejte na standardní chybový výstup (`stderr`),
nikoli na standardní výstup protokolu (`stdout`). Vyzkoušejte lekci
[stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Standardní přenos MCP přes HTTP. Každá zpráva je požadavek HTTP POST na koncový bod MCP;
odpověď může být ve formátu JSON nebo jako proud SSE vázaný na požadavek. Není
vyžadována relace protokolu MCP. Vyzkoušejte
[streamování přes HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Serverem odesílané události (SSE)

Formát odpovědi HTTP pro streamování událostí ze serveru. Streamable HTTP
může používat rámování SSE; to není totéž co zastaralý přenos HTTP+SSE.
Odpověď SSE nedokazuje, že model streamuje generovaný text.

## JSON-RPC

Strukturovaný formát zpráv pro požadavky, odpovědi, chyby a oznámení.
MCP používá JSON-RPC 2.0. Požadavek má ID, podle kterého lze spárovat odpověď;
oznámení odpověď nevyžaduje.

## Schéma

Strojově čitelný popis datové struktury. Vstupní schémata nástrojů používají
JSON Schema k popisu argumentů, například povinných vlastností a číselných typů.
Ověření kontroluje tvar, nikoli to, zda je operace autorizována.

## Sada nástrojů pro vývoj softwaru (SDK)

Knihovna a podpůrné nástroje pro implementaci klienta nebo serveru v
programovacím jazyce. Verze balíčku SDK a revize specifikace MCP
jsou různé identifikátory. Samostatně ověřte závislosti ukázky a podporovanou
revizi protokolu v části [Začínáme](../03-GettingStarted/README.md).

## Zjišťování

Zjišťování verzí a funkcí, které server oznamuje prostřednictvím
`server/discover`. Zjišťování není ověřování a oznámená podpora neznamená
oprávnění vyvolat nástroj. Viz
[zjišťování serveru](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Schopnost

Prohlášení, že klient nebo server podporuje určitou funkci. Klienti uvádějí své
schopnosti v každém požadavku; servery je oznamují prostřednictvím zjišťování.
Volitelná funkce vyžaduje odpovídající podporu na obou stranách.
Viz oficiální část [architektura](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metadata požadavku

Informace o protokolu přenášené v polích `_meta` , včetně jeho verze a schopností klienta. Streamable HTTP také zrcadlí vybraná pole
v hlavičkách. Metadata nejsou důkazem totožnosti volajícího.
Metadata neprokazují totožnost volajícího.

## Typ výsledku

Pole `resultType` označující druh úspěšného výsledku protokolu,
například `complete` nebo `input_required`. Chyba JSON-RPC je samostatná chybová
odpověď, nikoli úspěšný výsledek. Více se dozvíte v lekci
[Funkce protokolu](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Bezstavový

Každý požadavek protokolu je samostatný a nezávisí na předchozí inicializační
handshake ani relaci protokolu. Aplikace mohou stav spravovat i nadále
explicitně, například prostřednictvím autorizovaných identifikátorů. Bezstavový neznamená,
že každou operaci lze opakovat nebo bezpečně zkusit znovu.

## Vyžádání vstupu

Způsob, jakým může server v rámci odpovědi požádat o další vstup uživatele.
Hostitel zobrazí požadavek a shromáždí schválené vstupy. V aktuálním
protokolu se k tomu používá vzor MRTR, nikoli nevyžádané zpětné volání serveru.

## Požadavky s více koly přenosu (MRTR)

Vzor, ve kterém server vrátí `input_required`, klient získá požadovaný
vstup a klient opakuje operaci s odpověďmi obsahujícími vstup
a neprůhledným stavem požadavku. Nový požadavek musí být stále autorizován.
Viz oficiální [definice MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Rozšíření

Doplňková funkce MCP, jejíž použití vyžaduje výslovnou podporu schopností.
Rozšíření nejsou automaticky dostupná na každém hostiteli nebo serveru.
Příklady zahrnují Tasks a MCP Apps; viz
[přehled specifikace](https://modelcontextprotocol.io/specification/2026-07-28).

## Úloha

Ve volitelném rozšíření Tasks jde o dlouhotrvající operaci reprezentovanou
identifikátorem, který klient může použít ke kontrole průběhu a získání výsledku.
To není totéž co běžné volání nástroje nebo cvičení v učebním plánu.
Před použitím rozšíření si přečtěte [základní pojmy](../01-CoreConcepts/README.md) .

## Ověřování

Zjištění, kdo nebo co odesílá požadavek. Ověřením přihlašovacího údaje lze například
zjistit totožnost volajícího. To se liší od rozhodnutí, kterou
konkrétní operaci smí daná identita provést.

## Autorizace

Rozhodnutí, k čemu má ověřený volající přístup nebo co smí dělat. Uplatňujte ji na každou
operaci a požadovaný zdroj, nejen při navázání spojení.
Začněte částí [Zabezpečení MCP](../02-Security/README.md).

## OAuth

Rámec pro delegovaný přístup pomocí přístupových tokenů. V autorizačním
toku MCP přes HTTP je server MCP serverem chráněného zdroje a klient MCP
získává tokeny od autorizačního serveru. Samotné OAuth není protokol pro
přihlašování uživatelů; vrstvu identity přidává OpenID Connect.
Viz [Autorizace MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
a [cvičení OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Přístupový token

Přihlašovací údaj předávaný chráněné službě. Server musí token
ověřit, včetně jeho vydavatele, určeného publika, platnosti a příslušných
oprávnění. Tokeny nikdy nezaznamenávejte do protokolů ani je nepředávejte
jiné službě jako zkratku, pokud jsou určeny pro jinou službu.

## Rozsah oprávnění

Pojmenované oprávnění vyžadované nebo udělené v rámci autorizačního toku.
Rozsah omezuje přístup; nenahrazuje kontroly konkrétních dat nebo
operací. Požadujte pouze nezbytná oprávnění.

## Důkaz vlastnictví klíče pro výměnu kódu (PKCE)

Ochrana OAuth, která váže výměnu autorizačního kódu na tajný údaj
vygenerovaný klientem, nazývaný ověřovací kód. Autorizační požadavek odešle
odvozenou výzvu; požadavek na token prokáže znalost ověřovacího kódu.
Autorizace MCP používá metodu výzvy S256.

## JSON Web Token (JWT)

Formát pro vyjádření deklarací, často používaný pro přístupové tokeny. Podepsaný JWT
není důvěryhodný jen proto, že jej lze dekódovat: před přijetím ověřte jeho podpis, vydavatele,
publikum, platnost a příslušná oprávnění.
Viz [jednoduché ověřování](../03-GettingStarted/11-simple-auth/README.md).

## Dokument metadat ID klienta (CIMD)

Dokument metadat klienta OAuth načítaný z adresy URL HTTPS používané jako ID klienta.
Autorizační server ověří dokument a jeho registrovaná přesměrovací
místa. Dokument popisuje klienta; neuděluje přístup k datům.
Viz [Autorizace MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dynamická registrace klienta (DCR)

Mechanismus OAuth pro programovou registraci klienta. DCR je v MCP 2026-07-28 zastaralé;
nové integrace by měly podle potřeby používat dokumenty metadat ID klienta
nebo předběžnou registraci. Ukázka
[porovnání](../02-Security/samples/cimd-dcr-auth/README.md)
ponechává starší postup pro výukové účely, nikoli jako výchozí řešení pro novou práci.

## Vložení výzvy

Nedůvěryhodný obsah, který se pokouší odvést model nebo aplikaci od
zamýšlených pokynů. Takový obsah může být na načtené stránce nebo ve výsledku nástroje.
S externím textem zacházejte jako s daty a oprávnění vynucujte mimo model.
Prozkoumejte [bezpečnostní opatření](../02-Security/mcp-security-controls.md).

## Anotace nástroje

Metadata s nápovědou o nástroji, například `readOnlyHint`, `destructiveHint`, nebo
`idempotentHint`. Nápověda klientovi usnadňuje vysvětlení nebo zpracování volání; nejde o
vynucování zabezpečení ani o důkaz, že je nástroj bezpečný.

## Stránkování

Vrácení omezené části seznamu s kurzorem pro následující stránku.
Omezuje velikost odpovědi a umožňuje klientům záměrně načíst zbývající položky.
Vyzkoušejte [stránkování](../04-PracticalImplementation/pagination/README.md).

## Generování s rozšířeným vyhledáváním (RAG)

Vzor návrhu aplikace, který vyhledá relevantní informace a před generováním odpovědi je poskytne
modelu. MCP může zpřístupňovat nástroje pro vyhledávání nebo data,
ale nedefinuje ani nezaručuje kvalitu řetězce RAG.
Prozkoumejte [laboratoře databází a RAG](../11-MCPServerHandsOnLabs/README.md).

## Vložení

Číselná reprezentace obsahu, která se používá například při hledání podobnosti.
Podobnost není důkazem správnosti ani oprávnění k přístupu k výsledku.
Vyzkoušejte [sémantické vyhledávání](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Kořenové adresáře

Zastaralá funkce MCP pro popis relevantních umístění v systému souborů.
Kořenové adresáře sloužily pouze k informování, nebyly hranicí řízení přístupu. Při nové práci předávejte
schválené cesty prostřednictvím argumentů nástrojů, URI prostředků nebo konfigurace serveru
a přístup vynucujte nezávisle.

## Vzorkování

Zastaralá funkce MCP, díky níž mohl server požádat klienta o generování
výstupu modelem. Neznamená to, že je zastaralé běžné generování výstupu modelem.
Pro nové integrace na straně serveru použijte výslovně autorizované
rozhraní API poskytovatele modelu; viz [přímé generování poskytovatelem](../05-AdvancedTopics/mcp-sampling/README.md).
Oficiální [registr zastaralých funkcí](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
rozlišuje mezi zastaralými a odebranými funkcemi.

## Foundry Toolkit

Microsoft Foundry Toolkit pro Visual Studio Code: rozšíření pro vytváření
a testování agentů, modelů a serverů MCP v editoru. Jde o
vývojářský nástroj, nikoli o koncový bod MCP, může však vytvořit základní kód
pro [Foundry Toolbox](#foundry-toolbox). Nejde o [most MCP](#mcp-bridge).
Vyzkoušejte [lekci Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
nebo si přečtěte [přehled Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Spravovaný koncový bod MCP v projektu Microsoft Foundry. Agentům poskytuje jeden
koncový bod pro mnoho nástrojů, například servery MCP, OpenAPI, A2A a vyhledávání na webu,
a vyžaduje Azure ((placené prostředky))Nástroj označený `require_approval=always`
neblokuje `tools/call`; kód agenta musí nejprve požádat uživatele.
Kompatibilita s MCP 2026-07-28 nebyla otestována
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Porovnejte [Foundry Toolkit](#foundry-toolkit) a [most MCP](#mcp-bridge), nebo
si přečtěte [přehled Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## Most MCP

V tomto kurzu jde o kód hostitele, který nabízí nástroje serveru MCP agentovi Foundry
jako funkční nástroje. Hostitel ověřuje seznam povolených položek, žádá vás o schválení každého
volání, spouští ho pomocí klienta MCP a vrací výsledek. Jde o vzor z kurzu,
nikoli o produkt Microsoftu; liší se od
[Foundry Toolbox](#foundry-toolbox) a [Foundry Toolkit](#foundry-toolkit).
Viz [lekci 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
a [volání funkcí Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Pokračujte v učení

Vraťte se na [pětistupňovou vzdělávací cestu](../study_guide.md#five-stage-learning-path)
nebo [základní koncepty](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->