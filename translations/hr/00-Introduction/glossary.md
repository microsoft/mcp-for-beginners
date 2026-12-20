# Pojmovnik MCP-a

Upotrijebite ovaj pojmovnik kada vam neki pojam nije poznat, a zatim se vratite na
[vodič za učenje](../study_guide.md) ili [uvod](./README.md).
Definicije opisuju MCP, a ne sučelje neke određene aplikacije domaćina.
Posljednja tri unosa odnose se na Microsoft Foundryjeve proizvode i obrazac za tečaj.

Ova lekcija odnosi se na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
U nastavku navedene reference protokola provjerene su 3. prosinca 2026.

## Pronađite pojam

[MCP](#model-context-protocol-mcp), [Domaćin](#host), [Klijent](#client),
[Poslužitelj](#server), [LLM](#large-language-model-llm), [Agent](#agent),
[Alat](#tool), [Resurs](#resource), [Upit](#prompt),
[Kontekst](#context), [Prijenos](#transport), [stdio](#stdio),
[Streamable HTTP](#streamable-http), [SSE](#server-sent-events-sse),
[JSON-RPC](#json-rpc), [Shema](#schema), [SDK](#software-development-kit-sdk),
[Otkrivanje](#discovery), [Mogućnost](#capability),
[Metapodaci zahtjeva](#request-metadata), [Vrsta rezultata](#result-type),
[Bez stanja](#stateless), [Traženje unosa](#elicitation),
[MRTR](#multi-round-trip-requests-mrtr), [Proširenje](#extension),
[Zadatak](#task), [Provjera autentičnosti](#authentication),
[Autorizacija](#authorization), [OAuth](#oauth), [Token](#access-token),
[Opseg](#scope), [PKCE](#proof-key-for-code-exchange-pkce),
[JWT](#json-web-token-jwt), [CIMD](#client-id-metadata-document-cimd),
[DCR](#dynamic-client-registration-dcr),
[Umetanje upita](#prompt-injection), [Napomena o alatu](#tool-annotation),
[Straničenje](#pagination), [RAG](#retrieval-augmented-generation-rag),
[Ugradnja](#embedding), [Korijeni](#roots), [Uzorkovanje](#sampling),
[Foundry Toolkit](#foundry-toolkit), [Foundry Toolbox](#foundry-toolbox),
[MCP bridge](#mcp-bridge)

## Model Context Protocol (MCP)

Otvoreni protokol za razmjenu konteksta i pozivanje mogućnosti između
aplikacija i poslužitelja. MCP standardizira granicu između klijenta i/poslužitelja, a ne
API koji se koristi za pozivanje modela. Započnite s [uvodom](./README.md).

## Domaćin

Aplikacija koja koordinira korisničko sučelje, pristup modelu, dozvole
i MCP klijente. Primjerice, uređivač može biti domaćin. Domaćin odlučuje hoće li
poslati poziv alata koji je predložio model; sam model nije MCP klijent.

## Klijent

Komponenta protokola koju domaćin stvara za komunikaciju s jednim MCP poslužiteljem.
Domaćin može upravljati s više klijenata, od kojih je svaki povezan s drugim poslužiteljem.
Saznajte više o toj razlici u odjeljku [osnovni koncepti](../01-CoreConcepts/README.md).

## Poslužitelj

Lokalni proces ili udaljena usluga koja izlaže MCP mogućnosti, kao što su alati,
resursi i upiti. Poslužitelj kalkulatora može ponuditi `add` alat bez pokretanja
LLM-a. Isprobajte [prvi poslužitelj](../03-GettingStarted/01-first-server/README.md).

## Veliki jezični model (LLM)

Model koji obrađuje i generira jezik. Aplikacija može LLM-u dati opise alata
i zatražiti da predloži pozive. Aplikacija i dalje upravlja
izvršavanjem i određuje koji se rezultati dijele s modelom.

## Agent

Tijek rada aplikacije koji koristi model za odabir radnji potrebnih za postizanje cilja.
Agent može koristiti MCP alate, no MCP ne definira njegov ciklus planiranja niti mu
automatski daje dopuštenje za djelovanje.

## Alat

Imenovana operacija koju klijent može pozvati sa strukturiranim argumentima, primjerice
`add(a, b)` ili pretraživanje dokumenata. Alati mogu imati nuspojave. Ulazna shema
opisuje valjane argumente; ona ne daje dopuštenje za njihovo izvršavanje.

## Resurs

Podaci koje poslužitelj izlaže putem URI-ja, primjerice dokument ili shema baze podataka.
Predložak resursa opisuje skup URI-jeva s parametrima. Poznavanje URI-ja
resursa ne daje pristup njegovu sadržaju.

## Upit

U uobičajenoj upotrebi umjetne inteligencije, unos ili upute koje se daju modelu. MCP **upit**
predložak je poruke za višekratnu upotrebu koji poslužitelj pruža, a klijent ga može dohvatiti,
po želji uz argumente. Dohvaćanje upita samo po sebi ne poziva model.
Usporedite [alate, resurse i upite](../04-PracticalImplementation/README.md).

## Kontekst

Informacije koje se daju kako bi model ili aplikacija mogli obaviti zadatak, primjerice
izvadak iz dokumenta ili rezultat alata. Kontekstu se ne može automatski vjerovati i
on ne nadjačava dozvole. Istražite
[izričiti kontekst](../05-AdvancedTopics/mcp-root-contexts/README.md).

## Prijenos

Mehanizam kojim se prenose poruke protokola. MCP definira povezivanja stdio i Streamable
HTTP; oba prenose istu semantiku osnovnih poruka. Pogledajte službeni pregled
[prijenosa](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports).

## stdio

Standardni ulaz i standardni izlaz, koji se upotrebljavaju za razmjenu poruka s
podprocesom koji pokreće klijent. Dijagnostičke zapise šaljite na standardni izlaz za pogreške, (`stderr`),
a ne na standardni izlaz protokola (`stdout`). Isprobajte lekciju o
[stdio](../03-GettingStarted/05-stdio-server/README.md).

## Streamable HTTP

Standardni HTTP prijenos za MCP. Svaka poruka šalje se HTTP POST zahtjevom MCP-ovoj
krajnjoj točki; odgovor može biti JSON ili SSE tok ograničen na zahtjev. Nije
potrebna MCP sesija protokola. Isprobajte
[HTTP streaming](../03-GettingStarted/06-http-streaming/README.md).

## Događaji koje šalje poslužitelj (SSE)

Format HTTP odgovora za strujanje događaja s poslužitelja. Streamable HTTP
može koristiti SSE uokvirivanje; to nije isto što i zastarjeli prijenos HTTP+SSE.
SSE odgovor ne dokazuje da model struji generirani tekst.

## JSON-RPC

Strukturirani format poruka za zahtjeve, odgovore, pogreške i obavijesti.
MCP koristi JSON-RPC 2.0. Zahtjev ima ID kako bi se mogao povezati s odgovorom;
obavijest ne traži odgovor.

## Shema

Strojno čitljiv opis strukture podataka. Sheme ulaza alata koriste
JSON Schema za opisivanje argumenata, kao što su obavezna svojstva i vrste brojeva.
Provjerom valjanosti utvrđuje se oblik, a ne je li operacija autorizirana.

## Komplet za razvoj softvera (SDK)

Biblioteka i prateći alati za implementaciju klijenta ili poslužitelja u
programskom jeziku. Verzije paketa SDK-a i revizije specifikacije MCP-a
različiti su identifikatori. Zasebno provjerite ovisnosti primjera i podržanu
reviziju protokola u odjeljku [Početak rada](../03-GettingStarted/README.md).

## Otkrivanje

Pronalaženje verzija i mogućnosti koje poslužitelj oglašava putem
`server/discover`. Otkrivanje nije provjera autentičnosti, a oglašena podrška ne znači da
imate dopuštenje za pozivanje alata. Pogledajte odjeljak
[otkrivanje poslužitelja](https://modelcontextprotocol.io/specification/2026-07-28/server/discover).

## Mogućnost

Izjava da klijent ili poslužitelj podržava neku značajku. Klijenti uključuju svoje
mogućnosti u svaki zahtjev, a poslužitelji ih oglašavaju putem otkrivanja.
Za neobaveznu značajku potrebna je odgovarajuća podrška na obje strane.
Pogledajte službeni odjeljak [arhitektura](https://modelcontextprotocol.io/specification/2026-07-28/architecture).

## Metapodaci zahtjeva

Informacije o protokolu koje se prenose u poljima `_meta` zahtjeva, uključujući njegovu
verziju i mogućnosti klijenta. Streamable HTTP prenosi odabrana polja i u zaglavljima.
Metapodaci nisu dokaz identiteta pozivatelja.

## Vrsta rezultata

Polje `resultType` koje označava vrstu uspješnog rezultata protokola,
kao što su `complete` ili `input_required`. Pogreška JSON-RPC-a zaseban je odgovor
s pogreškom, a ne uspješan rezultat. Saznajte više u
[lekciji o značajkama protokola](../05-AdvancedTopics/mcp-protocol-features/README.md).

## Bez stanja

Svaki je zahtjev protokola samostalan i ne oslanja se na raniju
rukovanja za inicijalizaciju ili sesiju protokola. Aplikacije i dalje mogu izričito upravljati
stanjem, primjerice putem autoriziranih identifikatora. To što sustav nema stanje ne
znači da se svaka operacija može ponavljati ili da ju je sigurno ponovno pokušati.

## Traženje unosa

Način na koji poslužitelj može zatražiti dodatni unos korisnika u sklopu odgovora.
Domaćin prikazuje zahtjev i prikuplja odobreni unos. U trenutačnom
protokolu koristi se obrazac MRTR, a ne neželjeni povratni poziv poslužitelja.

## Zahtjevi s više povratnih putovanja (MRTR)

Obrazac u kojem poslužitelj vraća `input_required`, klijent dohvaća
zatraženi unos, a zatim ponovno šalje operaciju s odgovorima na unos
i neprozirnim stanjem zahtjeva. Novi zahtjev i dalje mora biti autoriziran.
Pogledajte službenu [definiciju MRTR-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).

## Proširenje

Neobvezni dodatak MCP-u za koji je potrebna izričita podrška u mogućnostima.
Proširenja nisu automatski dostupna na svakom domaćinu ili poslužitelju.
Primjeri uključuju Tasks i MCP Apps; pogledajte pregled
[specifikacije](https://modelcontextprotocol.io/specification/2026-07-28).

## Zadatak

U neobaveznom proširenju Tasks, dugotrajna operacija prikazana je pomoću
identifikatora koji klijent može upotrijebiti za provjeru napretka i dohvaćanje ishoda.
To nije isto što i običan poziv alata ili vježba u nastavnom programu.
Prije upotrebe proširenja pročitajte [osnovne koncepte](../01-CoreConcepts/README.md) .

## Provjera autentičnosti

Utvrđivanje tko ili što šalje zahtjev. Primjerice, provjerom vjerodajnice
može se utvrditi identitet pozivatelja. To se razlikuje od odluke o tome
koju određenu operaciju taj identitet smije izvršiti.

## Autorizacija

Odlučivanje o tome čemu autentificirani pozivatelj smije pristupiti ili što smije učiniti. Primijenite je na svaku
operaciju i zatraženi resurs, a ne samo prilikom povezivanja.
Započnite s temom [sigurnost MCP-a](../02-Security/README.md).

## OAuth

Okvir za delegirani pristup pomoću pristupnih tokena. U HTTP tijeku
autorizacije MCP-a MCP poslužitelj zaštićeni je poslužitelj resursa, a MCP
klijent dohvaća tokene od poslužitelja autorizacije. Sam OAuth nije protokol za
prijavu korisnika; OpenID Connect dodaje sloj identiteta.
Pogledajte [autorizaciju MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [vježbu o OAuthu](../05-AdvancedTopics/mcp-oauth2-demo/README.md).

## Pristupni token

Vjerodajnica koja se predočuje zaštićenoj usluzi. Poslužitelj mora provjeriti
token, uključujući njegova izdavatelja, namijenjenu publiku, rok valjanosti i primjenjiva
dopuštenja. Nikad ne bilježite tokene niti ih kao prečac prosljeđujte
drugoj usluzi ako su namijenjeni nekoj drugoj usluzi.

## Opseg

Imenovano dopuštenje zatraženo ili dodijeljeno tijekom tijeka autorizacije.
Opseg ograničava pristup; ne zamjenjuje provjere pojedinačnih podataka ili
operacija. Zatražite samo potrebna dopuštenja.

## Dokazni ključ za razmjenu koda (PKCE)

Zaštita za OAuth koja povezuje razmjenu autorizacijskog koda s
tajnom koju generira klijent, a naziva se verifikator koda. Zahtjev za autorizaciju šalje
izvedeni izazov; zahtjev za token dokazuje poznavanje verifikatora.
Autorizacija MCP-a koristi metodu izazova S256.

## JSON Web Token (JWT)

Format za prikazivanje tvrdnji, koji se često upotrebljava za pristupne tokene. Potpisanom JWT-u
ne može se vjerovati samo zato što se može dekodirati: prije prihvaćanja provjerite njegov potpis, izdavatelja,
publiku, rok valjanosti i primjenjiva dopuštenja.
Pogledajte [jednostavnu provjeru autentičnosti](../03-GettingStarted/11-simple-auth/README.md).

## Dokument metapodataka ID-a klijenta (CIMD)

Dokument metapodataka klijenta dohvaćen putem HTTPS URL-a koji služi kao ID klijenta.
Poslužitelj autorizacije provjerava dokument i njegove registrirane lokacije za
preusmjeravanje. Dokument opisuje klijenta; ne daje pristup podacima.
Pogledajte [autorizaciju MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Dinamička registracija klijenta (DCR)

Mehanizam OAutha za programsku registraciju klijenta. DCR je zastario
u MCP-u 2026-07-28; za nove integracije treba upotrijebiti dokumente metapodataka ID-a klijenta
ili prethodnu registraciju, ovisno o slučaju. Uzorak
[za usporedbu](../02-Security/samples/cimd-dcr-auth/README.md)
zadržava naslijeđeni način rada radi učenja, a ne kao zadani za nove projekte.

## Umetanje upita

Nepouzdan sadržaj koji pokušava odvratiti model ili aplikaciju od
predviđenih uputa. Dohvaćena stranica ili rezultat alata može sadržavati takav
sadržaj. Vanjski tekst tretirajte kao podatke, a dopuštenja provodite izvan modela.
Istražite [sigurnosne kontrole](../02-Security/mcp-security-controls.md).

## Napomena o alatu

Metapodaci koji upućuju na svojstva alata, primjerice `readOnlyHint`, `destructiveHint`ili
`idempotentHint`. Napomene pomažu klijentu objasniti pozive ili upravljati njima; one nisu
sigurnosna zaštita ni dokaz da je alat siguran.

## Straničenje

Vraćanje ograničenog dijela popisa s pokazivačem za dohvaćanje sljedeće stranice.
Time se ograničava veličina odgovora, a klijentima omogućuje da ostatak dohvaćaju po potrebi.
Isprobajte [straničenje](../04-PracticalImplementation/pagination/README.md).

## Generiranje prošireno dohvaćanjem (RAG)

Obrazac aplikacije koji dohvaća relevantne informacije i prosljeđuje ih
modelu prije generiranja odgovora. MCP može izložiti alate ili podatke za dohvaćanje,
ali ne definira niti jamči kvalitetu RAG postupka.
Istražite [vježbe s bazama podataka i RAG-om](../11-MCPServerHandsOnLabs/README.md).

## Ugradnja

Numerički prikaz sadržaja koji se upotrebljava za postupke kao što je pretraživanje
sličnosti. Sličnost nije dokaz točnosti niti dopuštenja za pristup rezultatu.
Isprobajte [semantičko pretraživanje](../11-MCPServerHandsOnLabs/07-Semantic-Search/README.md).

## Korijeni

Zastarjela značajka MCP-a za opisivanje relevantnih lokacija datotečnog sustava.
Korijeni su bili informativni, a ne granica kontrole pristupa. Za nove projekte proslijedite
odobrene putanje putem argumenata alata, URI-jeva resursa ili konfiguracije poslužitelja
i neovisno provodite kontrolu pristupa.

## Uzorkovanje

Zastarjela značajka MCP-a putem koje je poslužitelj mogao zatražiti generiranje modela
od klijenta. To ne znači da je uobičajeno generiranje modela zastarjelo.
Za nove integracije na strani poslužitelja upotrijebite izričito ovlašteni API
davatelja modela; pogledajte [izravno generiranje putem davatelja](../05-AdvancedTopics/mcp-sampling/README.md).
Službeni [registar zastarjelih značajki](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
razlikuje zastarjele značajke od uklonjenih.

## Foundry Toolkit

Microsoft Foundry Toolkit za Visual Studio Code: proširenje za izradu
i testiranje agenata, modela i MCP poslužitelja u uređivaču. To je
razvojni alat, a ne MCP krajnja točka, iako može generirati početni kod
za [Foundry Toolbox](#foundry-toolbox). To nije [MCP most](#mcp-bridge).
Isprobajte [lekciju Foundry Toolkita](../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
ili pročitajte [pregled na Learnu](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code).

## Foundry Toolbox

Upravljana MCP krajnja točka u projektu Microsoft Foundry. Agentima pruža jednu
krajnju točku za mnoge alate, kao što su MCP poslužitelji, OpenAPI, A2A i web-pretraživanje,
a zahtijeva Azure (resurse koji se naplaćuju). Alat označen `require_approval=always`
ne blokira `tools/call`; kod agenta mora prvo zatražiti dopuštenje korisnika.
Kompatibilnost s MCP-om 2026-07-28 nije testirana
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
Usporedite [Foundry Toolkit](#foundry-toolkit) i [MCP most](#mcp-bridge), ili
pročitajte [pregled Toolboxa](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview).

## MCP most

U ovom tečaju, kod hosta nudi alate MCP poslužitelja Foundry agentu
kao funkcijske alate. Host provjerava popis dopuštenih alata, traži vaše odobrenje za svaki
poziv, izvršava ga pomoću MCP klijenta i vraća rezultat. To je obrazac iz tečaja,
a ne Microsoftov proizvod, i razlikuje se od
[Foundry Toolboxa](#foundry-toolbox) i [Foundry Toolkita](#foundry-toolkit).
Pogledajte [lekciju 5.13](../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
i [pozivanje funkcija u Foundryju](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).

## Nastavite učiti

Vratite se na [put učenja u pet faza](../study_guide.md#five-stage-learning-path)
ili [osnovne koncepte](../01-CoreConcepts/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->