# Glosar MCP

Ta glosar uporabite, kadar vam izraz ni znan, nato pa se vrnite na
[študijski vodič](../study_guide.md) ali [uvod](./README.md).
Opredelitve opisujejo MCP, ne pa vmesnika posamezne gostiteljske aplikacije.
Zadnji trije vnosi poimenujejo izdelke Microsoft Foundry in vzorec tečaja.

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Spodaj navedene reference protokola so bile preverjene 3. decembra 2026.

## Poiščite izraz

[MCP](#model-context-protocol-mcp), [Gostitelj](#host), [Odjemalec](#client),
[Strežnik](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Orodje](#tool), [Vir](#resource), [Poziv](#prompt),
[Kontekst](#context), [Prenos](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Shema](#schema), [SDK](#software-development-kit-sdk),
[Odkrivanje](#discovery), [Zmogljivost](#capability),
[Metapodatki zahteve](#request-metadata), [Vrsta rezultata](#result-type),
[Brez stanja](#stateless), [Pridobivanje vnosa](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Razširitev](#extension),
[Opravilo](#task), [Preverjanje pristnosti](#authentication),
[Pooblastitev](#authorization), [OAuth](#oauth), [Žeton](#access-token),
[Obseg](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Vbrizgavanje pozivov](#prompt-injection), [Pripomba orodja](#tool-annotation),
[Označevanje strani](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Vdelava](#embedding), [Korenine](#roots), [Vzorčenje](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[Most MCP](#mcp-bridge)

## Protokol konteksta modela (MCP)

Odprt protokol za izmenjavo konteksta in priklic zmogljivosti med
aplikacijami in strežniki. MCP standardizira mejo med odjemalcem in/strežnikom, ne pa
API-ja za klicanje modela. Začnite z [uvodom](./README.md).

## Gostitelj

Aplikacija, ki usklajuje uporabniški vmesnik, dostop do modela, dovoljenja
in odjemalce MCP. Urejevalnik je lahko na primer gostitelj. Gostitelj odloča, ali
bo poslal klic orodja, ki ga predlaga model; model sam ni odjemalec MCP.

## Odjemalec

Komponenta protokola, ki jo ustvari gostitelj za komunikacijo z enim strežnikom MCP.
Gostitelj lahko upravlja več odjemalcev, od katerih je vsak povezan z drugim strežnikom.
Razliko spoznajte v razdelku [osnovni pojmi](../01-CoreConcepts/README.md).

## Strežnik

Lokalni proces ali oddaljena storitev, ki ponuja zmogljivosti MCP, kot so orodja,
viri in pozivi. Strežnik kalkulatorja lahko ponuja `add` orodje, ne da bi
zagnal LLM. Preizkusite [prvega strežnika](../03-GettingStarted/01-first-server/README.md).

## Veliki jezikovni model (LLM)

Model, ki obdeluje in ustvarja jezik. Aplikacija lahko LLM-u posreduje opise
orodij in ga prosi, naj predlaga klice. Aplikacija še vedno nadzoruje
izvajanje in izbira, katere rezultate deli z modelom.

## Agent

Potek dela aplikacije, ki uporablja model za pomoč pri izbiri dejanj za dosego cilja.
Agent lahko uporablja orodja MCP, vendar MCP ne določa njegovega načrtovalnega cikla in mu
samodejno ne podeli dovoljenja za ukrepanje.

## Orodje

Poimenovana operacija, ki jo lahko odjemalec pokliče s strukturiranimi argumenti, na primer
`add(a, b)` ali iskanje dokumentov. Orodja imajo lahko stranske učinke. Vhodna shema
opisuje veljavne argumente, ne podeljuje pa dovoljenja za njihovo uporabo.

## Vir

Podatki, ki jih strežnik izpostavi prek URI-ja, na primer dokument ali shema zbirke podatkov.
Predloga vira opisuje družino URI-jev s parametri. Poznavanje URI-ja
vira ne omogoča dostopa do njegove vsebine.

## Poziv

Pri običajni uporabi umetne inteligence so to vhodni podatki ali navodila, posredovana modelu. Poziv **MCP**
je vnovič uporabna predloga sporočila, ki jo zagotovi strežnik in jo lahko odjemalec pridobi,
po želji skupaj z argumenti. Pridobitev poziva sama po sebi ne pokliče modela.
Primerjajte [orodja, vire in pozive](../04-PracticalImplementation/README.md).

## Kontekst

Informacije, posredovane za pomoč modelu ali aplikaciji pri izvedbi naloge, na primer
izsek dokumenta ali rezultat orodja. Kontekstu ni mogoče samodejno zaupati in
ne razveljavi dovoljenj. Raziščite
[izrecni kontekst](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Prenos

Mehanizem, ki prenaša sporočila protokola. MCP določa vezavi stdio in Streamable
HTTP; obe prenašata enako osnovno semantiko sporočil. Oglejte si uradni
[pregled prenosov](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardni vhod in standardni izhod, ki se uporabljata za izmenjavo sporočil s
podprocesom, ki ga zažene odjemalec. Diagnostične dnevnike pošiljajte na standardni izhod za napake (`stderr`),
in ne na standardni izhod protokola (`stdout`). Preizkusite lekcijo
[stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Standardni prenos MCP prek HTTP. Vsako sporočilo je zahteva HTTP POST do končne točke MCP;
odgovor je lahko JSON ali tok SSE, vezan na zahtevo. Seja protokola MCP ni
obvezna. Preizkusite
[pretakanje HTTP](../03-GettingStarted/06-http-streaming/README.md).

## Dogodki, ki jih pošilja strežnik (SSE)

Oblika odgovora HTTP za pretakanje dogodkov s strežnika. Streamable HTTP
lahko uporablja uokvirjanje SSE; to ni enako opuščenemu prenosu HTTP+SSE.
Odgovor SSE ne dokazuje, da model pretaka ustvarjeno besedilo.

## JSON-RPC

Strukturirana oblika sporočil za zahteve, odgovore, napake in obvestila.
MCP uporablja JSON-RPC 2.0. Zahteva ima ID, da je mogoče povezati njen odgovor;
obvestilo pa ne zahteva odgovora.

## Shema

Strojno berljiv opis podatkovne strukture. Vhodne sheme orodij uporabljajo
JSON Schema za opis argumentov, kot so obvezne lastnosti in številski tipi.
Preverjanje veljavnosti preveri obliko, ne pa tudi, ali je operacija dovoljena.

## Komplet za razvoj programske opreme (SDK)

Knjižnica in podporna orodja za implementacijo odjemalca ali strežnika v
programskem jeziku. Različice paketov SDK in revizije specifikacije MCP
so različni identifikatorji. Ločeno preverite odvisnosti vzorca in podprto
revizijo protokola v razdelku [Uvod](../03-GettingStarted/README.md).

## Odkrivanje

Ugotavljanje različic in zmogljivosti, ki jih strežnik oglašuje prek
`server/discover`. Odkrivanje ni preverjanje pristnosti, oglaševana podpora pa ni
dovoljenje za priklic orodja. Oglejte si
[odkrivanje strežnika](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Zmogljivost

Izjava, da odjemalec ali strežnik podpira določeno funkcijo. Odjemalci vključijo svoje
zmogljivosti v vsako zahtevo; strežniki svoje oglašujejo prek odkrivanja.
Za izbirno funkcijo je potrebna ustrezna podpora na obeh straneh.
Oglejte si uradno [arhitekturo](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metapodatki zahteve

Informacije o protokolu, ki se prenašajo v poljih `_meta` zahteve, vključno z njeno
različico in zmogljivostmi odjemalca. Streamable HTTP izbrana polja zrcali tudi
v glavah. Metapodatki niso dokaz identitete klicatelja.

## Vrsta rezultata

Polje `resultType` ki določa vrsto uspešnega rezultata protokola,
na primer `complete` ali `input_required`. Napaka JSON-RPC je ločen odgovor z napako,
ne pa uspešen rezultat. Več o tem v
[lekciji o funkcijah protokola](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Brez stanja

Vsaka zahteva protokola je samostojna in se ne opira na predhodno
inicializacijsko rokovanje ali sejo protokola. Aplikacije lahko še vedno izrecno upravljajo
stanje, na primer prek pooblaščenih ročic. Brezstanjskost ne pomeni, da je mogoče
vsako operacijo ponoviti ali jo varno znova izvesti.

## Pridobivanje vnosa

Način, kako strežnik v okviru odgovora zahteva dodaten uporabniški vnos.
Gostitelj prikaže zahtevo in zbere odobreni vnos. V trenutnem
protokolu se uporablja vzorec MRTR, ne pa nenaročen povratni klic strežnika.

## Zahteve z več krožnimi potovanji (MRTR)

Vzorec, pri katerem strežnik vrne `input_required`, odjemalec pridobi
zahtevani vnos, nato pa odjemalec znova pošlje operacijo z odgovori na zahtevo po vnosu
in neprosojnim stanjem zahteve. Nova zahteva mora biti še vedno pooblaščena.
Oglejte si uradno [opredelitev MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Razširitev

Izbirni dodatek k MCP, ki zahteva izrecno podporo zmogljivosti.
Razširitve niso samodejno na voljo v vsakem gostitelju ali strežniku.
Primeri vključujejo Tasks in MCP Apps; glejte
[pregled specifikacije](https://modelcontextprotocol.io/specification/2026-07-28).

## Opravilo

Pri izbirni razširitvi Tasks je to dolgotrajna operacija, predstavljena z
ročico, s katero lahko odjemalec preveri napredek in pridobi rezultat.
To ni enako običajnemu klicu orodja ali vaji v učnem programu.
Pred uporabo razširitve preberite [osnovne pojme](../01-CoreConcepts/README.md) .

## Preverjanje pristnosti

Ugotavljanje, kdo ali kaj pošilja zahtevo. Preverjanje poverilnice lahko na primer
ugotovi identiteto klicatelja. To se razlikuje od odločitve o tem, katero
določeno operacijo lahko ta identiteta izvede.

## Pooblastitev

Odločanje o tem, do česa lahko dostopa preverjeni klicatelj oziroma kaj lahko počne. Uporabite jo pri vsaki
operaciji in zahtevanem viru, ne le ob vzpostavitvi povezave.
Začnite z razdelkom [Varnost MCP](../02-Security/README.md).

## OAuth

Ogrodje za delegirani dostop z uporabo žetonov za dostop. V toku
pooblastitve MCP prek HTTP je strežnik MCP zaščiteni strežnik virov, odjemalec MCP pa
pridobiva žetone od strežnika za pooblastitev. Sam OAuth ni protokol za
prijavo uporabnika; OpenID Connect doda plast identitete.
Oglejte si [pooblastitev MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in [vajo OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Žeton za dostop

Poverilnica, predložena zaščiteni storitvi. Strežnik mora preveriti
žeton, vključno z njegovim izdajateljem, predvidenim občinstvom, potekom veljavnosti in ustreznimi
dovoljenji. Žetonov nikoli ne zapisujte v dnevnik in žetona, namenjenega eni storitvi, ne posredujte
drugi storitvi kot bližnjice.

## Obseg

Poimenovano dovoljenje, zahtevano ali podeljeno v okviru postopka pooblastitve.
Obseg omejuje dostop, ne nadomesti pa preverjanj za posamezne podatke ali
operacije. Zahtevajte samo potrebna dovoljenja.

## Dokazilo s ključem za izmenjavo kode (PKCE)

Zaščita OAuth, ki izmenjavo avtorizacijske kode poveže s skrivnostjo,
ki jo ustvari odjemalec in se imenuje preverjevalnik kode. Zahteva za pooblastitev pošlje
izpeljan izziv; zahteva za žeton dokaže poznavanje preverjevalnika.
Pooblastitev MCP uporablja metodo izziva S256.

## Spletni žeton JSON (JWT)

Oblika za predstavitev zahtevkov, ki se pogosto uporablja za žetone za dostop. Podpisan JWT
ni zaupanja vreden zgolj zato, ker ga je mogoče dekodirati: pred sprejetjem preverite njegov podpis, izdajatelja,
občinstvo, potek veljavnosti in ustrezna dovoljenja.
Oglejte si [preprosto preverjanje pristnosti](../03-GettingStarted/11-simple-auth/README.md).

## Dokument z metapodatki ID-ja odjemalca (CIMD)

Dokument z metapodatki odjemalca OAuth, pridobljen prek URL-ja HTTPS, ki se uporablja kot ID odjemalca.
Strežnik za pooblastitev preveri dokument in njegove registrirane lokacije
za preusmeritev. Dokument opisuje odjemalca, ne podeljuje pa dostopa do podatkov.
Oglejte si [pooblastitev MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dinamična registracija odjemalca (DCR)

Mehanizem OAuth za programsko registracijo odjemalca. DCR je v MCP 2026-07-28 zastarel;
nove integracije naj po potrebi uporabljajo dokumente z metapodatki ID-ja odjemalca
ali predhodno registracijo. Vzorec za
[primerjavo](../02-Security/samples/cimd-dcr-auth/README.md)
ohranja zastarelo pot za učenje, ne pa kot privzeto možnost za novo delo.

## Vbrizgavanje pozivov

Nezaupanja vredna vsebina, ki poskuša model ali aplikacijo preusmeriti stran od
predvidenih navodil. Pridobljena stran ali rezultat orodja lahko vsebuje takšno
vsebino. Zunanje besedilo obravnavajte kot podatke, dovoljenja pa uveljavljajte zunaj modela.
Raziščite [varnostne nadzorne mehanizme](../02-Security/mcp-security-controls.md).

## Pripomba orodja

Namigi v metapodatkih o orodju, na primer `readOnlyHint`, `destructiveHint`, ali
`idempotentHint`. Namigi pomagajo odjemalcu razložiti klice ali ravnati z njimi; niso
varnostno uveljavljanje ali dokaz, da je orodje varno.

## Označevanje strani

Vračanje omejenega dela seznama s kazalcem za pridobitev naslednje strani.
Omeji velikost odgovora in odjemalcem omogoča, da preostanek pridobijo načrtno.
Preizkusite [ostranjevanje](../04-PracticalImplementation/pagination/README.md).

## Generiranje z iskanjem podprtih informacij (RAG)

Vzorec za aplikacije, ki pridobi ustrezne informacije in jih posreduje
modelu pred ustvarjanjem odgovora. MCP lahko razkrije orodja ali podatke za pridobivanje informacij,
vendar ne določa ali zagotavlja kakovosti procesa RAG.
Raziščite [vaje za podatkovne zbirke in RAG](../11-MCPServerHandsOnLabs/README.md).

## Vektorska vdelava

Številčna predstavitev vsebine, ki se uporablja pri operacijah, kot je iskanje
podobnosti. Podobnost ni dokaz pravilnosti ali dovoljenja za dostop do rezultata.
Preizkusite [semantično iskanje](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Roots

Zastarela funkcija MCP za opis ustreznih lokacij v datotečnem sistemu.
Roots so bile informativne, ne pa meja za nadzor dostopa. Pri novem delu posredujte
odobrene poti prek argumentov orodij, URI-jev virov ali konfiguracije strežnika
in dostop uveljavljajte neodvisno.

## Sampling

Zastarela funkcija MCP, prek katere je strežnik lahko odjemalca zaprosil za generiranje
odgovora z modelom. To ne pomeni, da je običajno generiranje z modelom zastarelo.
Za nove integracije na strani strežnika uporabite izrecno pooblaščen API
ponudnika modela; glejte [neposredno generiranje pri ponudniku](../05-AdvancedTopics/mcp-sampling/README.md).
Uradni [register zastarelih funkcij](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
razlikuje med zastarelimi in odstranjenimi funkcijami.

## Foundry Toolkit

Microsoft Foundry Toolkit za Visual Studio Code: razširitev za izdelavo
in preizkušanje agentov, modelov in strežnikov MCP v urejevalniku. To je
razvojno orodje, ne končna točka MCP, čeprav lahko pripravi začetno kodo
za [Foundry Toolbox](#foundry-toolbox). Ne gre za [MCP bridge](#mcp-bridge).
Preizkusite [lekcijo Foundry Toolkit](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ali preberite [pregled Learn](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Upravljana končna točka MCP v projektu Microsoft Foundry. Agentom ponuja eno
končno točko za številna orodja, kot so strežniki MCP, OpenAPI, A2A in spletno iskanje,
in zahteva Azure (plačljive vire). Orodje z oznako `require_approval=always`
ne prepreči `tools/call`; koda agenta mora najprej vprašati uporabnika.
Združljivost z MCP 2026-07-28 ni bila preizkušena
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Primerjajte [Foundry Toolkit](#foundry-toolkit) in [MCP bridge](#mcp-bridge), ali
preberite [pregled Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP bridge

V tem tečaju gostiteljska koda ponudi orodja strežnika MCP agentu Foundry
kot funkcijska orodja. Gostitelj preveri seznam dovoljenih, vas prosi za odobritev vsakega
klica, ga izvede z odjemalcem MCP in vrne rezultat. To je vzorec za tečaj,
ne Microsoftov izdelek, in se razlikuje od
[Foundry Toolbox](#foundry-toolbox) in [Foundry Toolkit](#foundry-toolkit).
Oglejte si [lekcijo 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
in [klicanje funkcij v Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Nadaljujte z učenjem

Vrnite se na [učno pot v petih fazah](../study_guide.md#five-stage-learning-path)
ali [osnovne koncepte](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->