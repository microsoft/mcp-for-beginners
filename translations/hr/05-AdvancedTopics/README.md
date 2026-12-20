# Napredne teme u MCP-u

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Primjeri za Python koriste **3.13.17** i službeni `mcp` SDK **2.3.0**.
OAuth primjer koristi Javu **25.0.5.1+2**, Spring AI **2.1.0**, i MCP Java
SDK **2.2.0**. Pogledajte [izvedive primjere](./samples/README.md) za sve verzije pružatelja
i [postavljanje OAutha](./mcp-oauth2-demo/README.md) za verzije Mavena i Spring Boota.

[![Napredni MCP: Sigurni, skalabilni i multimodalni AI agenti](../../../translated_images/hr/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Odaberite sliku za gledanje videozapisa lekcije.

Istražite multimodalnu integraciju, skalabilnost, sigurnost i poslovnu
integraciju u Model Context Protocol (MCP) aplikacijama.

## Gdje se ovaj modul uklapa

Brojevi modula ne označavaju redoslijed čitanja svake lekcije. Vratite se na ovaj
indeks na dva mjesta tijekom vođenog puta:

1. **Faza 3: autorizacija.** Dovršite [Sigurnost modula 02](../02-Security/README.md)
   i [jednostavnu provjeru autentičnosti](../03-GettingStarted/11-simple-auth/README.md).
   Zatim prođite kroz [OAuth](./mcp-oauth2-demo/README.md) i
   [Microsoft Entra ID](./mcp-security-entra/README.md), tim redoslijedom. Vratite se
   na [testiranje](../03-GettingStarted/08-testing/README.md) i implementaciju.
2. **Faza 5: napredne teme.** Nakon [modula 09](../09-CaseStudy/README.md),
   vratite se ovamo i odaberite druge lekcije prema svojim ciljevima. Započnite s
   [integracijom](./mcp-integration/README.md), ili odaberite temu iz tablice.

Lekcije o OAuthu i Entri srednje su razine; ostale su napredne.
Planirajte otprilike **60–120 minuta po lekciji**, , ne uključujući postavljanje, preuzimanja,
i dodjelu resursa u oblaku. Kazalo služi za navigaciju, a ne za vremensko planiranje lekcije.

## Pregled

Upotrijebite lokalne primjere kako biste naučili ponašanje protokola, a zatim zasebno procijenite identitet,
dostupnost usluge i kapacitet prije implementacije.

Izvršne lekcije koriste suvremeno otkrivanje i metapodatke za svaki zahtjev, bez
početnog rukovanja ili sesije protokola. Zastarjeli primjeri Roots i Sampling
zamijenjeni su eksplicitnim kontekstom i izravnim pozivima pružatelja.
Zadaci su neobavezno proširenje, a ne eksperimentalna značajka jezgre.
Zahtjev s više ciklusa razmjene (MRTR) omogućuje poslužitelju da zatraži dodatni unos i
klijentu da ponovi operaciju s odgovorom.

## Ishodi učenja

Do kraja ove lekcije moći ćete:

- Implementirati multimodalne mogućnosti unutar MCP okvira
- Dizajnirati skalabilne MCP arhitekture za scenarije visokih zahtjeva
- Primijeniti najbolje sigurnosne prakse usklađene s MCP sigurnosnim principima
- Integrirati MCP sa sustavima i okvirima poduzeća za AI
- Optimizirati izvedbu i pouzdanost u proizvodnim okruženjima

## Lekcije i ogledni projekti

| Veza | Naslov | Opis |
| ------ | ------- | ------------- |
| [5.1 Integracija s Azureom](./mcp-integration/README.md) | Integracija s Azureom | Saznajte kako integrirati svoj MCP poslužitelj na Azureu |
| [5.2 Multimodalni primjer](./mcp-multi-modality/README.md) | Multimodalni MCP primjeri | Primjeri za zvuk, slike i multimodalne odgovore |
| [5.3 Primjer MCP-a s OAuthom 2](./mcp-oauth2-demo/README.md) | Demonstracija OAutha 2 | Autorizacija vezana uz lokalne resurse i stvarni MCP alati; za implementaciju na Azureu potrebni su zasebna konfiguracija i provjera valjanosti. |
| [5.4 Izričiti kontekst](./mcp-root-contexts/README.md) | Izričiti kontekst | Proslijedite kontekst putem argumenata, URI-jeva resursa i autoriziranih ručki koje je izdao poslužitelj |
| [5.5 Usmjeravanje](./mcp-routing/README.md) | Usmjeravanje | Saznajte više o različitim vrstama usmjeravanja |
| [5.6 Izravan poziv modelu](./mcp-sampling/README.md) | Izravan poziv modelu | Zamijenite zastarjelo uzorkovanje ograničenim pozivima davatelja usluga s izričitom konfiguracijom |
| [5.7 Skaliranje](./mcp-scaling/README.md) | Skaliranje | Saznajte više o skaliranju |
| [5.8 Sigurnost](./mcp-security/README.md) | Sigurnost | Zaštitite svoj MCP poslužitelj |
| [5.9 Primjer web-pretraživanja](./web-search-mcp/README.md) | MCP za web-pretraživanje | Python MCP poslužitelj i klijent integrirani sa SerpAPI-jem za web, vijesti i pretraživanje proizvoda u stvarnom vremenu te pitanja i odgovore. Prikazuje orkestraciju više alata, integraciju vanjskih API-ja i robusno rukovanje pogreškama. |
| [5.10 Strujanje u stvarnom vremenu](./mcp-realtimestreaming/README.md) | Strujanje | Strujanje podataka u stvarnom vremenu postalo je ključno u današnjem svijetu koji se temelji na podacima, u kojemu tvrtke i aplikacije trebaju neposredan pristup informacijama kako bi pravodobno donosile odluke. |
| [5.11 Web-pretraživanje u stvarnom vremenu](./mcp-realtimesearch/README.md) | Web-pretraživanje | Saznajte kako MCP preobražava web-pretraživanje u stvarnom vremenu pružajući standardizirani pristup upravljanju kontekstom među modelima umjetne inteligencije, tražilicama i aplikacijama. |
| [5.12 Autentifikacija putem Entra ID-a za poslužitelje protokola Model Context Protocol](./mcp-security-entra/README.md) | Autentifikacija putem Entra ID-a | Microsoft Entra ID pruža robusno rješenje za upravljanje identitetima i pristupom u oblaku te pomaže osigurati da s vašim MCP poslužiteljem mogu komunicirati samo ovlašteni korisnici i aplikacije. |
| [5.13 Integracija s agentima Microsoft Foundryja](./mcp-foundry-agent-integration/README.md) | Integracija s Microsoft Foundryjem | Saznajte kako integrirati poslužitelje protokola Model Context Protocol s agentima Microsoft Foundryja, omogućujući moćnu orkestraciju alata i mogućnosti poslovne umjetne inteligencije uz standardizirane veze s vanjskim izvorima podataka. |
| [5.14 Inženjerstvo konteksta](./mcp-contextengineering/README.md) | Inženjerstvo konteksta | Buduće mogućnosti primjene tehnika inženjerstva konteksta za MCP poslužitelje, uključujući optimizaciju konteksta, dinamičko upravljanje kontekstom i strategije za učinkovito inženjerstvo upita unutar okvira MCP-a. |
| [5.15 Prilagođeni MCP transport](./mcp-transport/README.md) | Prilagođeni transport | Saznajte kako implementirati prilagođene mehanizme transporta za specijalizirane scenarije komunikacije MCP-a. |
| [5.16 Detaljan pregled značajki protokola](./mcp-protocol-features/README.md) | Značajke protokola | Ovladavanje naprednim značajkama protokola, uključujući obavijesti o napretku, otkazivanje zahtjeva, predloške resursa i obrasce za rukovanje pogreškama. |
| [5.17 Suparničko zaključivanje više agenata](./mcp-adversarial-agents/README.md) | Suparnički agenti | Upotrijebite dva agenta sa suprotstavljenim stajalištima koji dijele isti skup MCP alata kako biste otkrili halucinacije i rubne slučajeve te dobili bolje kalibrirane rezultate strukturiranom raspravom. |
| [5.18 Hostirani agent s Foundry Toolboxom](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Neobavezno – potreban je oblak.** Izradite hostiranog agenta u Pythonu ili .NET-u koji alate preuzima iz alata Microsoft Foundry toolbox, zatražite potvrdu korisnika prije korištenja alata za koje je potrebno odobrenje, fiksirajte verzije toolboxa i upotrijebite pretraživanje alata. Potreban je Azure (resursi koji se naplaćuju). |
| [5.19 Beta-proširenja](./mcp-beta-extensions/README.md) | Proširenja | **Izborno.** Usporedite Skills, Server Cards i Events prema fazi životnog ciklusa i datumu, a zatim pokrenite lokalnu testnu konfiguraciju Events u načinu rada za anketiranje. Nijedno od toga nije obvezni dio jezgre. |
| [5.20 Proširenje Tasks: vrati zadatak, a ne obećanje](./mcp-tasks/README.md) | Proširenja | Dogovorite se o korištenju beta-proširenja Tasks, vratite trajnu ručku zadatka za dugotrajni poziv alata, zatim provjerite status i pošaljite unos pomoću `tasks/update`, otkažite zadatak i nastavite nakon ponovnog pokretanja. Tasks ostaje neiskorišten bez izričitog uključivanja. |
| [5.21 Pravila pristupnika: autorizirajte zahtjev koji pristupnik doista prosljeđuje](./mcp-gateway-policy/README.md) | Pristupnici | Provjerite usmjeravanje i `Mcp-Param-*` zaglavlja u odnosu na tijelo zahtjeva, autorizirajte na temelju tokena, zatražite dodatne opsege, prosljeđujte kontekst praćenja W3C-a i sigurno ponavljajte izgubljene zapise. Python i TypeScript, uz neobavezna pravila APIM-a. |
| [5.22 Autentifikacija u poduzeću: tko je izdao ovaj token i kome je namijenjen?](./mcp-enterprise-auth/README.md) | Autorizacija u poduzeću (izborno) | Usporedite delegiranje korisnika, vjerodajnice klijenta i razmjenu ID-JAG-a za autorizaciju kojom upravlja poduzeće prema izdavatelju i publici, koristeći samo lokalne izdavatelje. Python, TypeScript. |
## Pokreni i provjeri

Za lokalne Python primjere otvorite PowerShell u `05-AdvancedTopics` i
stvorite i aktivirajte virtualno okruženje:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klijent ispisuje odabrani protokol, alate, resurs i ograničeni
rezultat opažanja. Naredba testa prijavljuje sažetak prolaza/neuspjeha. Ako pravilo
PowerShella onemogućuje aktivaciju, upotrijebite `.\.venv\Scripts\python.exe`
umjesto `python` u svakoj naredbi. Ako se ovisnost ne može instalirati,
prije ponovnog pokretanja provjerite svoju verziju Pythona i pogrešku paketa.

Na sustavu Windows s Python 3.13.14, klijentu stdio i izvanmrežnoj bilježnici isteklo
je vrijeme tijekom otkrivanja bez `PYTHONUNBUFFERED=1`; postavljanje kao što je prikazano omogućilo je
pokretanje obaju. Osnovni uzrok nije poznat, a zaobilazno rješenje može se ponašati
drukčije s Python 3.13.17. Ako otkrivanje i dalje traje predugo, upotrijebite
vježbu s redom čekanja unutar procesa i prijavite neuspjeh umjesto da ga smatrate
uspješnim pokretanjem.

Indeks [primjera](./samples/README.md) povezuje svaku lekciju s izvršivim izvornim kodom.
Testovi upotrebljavaju stvarne službene MCP klijente s oponašanim granicama oblaka/pružatelja usluga.
Izvanmrežna [bilježnica](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
ne zahtijeva vjerodajnice za usluge u oblaku. Za integraciju agenata upotrijebite Python bridge
i izvanmrežnu vježbu protokola.

**NEPROVJERENO:** Azure u produkciji/Foundry, vanjski pružatelji identiteta, SerpAPI,
i implementacija brokera ovdje nisu testirani jer potrebni resursi
i vjerodajnice nisu bili dostupni. Karakteristike opterećenja nisu izmjerene;
izmjerite ih u svojoj implementaciji.
Sintetički lokalni podaci izričito su označeni i
nikad nisu zamjena za produkcijsko okruženje. Lokalni primjeri aritmetike putem HTTP-a nisu zaštićene implementacije;
upotrijebite OAuth primjer za zaštićeni prijenos i pregledajte važeće
[autorizacijske](./mcp-security/README.md) zahtjeve.

## Dodatne reference

Za najnovije informacije o naprednim MCP temama, obratite se:

- [MCP dokumentacija](https://modelcontextprotocol.io/)
- [MCP specifikacija (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub repozitorij](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) rizici][owasp] -
  Sigurnosni rizici i mjere ublažavanja
- [Sherpa sigurnosna radionica](https://azure-samples.github.io/sherpa/) -
  Praktična sigurnosna obuka

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Ključne poruke

- Višemodalne implementacije MCP-a proširuju mogućnosti umjetne inteligencije izvan obrade teksta
- Skalirajte implementacije u poduzeću promišljenim horizontalnim i vertikalnim skaliranjem
- Sveobuhvatne sigurnosne mjere štite podatke i osiguravaju odgovarajuću kontrolu pristupa
- Integrirajte Azure OpenAI i Microsoft Foundry putem jasno definiranih granica
- Optimizirajte arhitekturu i promišljeno upravljajte resursima

## Vježba

Dizajnirajte implementaciju MCP-a razine poduzeća za specifičan slučaj upotrebe:

1. Identificirajte multimodalne zahtjeve za svoj slučaj upotrebe
2. Nacrtajte sigurnosne kontrole potrebne za zaštitu osjetljivih podataka
3. Dizajnirajte skalabilnu arhitekturu koja može podnijeti varijabilna opterećenja
4. Isplanirajte točke integracije sa sustavima AI u poduzeću
5. Dokumentirajte potencijalne uska grla u izvedbi i strategije mitigacije

## Dodatni resursi

- [Dokumentacija za Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentacija za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Što slijedi

U 3. fazi započnite s [OAuth](./mcp-oauth2-demo/README.md). U 5. fazi,
započnite s [integracijom](./mcp-integration/README.md) ili upotrijebite tablicu lekcija
za odabir napredne teme. Nakon što dovršite odabrane teme, nastavite s
[doprinosima zajednice](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->