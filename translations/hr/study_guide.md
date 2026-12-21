# Vodič za učenje MCP-a za početnike

Prođite pet faza, od razumijevanja MCP-a do izrade, zaštite i primjene
vlastite integracije. Započnite s [glavnim README-om](./README.md), poslužite se
donjom mapom lekcija za planiranje učenja, a
[pojmovnik](./00-Introduction/glossary.md) držite pri ruci za nepoznate pojmove.

Ova lekcija odnosi se na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Specifikacija i poveznice na kurikulum provjerene su
3. prosinca 2026. Ciljana revizija lekcije ne jamči da je podržavaju svi
vanjski poslužitelji ili servisi; slijedite napomene o kompatibilnosti za tu lekciju.

## Odaberite svoj put

- **Novi ste u MCP-u:** Započnite s [Razumijevanje](#stage-1-understand), a zatim dovršite
  [Izradu](#stage-2-build), [Zaštitu](#stage-3-secure)i
  [Primjenu](#stage-4-apply) prije nego što odaberete temu [Daljnjeg istraživanja](#stage-5-go-further) .
- **Neobavezni ubrzani put:** [00](./00-Introduction/README.md) ->
  [01](./01-CoreConcepts/README.md) ->
  [03.01](./03-GettingStarted/01-first-server/README.md) ->
  [03.02](./03-GettingStarted/02-client/README.md) ->
  [03.13](./03-GettingStarted/13-mcp-inspector/README.md) ->
  [02](./02-Security/README.md).
  **Procijenjeno trajanje: 180–345 minuta (otprilike 3–6 sati), bez vremena za postavljanje.** Ovaj put
  preskače lekcije izrade; vratite im se u [2. fazi](#stage-2-build) prije nego što se
  oslonite na LLM klijente, integracije domaćina ili udaljene prijenose.
- **Već ste izradili lokalni poslužitelj:** Provjerite kontrolne točke Razumijevanja i Izrade,
  a zatim započnite sa Zaštitom. Odaberite jedan jezik, a ne svaku implementaciju.
- **Istražujete bez pristupa oblaku:** Prođite Razumijevanje i vježbe za lokalni
  poslužitelj/i klijent u dijelu Izrada. Vježbe za pružatelje modela, pružatelje identiteta i
  implementaciju imaju zasebne preduvjete; nemojte nabavljati servise
  samo da biste čitali kurikulum.

## Prije početka

Za Razumijevanje vam nije potrebno prethodno iskustvo s MCP-om ni račun za oblak. Za Izradu trebate biti vješti u
uređivanju datoteke i pokretanju naredbe u terminalu na jednom podržanom jeziku.
Poslužite se uputama [Početak rada](./03-GettingStarted/README.md) kako biste pripremili okruženje za izvođenje
tog jezika, upravitelj paketa i uređivač. Svaki ogledni README sadrži vlastite
ovisnosti i naredbe.

Domaćin [host](./00-Introduction/glossary.md#host) upravlja pristupom modelu i dozvolama;
njegovi [klijenti](./00-Introduction/glossary.md#client) komuniciraju s
[poslužiteljima](./00-Introduction/glossary.md#server). Model može predložiti
[poziv alata](./00-Introduction/glossary.md#tool) , no nije MCP klijent.
Započnite s lokalnim kalkulatorom prije povezivanja stvarnih podataka ili alata koji mogu zapisivati podatke.

**Razine opisuju potrebne početne vještine:** Početnička razina znači da još niste radili s MCP-om;
srednja razina znači da možete izraditi i pregledati lokalni alat; napredna razina znači da ga možete i
testirati te objasniti granice autorizacije.

**Sva su vremena procjene za planiranje, a ne izmjerena vremena dovršetka.** Predvidite
20–40 minuta za čitanje koncepta ili studije slučaja, 45–90 minuta za uobičajenu
praktičnu lekciju i 60–120 minuta za naprednu integraciju. Iznimke su
navedene u nastavku. Procjene ne uključuju instalaciju okruženja za izvođenje, preuzimanja, postavljanje usluga u oblaku
ni otklanjanje poteškoća. Navigacijski indeksi i alternativna rješenja na drugim jezicima
nisu dodatne lekcije s procijenjenim trajanjem.

## Put učenja u pet faza

| Faza | Cilj | Spremni ste nastaviti kada možete... |
| --- | --- | --- |
| [1. Razumijevanje](#stage-1-understand) | Objasniti protokol i njegove granice | Razlikovati domaćina, klijenta, poslužitelj, alat, resurs i upit. |
| [2. Izrada](#stage-2-build) | Pokrenuti i pregledati lokalni poslužitelj i klijent | Pozvati alat, pregledati njegove argumente i rezultat te objasniti prijenos. |
| [3. Zaštita](#stage-3-secure) | Zaštititi pristup prije dijeljenja integracije | Razlikovati autentifikaciju od autorizacije i odbiti neovlaštenu operaciju. |
| [4. Primjena](#stage-4-apply) | Testirati i koristiti integraciju u stvarnom scenariju | Pokazati uspješno testiranje, objasniti pogrešku i obrazložiti kontrole implementacije. |
| [5. Daljnje istraživanje](#stage-5-go-further) | Odabrati specijalizaciju ili dati doprinos | Dovršiti odabrani smjer i dokumentirati njegove pretpostavke i ograničenja. |

Svaka lekcija pripada jednoj **matičnoj fazi** u nastavku. Brojevi mapa ostaju nepromijenjeni:
redoslijed učenja ne odgovara jednostavno redoslijedu direktorija. Pomoćni primjeri i rješenja
u README-ovima pripadaju istoj fazi kao i nadređena lekcija. Reference i
pojmovnik mogu se ponovno pregledati u bilo kojoj fazi.

## 1. faza: Razumijevanje

**Početna razina:** Nije potrebno iskustvo s MCP-om. **Razina:** Početnička.
Čitajte ovim redoslijedom; pojmovnik koristite kao referencu, a ne kao gradivo za učenje napamet.

| Redoslijed | Lekcija | Procijenjeno trajanje |
| --- | --- | --- |
| 1 | [00 Uvod](./00-Introduction/README.md) | 20–40 min |
| 2 | [01 Osnovni pojmovi](./01-CoreConcepts/README.md) | 20–40 min |
| 3 | [Specifikacija 2026-07-28](./01-CoreConcepts/mcp-2026-07-28.md) | 20–40 min |

**Kontrolna točka:** Opišite kako domaćin koristi klijent za pozivanje poslužitelja i navedite
po jedan primjer za [resurs](./00-Introduction/glossary.md#resource),
[predložak upita](./00-Introduction/glossary.md#prompt), i alat. Objasnite zašto opis alata
ne daje dozvolu za njegovo izvršavanje. Nastavite na Izradu.

## 2. faza: Izrada

**Početna razina:** Uspješno prošli kontrolnu točku Razumijevanja i konfigurirali jedno programsko okruženje.
**Razina:** Početnička. Započnite s
[postavljanjem okruženja](./03-GettingStarted/README.md), a zatim slijedite osnovni redoslijed.
Za LLM klijent potrebna je konfiguracija pružatelja usluge opisana u toj lekciji;
nemojte stavljati vjerodajnice u izvorne datoteke.

| Redoslijed | Lekcija | Procijenjeno trajanje |
| --- | --- | --- |
| 1 | [03.01 Vaš prvi poslužitelj](./03-GettingStarted/01-first-server/README.md) | 45–90 min |
| 2 | [03.02 Klijent](./03-GettingStarted/02-client/README.md) | 45–90 min |
| 3 | [03.03 Klijent s LLM-om](./03-GettingStarted/03-llm-client/README.md) | 45–90 min |
| 4 | [03.04 Integracija s VS Codeom](./03-GettingStarted/04-vscode/README.md) | 45–90 min |
| 5 | [03.05 stdio prijenos](./03-GettingStarted/05-stdio-server/README.md) | 45–90 min |
| 6 | [03.06 Streamable HTTP](./03-GettingStarted/06-http-streaming/README.md) | 45–90 min |
| 7 | [03.13 MCP Inspector](./03-GettingStarted/13-mcp-inspector/README.md) | 30–45 min |
| Neobavezno | [03.07 Microsoft Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) | 45–90 min |
| Neobavezno | [03.12 Konfiguriranje domaćina MCP-a](./03-GettingStarted/12-mcp-hosts/README.md) | 45–90 min |
| Neobavezno – potreban je oblak | [03.16 Što je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (Azure, plaćeni resursi) | 30–45 min |

Za 03.02, [cjeloviti primjeri klijenta](./03-GettingStarted/02-client/complete_examples.md)
neobavezni su pomoćni materijali, a ne još jedan vremenski ograničen korak u osnovnom planu.

Neobavezne su lekcije alternativna praksa s alatima/domaćina, a ne preduvjeti
za sve kasnije lekcije. Provjerite navedene zahtjeve za uređivač i račun.
Ako nemate račun kod pružatelja modela, najprije dovršite rad s lokalnim poslužiteljem/i klijentom
te prijenosom, a LLM vježbi vratite se poslije.

Za Inspector koristite zakrpano izdanje 2.18.0 i odaberite suvremeni protokol.
Ako ta verzija nije dostupna u vašem registru,
[vodič za Inspector](./03-GettingStarted/13-mcp-inspector/README.md) sadrži poveznicu na
alternativni CLI izgrađen iz izvornog koda. Nemojte umjesto njega koristiti zahvaćeno izdanje 2.17.0.

**Kontrolna točka:** Pozovite kalkulator putem klijenta, pregledajte rezultat
i objasnite razliku između [stdio](./00-Introduction/glossary.md#stdio) i
[Streamable HTTP](./00-Introduction/glossary.md#streamable-http).
Ako vam je korisno, sada isprobajte lokalne provjere iz lekcije [03.08 Testiranje](./03-GettingStarted/08-testing/README.md)
; njezina je matična faza Primjena. Primjere bez autentifikacije koristite lokalno,
a zatim prije korištenja osjetljivih podataka ili dijeljenja poslužitelja nastavite na Zaštitu.

## 3. faza: Zaštita

**Početna razina:** Uspješno prošli kontrolnu točku Izrade. **Razina:** Srednja za praktični rad;
pregled sigurnosti prikladan je i za početnike. Pomoćna štiva imaju
vlastite razine navedene u nastavku.
Pročitajte pregled prije dodavanja vjerodajnica u aplikaciju.

| Redoslijed | Lekcija | Procijenjeno trajanje |
| --- | --- | --- |
| 1 | [02 Pregled sigurnosti](./02-Security/README.md) | 20–40 min |
| 2 | [03.11 Jednostavna autentifikacija](./03-GettingStarted/11-simple-auth/README.md) | 60–120 min |
| 3 | [05 Autorizacija OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | 60–120 min |
| 4 | [05 Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md) | 60–120 min |

Vježba s Entra ID-om zahtijeva konfiguraciju aplikacije/za klijenta opisanu u njezinu
README-u. Ako nemate potreban pristup, proučite dizajn bez postavljanja resursa.
Osnovna autentifikacija ili samostalna demonstracija
[JWT-a](./00-Introduction/glossary.md#json-web-token-jwt) nije zamjena
za HTTP tijek autorizacije MCP-a.

Po potrebi koristite ova pomoćna štiva; sva pripadaju fazi Zaštita. Kontrolni popisi za poduzeća
neobavezne su reference, a ne preduvjeti za prvi lokalni poslužitelj.

| Štivo ili vježba | Razina | Procijenjeno trajanje |
| --- | --- | --- |
| [Najbolje sigurnosne prakse](./02-Security/mcp-security-best-practices.md) | Srednja do napredna | 30 min |
| [Sigurnosne kontrole](./02-Security/mcp-security-controls.md) | Napredna | 40 min |
| [Brzi pregled najboljih praksi](./02-Security/mcp-best-practices.md) | Srednja | 30 min |
| [Osnove usluge Azure Content Safety](./02-Security/azure-content-safety.md) | Početna do srednja | 20 min |
| [Implementacija usluge Azure Content Safety](./02-Security/azure-content-safety-implementation.md) (referenca za dizajn) | Srednja | 20 min |
| [Usporedba CIMD-a i naslijeđenog DCR-a](./02-Security/samples/cimd-dcr-auth/README.md) | Napredna | 60–120 min |

[CIMD](./00-Introduction/glossary.md#client-id-metadata-document-cimd) opisuje
metapodatke klijenta; [DCR](./00-Introduction/glossary.md#dynamic-client-registration-dcr)
zastarjela je alternativa za registraciju.

**Kontrolna točka:** Objasnite razliku između [autentifikacije](./00-Introduction/glossary.md#authentication)
i [autorizacije](./00-Introduction/glossary.md#authorization), odredite
za koju je uslugu namijenjen pristupni token i pokažite odbijanje
neovlaštenog zahtjeva u lokalnoj vježbi. Lekcije o OAuthu i Entra ID-u nalaze se
ovdje iako su pohranjene u modulu 05. Ponovno ih pregledajte prije lekcije o
implementaciji i svake integracije iz smjera Daljnje istraživanje koja ovisi o identitetu.

## 4. faza: Primjena

**Početna razina:** Uspješno prošli kontrolnu točku Zaštite. **Razina:** Srednja.
Vratite se u modul 03 radi testiranja i implementacije, zatim primijenite te vještine u
modulu 04, proučite pouzdanost u modulu 08 i odaberite studiju slučaja iz modula 09.
Implementacija zahtijeva preduvjete specifične za platformu, navedene u lekciji, te može
uzrokovati troškove; dizajn implementacije nije dokaz da je okruženje spremno.

| Redoslijed | Lekcija | Procijenjeno trajanje |
| --- | --- | --- |
| 1 | [03.08 Testiranje](./03-GettingStarted/08-testing/README.md) | 45–90 min |
| 2 | [03.09 Implementacija](./03-GettingStarted/09-deployment/README.md) | 60–120 min |
| 3 | [04 Praktična implementacija](./04-PracticalImplementation/README.md) | 60–120 min |
| 4 | [04 Paginacija](./04-PracticalImplementation/pagination/README.md) | 45–90 min |
| Neobavezna vježba | [04 Predmemoriranje](./04-PracticalImplementation/caching/README.md) | 30–45 min |
| 5 | [08 Najbolje prakse](./08-BestPractices/README.md) | 20–40 min |
| Neobavezna vježba | [08 Pomoćni procesi za pouzdanost](./08-BestPractices/reliability-sidecars/README.md) | 60–120 min |
| Neobavezna vježba | [08 Dizajn alata](./08-BestPractices/tool-design/README.md) | 60–90 min |
| 6 | [09 Pregled studija slučaja](./09-CaseStudy/README.md) | 20–40 min |

Odaberite studiju slučaja nakon osnovnih vježbi. Riječ je o alternativama, a ne o
zahtjevu da implementirate svaki navedeni servis:

| Studija slučaja | Procijenjeno trajanje |
| --- | --- |
| [Putničke agencije](./09-CaseStudy/travelagentsample.md) | 20–40 min |
| [Azure DevOps i YouTube](./09-CaseStudy/UpdateADOItemsFromYT.md) | 20–40 min |
| [Dohvaćanje dokumentacije, planovi učenja i integracija s uređivačem](./09-CaseStudy/docs-mcp/README.md) | 45–90 min |
| [Azure API Management](./09-CaseStudy/apimsample.md) | 20–40 min |
| [GitHub MCP Registry](./09-CaseStudy/README.md#7-github-mcp-registry--accelerating-agentic-integration) | 20–40 min |
| [Objavljivanje na društvenim mrežama](./09-CaseStudy/publora-social-publishing.md) | 20–40 min |

**Kontrolna točka:** Pokrenite provjere za odabrani primjer, objasnite jedan očekivani
neuspjeh i utvrdite njegove zahtjeve za vanjskim uslugama i dozvolama.
Prije dijeljenja vratite se na stavku Secure i ponovite Testing nakon promjena konfiguracije.
Nastavite s granom Go further; ne morate dovršiti svaku granu.

## Faza 5: Go further

**Ulazna točka:** Primijenite kontrolnu točku i preduvjete navedene u nastavku za granu.
Odaberite teme koje podupiru vaš cilj umjesto da napredne lekcije čitate
redoslijedom u direktoriju. Kazalo [naprednih tema](./05-AdvancedTopics/README.md)
i [kazalo primjera](./05-AdvancedTopics/samples/README.md) povezuju štivo s njihovim
implementacijama. OAuth i Entra i dalje su dio stavke Secure.

### Proširite svoju implementaciju

**Razina:** Napredno. Kao polazište upotrijebite lokalni poslužitelj koji ste testirali.
Za teme koje ovise o pružatelju potrebni su vjerodajnice i resursi navedeni u svakoj
lekciji; izravno generiranje kod pružatelja nije zastarjela značajka MCP Sampling.
Za vježbu izravnog generiranja odaberite podržanu implementaciju kompatibilnu
s API-jem Responses i postavkama reasoning-effort. Provjerite preduvjete i troškove lekcije;
za lokalne testove nije potreban račun u oblaku.

| Lekcija | Dodatni preduvjet ili fokus | Procijenjeno vrijeme |
| --- | --- | --- |
| [03.10 Napredna upotreba poslužitelja](./03-GettingStarted/10-advanced/README.md) | Alati, resursi i upiti | 60–120 min |
| [03.14 Zatražite unos od korisnika ili modela (premješteno)](./03-GettingStarted/14-sampling/README.md) | Zadržano za stare oznake; vodi na 3.18 (zatražite unos od korisnika) i 5.6 ili 3.3 (zatražite unos od modela) | 5 min |
| [03.15 MCP Apps](./03-GettingStarted/15-mcp-apps/README.md) | Kompatibilno okruženje s podrškom za Apps | 60–120 min |
| [03.16 Što je Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md) (neobavezno – potreban je oblak) | Pretplata na Azure i projekt Foundry s alatom toolbox (plaćeni resursi) | 30–45 min |
| [03.17 Stateless zahtjevi i eksplicitni identifikatori](./03-GettingStarted/17-stateless-core/README.md) | Prve lekcije o poslužitelju/i klijentu; Python, TypeScript ili C# (priključci za Java i Rust obrađuju samo osnovnu razmjenu); nije potrebna ovisnost o oblaku | 45–60 min |
| [03.18 Višekružni unos korisnika](./03-GettingStarted/18-multi-round-trip/README.md) | Stateless zahtjevi; Python, TypeScript ili C#; neosjetljivi lokalni unos; način rada URL u Pythonu, uz klijent za usklađenost načina URL u Javi | 45–60 min |
| [03.19 Pretplate i događaji promjena](./03-GettingStarted/19-subscriptions/README.md) | Stateless zahtjevi i vježba predmemoriranja; samo Python; nije potrebna ovisnost o oblaku | 30–45 min |
| [03.20 Migrirajte peer iz studenog i dokažite koji se protokol koristio](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Stateless zahtjevi; vježba u Pythonu, uz kartice za migraciju za Python, TypeScript, C#, Javu i Rust; nije potrebna ovisnost o oblaku | 60–75 min |
| [05 Integracija s Azureom](./05-AdvancedTopics/mcp-integration/README.md) | Konfiguracija Azurea za rad uživo | 60–120 min |
| [05 Multimodalnost](./05-AdvancedTopics/mcp-multi-modality/README.md) | Podrška/pružatelja modela za odabrane medije | 60–120 min |
| [05 Dodatak o dizajnu implementacije OAuth](./05-AdvancedTopics/mcp-oauth2-demo/apimoauth.md) (neobavezno) | [Lokalna lekcija o OAuthu](./05-AdvancedTopics/mcp-oauth2-demo/README.md) i [studije slučaja](./09-CaseStudy/README.md) | 60–120 min |
| [05 Eksplicitni kontekst](./05-AdvancedTopics/mcp-root-contexts/README.md) | URI-ji resursa i autorizacija | 60–120 min |
| [05 Usmjeravanje](./05-AdvancedTopics/mcp-routing/README.md) | Obrada zahtjeva i sheme alata | 60–120 min |
| [05 Izravan poziv modela](./05-AdvancedTopics/mcp-sampling/README.md) | Eksplicitna konfiguracija pružatelja modela, ograničenja troškova i pristanak | 60–120 min |
| [05 Skaliranje](./05-AdvancedTopics/mcp-scaling/README.md) | Primijenite lekcije o pouzdanosti i implementaciji | 60–120 min |
| [05 Ojačavanje sigurnosti](./05-AdvancedTopics/mcp-security/README.md) | Najprije ponovite Secure | 60–120 min |
| [05 Primjer alata za pretraživanje weba](./05-AdvancedTopics/web-search-mcp/README.md) | Vjerodajnice za SerpAPI za pretraživanje uživo | 60–120 min |
| [05 Strujanje u stvarnom vremenu](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Streamable HTTP i otkazivanje | 60–120 min |
| [05 Pretraživanje u stvarnom vremenu](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Tijek rada pretraživanja i obrada rezultata | 60–120 min |
| [05 Integracija agenta Foundry](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Konfiguracija Foundryja za integraciju uživo | 60–120 min |
| [05 Inženjering konteksta](./05-AdvancedTopics/mcp-contextengineering/README.md) | Eksplicitni kontekst i rezultati alata | 60–120 min |
| [05 Prilagođeni prijenosi](./05-AdvancedTopics/mcp-transport/README.md) | Standardni prijenosi i JSON-RPC | 60–120 min |
| [05 Značajke protokola](./05-AdvancedTopics/mcp-protocol-features/README.md) | Otkrivanje, metapodaci i pogreške | 60–120 min |
| [05 Adverzarno rezoniranje s više agenata](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Orkestracija agenata i ograničen pristup alatima | 60–120 min |
| [05.18 Agent s hostingom i Foundry Toolboxom](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) (neobavezno – potreban je oblak) | Lekcija 03.16; pretplata na Azure, projekt Foundry s alatom toolbox i implementirani model (plaćeni resursi); samo Python ili .NET | 60–90 min |
| [05.19 Beta proširenja: Skills, Server Cards i Events](./05-AdvancedTopics/mcp-beta-extensions/README.md) (izborno) | Značajke protokola; samo Python; lokalni primjer Events u načinu rada poll | 45–60 min |
| [05.20 Proširenje Tasks: vrati zadatak, a ne obećanje](./05-AdvancedTopics/mcp-tasks/README.md) | Značajke protokola; Python ili C#; lokalno spremište zadataka | 60–75 min |
| [05.21 Pravila pristupnika: autorizirajte zahtjev koji pristupnik doista prosljeđuje](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Stateless zahtjevi i osnove OAutha; Python ili TypeScript; lokalni izdavatelj; neobavezno pravilo APIM-a nije primijenjeno | 75–90 min |
| [05.22 Autentifikacija u poduzeću: tko je izdao ovaj token i kome je namijenjen?](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Osnove OAutha i [sigurnosna lekcija](./02-Security/README.md); Python ili TypeScript; samo lokalni izdavatelji, bez zakupnika Entra ili Okta | 60–90 min |

### Učite od zajednice

**Razina:** Srednje. Pripremite konkretno pitanje ili malu izmjenu za raspravu.
Pročitajte 06, a zatim 07; vodič za poslužitelj upotrijebite kao referencu, a ne kao preporuku
svake navedene integracije.

| Lekcija | Procijenjeno vrijeme |
| --- | --- |
| [06 Doprinosi zajednice](./06-CommunityContributions/README.md) | 20–40 min |
| [06 Otkrivanje nije isto što i povjerenje](./06-CommunityContributions/discover-vs-trust/README.md) | 45–60 min |
| [07 Lekcije iz ranog prihvaćanja](./07-LessonsfromEarlyAdoption/README.md) | 20–40 min |
| [07 Microsoftov vodič za MCP poslužitelje](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | 20–40 min |

### Izradite cjelovit tijek rada

**Razina:** Srednje. Slijedite
[preduvjete modula 10](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)
za Python, Git, uređivač i odabrane vježbe s preglednikom/i modelom.
Dovršite ove vježbe redom:

| Vježba | Procijenjeno vrijeme |
| --- | --- |
| [10.1 Istražite modele i agente](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | 45–90 min |
| [10.2 Povežite agenta preglednika](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | 45–90 min |
| [10.3 Izradite poslužitelj za vremensku prognozu](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | 45–90 min |
| [10.4 Automatizirajte tijek rada razvoja](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | 45–90 min |

### Dodajte dohvaćanje iz baze podataka

**Razina:** Napredno. Upotrijebite
[pregled vježbe za baze podataka i RAG](./11-MCPServerHandsOnLabs/README.md)
kako biste odabrali izvanmrežne vježbe ili konfigurirani PostgreSQL/rad na Azureu.
Učite [RAG](./00-Introduction/glossary.md#retrieval-augmented-generation-rag)
i [ugradnje](./00-Introduction/glossary.md#embedding) kao koncepte aplikacija,
a ne kao dodatne primitive MCP-a. Slijedite vježbe redom; zajedno čine jednu aplikaciju.

| Vježba | Procijenjeno vrijeme |
| --- | --- |
| [11.00 Uvod](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | 45–90 min |
| [11.01 Arhitektura](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | 45–90 min |
| [11.02 Sigurnost](./11-MCPServerHandsOnLabs/02-Security/README.md) | 45–90 min |
| [11.03 Postavljanje](./11-MCPServerHandsOnLabs/03-Setup/README.md) | 45–90 min |
| [11.04 Baza podataka](./11-MCPServerHandsOnLabs/04-Database/README.md) | 45–90 min |
| [11.05 MCP poslužitelj](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | 45–90 min |
| [11.06 Alati](./11-MCPServerHandsOnLabs/06-Tools/README.md) | 45–90 min |
| [11.07 Semantičko pretraživanje](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | 45–90 min |
| [11.08 Testiranje](./11-MCPServerHandsOnLabs/08-Testing/README.md) | 45–90 min |
| [11.09 VS Code](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | 45–90 min |
| [11.10 Implementacija](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | 45–90 min |
| [11.10 Izborno: dvije stvarne replike](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | 45–60 min |
| [11.11 Praćenje](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | 45–90 min |
| [11.12 Najbolji postupci](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | 45–90 min |

### Istražite drugo okruženje

**Razina:** Srednje. Upotrijebite
[pregled alata](./12-tooling/README.md) i prije povezivanja poslužitelja provjerite podržanu reviziju
protokola i model dozvola tog okruženja.

| Lekcija | Procijenjeno vrijeme |
| --- | --- |
| [12.01 MCP u aplikaciji GitHub Copilot](./12-tooling/01-copilot-app/README.md) | 45–90 min |

**Kontrolna točka:** Objasnite što dodaje odabrana grana, ponovite njezinu lokalnu
vježbu kad je dostupna i razlikujte lokalne testne podatke od ponašanja
pružatelja uživo. Vratite se na Testing i Secure kad god promijenite prijenose,
vjerodajnice, pristup podacima ili nuspojave.

## Nastavite učiti

Za definicije upotrijebite [pojmovnik](./00-Introduction/glossary.md) , za smjernice o protokolu
[službenu dokumentaciju MCP-a](https://modelcontextprotocol.io/) te za razvoj SDK-ova i specifikacije
organizaciju MCP na GitHubu [.](https://github.com/modelcontextprotocol)
Za doprinos manjim poboljšanjima slijedite

ove upute:
[Doprinosi zajednice](./06-CommunityContributions/README.md).
Nastavni program sadrži primjere specifične za pojedine jezike, ilustracije izvornog koda i
automatski generirane prijevode; za izmjene izvornog koda počnite engleskom lekcijom i njezinom oglednom
datotekom README.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->