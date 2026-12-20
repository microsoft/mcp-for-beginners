# Napredne teme v MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Primeri v Pythonu uporabljajo **3.13.17** in uradni `mcp` SDK **2.3.0**.
Vzorec OAuth uporablja Java **25.0.5.1+2**, Spring AI **2.1.0**, in MCP Java
SDK **2.2.0**. Oglejte si [izvedljive vzorce](./samples/README.md) za vse zaklenjene različice ponudnikov
in [nastavitev OAuth](./mcp-oauth2-demo/README.md) za različice Maven in Spring Boot.

[![Napredno MCP: Zanesljivi, razširljivi in multimodalni AI agenti](../../../translated_images/sl/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Izberite sliko za ogled učnega videoposnetka.

Raziščite multimodalno integracijo, razširljivost, varnost in poslovno
integracijo v Model Context Protocol (MCP) aplikacijah.

## Kam sodi ta modul

Številke modulov ne označujejo vrstnega reda, po katerem je treba prebrati vsako lekcijo. Na to
kazalo se vrnite na dveh točkah vodene učne poti:

1. **3. stopnja: avtorizacija.** Dokončajte [varnost modula 02](../02-Security/README.md)
   in [preprosto preverjanje pristnosti](../03-GettingStarted/11-simple-auth/README.md).
   Nato predelajte [OAuth](./mcp-oauth2-demo/README.md) in
   [Microsoft Entra ID](./mcp-security-entra/README.md), v tem vrstnem redu. Vrnite se
   k [testiranju](../03-GettingStarted/08-testing/README.md) in uvajanju.
2. **5. stopnja: napredne teme.** Po [modulu 09](../09-CaseStudy/README.md),
   se vrnite sem in izberite druge lekcije glede na svoje cilje. Začnite z
   [integracijo](./mcp-integration/README.md), ali izberite temo iz tabele.

Lekcije o OAuthu in Entri so srednje zahtevne; druge lekcije so napredne.
Načrtujte približno **60–120 minut na lekcijo**, brez upoštevanja priprave, prenosov,
in zagotavljanja virov v oblaku. Kazalo je namenjeno navigaciji, ne časovno odmerjeni lekciji.

## Pregled

Uporabite lokalne primere, da spoznate delovanje protokola, nato ločeno ocenite identiteto,
razpoložljivost storitve in zmogljivost pred uvedbo.

Izvedljive lekcije uporabljajo sodobno odkrivanje in metapodatke za posamezno zahtevo brez
inicializacijskega rokovanja ali protokolarne seje. Zastareli primeri Roots in Sampling
so bili nadomeščeni z izrecnim kontekstom in neposrednimi klici ponudnika.
Opravila so neobvezna razširitev, ne eksperimentalna osnovna funkcija.
Zahteva z več izmenjavami (MRTR) strežniku omogoča, da zahteva dodatne vhodne podatke in
odjemalcu, da z odgovorom znova poskusi operacijo.

## Učni cilji

Ob koncu te lekcije boste sposobni:

- Izvesti multimodalne zmogljivosti v MCP okvirjih
- Načrtovati razširljive MCP arhitekture za scenarije z velikim povpraševanjem
- Uporabiti najboljše varnostne prakse v skladu z varnostnimi načeli MCP
- Integrirati MCP s podjetniškimi AI sistemi in okvirji
- Optimizirati zmogljivost in zanesljivost v proizvodnih okoljih

## Lekcije in vzorčni projekti

| Povezava | Naslov | Opis |
| ------ | ------- | ------------- |
| [5.1 Integracija z Azure](./mcp-integration/README.md) | Integracija z Azure | Naučite se integrirati svoj strežnik MCP v Azure |
| [5.2 Večmodalni primer](./mcp-multi-modality/README.md) | Večmodalni primeri MCP | Primeri za zvok, slike in večmodalne odgovore |
| [5.3 Primer MCP OAuth2](./mcp-oauth2-demo/README.md) | Predstavitev OAuth2 | Lokalna avtorizacija, vezana na vir, in prava orodja MCP; uvedba v Azure zahteva ločeno konfiguracijo in preverjanje. |
| [5.4 Izrecni kontekst](./mcp-root-contexts/README.md) | Izrecni kontekst | Posredujte kontekst prek argumentov, URI-jev virov in pooblaščenih ročajev, ki jih ustvari strežnik |
| [5.5 Usmerjanje](./mcp-routing/README.md) | Usmerjanje | Spoznajte različne vrste usmerjanja |
| [5.6 Neposreden klic modela](./mcp-sampling/README.md) | Neposredno pokličite model | Zastarelo vzorčenje zamenjajte z omejenimi, izrecno konfiguriranimi klici ponudnika |
| [5.7 Prilagajanje obsega](./mcp-scaling/README.md) | Prilagajanje obsega | Spoznajte prilagajanje obsega |
| [5.8 Varnost](./mcp-security/README.md) | Varnost | Zaščitite svoj strežnik MCP |
| [5.9 Primer spletnega iskanja](./web-search-mcp/README.md) | Spletno iskanje MCP | Strežnik in odjemalec MCP v Pythonu, integrirana s SerpAPI za sprotno iskanje po spletu, novicah in izdelkih ter za vprašanja in odgovore. Prikazuje usklajevanje več orodij, integracijo zunanjih API-jev in zanesljivo obravnavo napak. |
| [5.10 Sprotno pretakanje](./mcp-realtimestreaming/README.md) | Pretakanje | Sprotno pretakanje podatkov je postalo bistveno v današnjem svetu, ki temelji na podatkih, kjer podjetja in aplikacije potrebujejo takojšen dostop do informacij za pravočasno sprejemanje odločitev. |
| [5.11 Sprotno spletno iskanje](./mcp-realtimesearch/README.md) | Spletno iskanje | Sprotno spletno iskanje: kako MCP preoblikuje sprotno spletno iskanje s standardiziranim pristopom k upravljanju konteksta v modelih UI, iskalnikih in aplikacijah. |
| [5.12 Preverjanje pristnosti Entra ID za strežnike protokola Model Context](./mcp-security-entra/README.md) | Preverjanje pristnosti Entra ID | Microsoft Entra ID zagotavlja zanesljivo rešitev za upravljanje identitet in dostopa v oblaku ter pomaga zagotoviti, da lahko z vašim strežnikom MCP komunicirajo samo pooblaščeni uporabniki in aplikacije. |
| [5.13 Integracija agenta Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integracija z Microsoft Foundry | Naučite se integrirati strežnike protokola Model Context z agenti Microsoft Foundry ter tako omogočiti zmogljivo usklajevanje orodij in zmogljivosti UI za podjetja s standardiziranimi povezavami do zunanjih virov podatkov. |
| [5.14 Inženiring konteksta](./mcp-contextengineering/README.md) | Inženiring konteksta | Prihodnje priložnosti tehnik inženiringa konteksta za strežnike MCP, vključno z optimizacijo konteksta, dinamičnim upravljanjem konteksta in strategijami za učinkovito načrtovanje pozivov v ogrodjih MCP. |
| [5.15 Transport po meri za MCP](./mcp-transport/README.md) | Transport po meri | Naučite se uvesti mehanizme transporta po meri za posebne primere komunikacije MCP. |
| [5.16 Podroben pregled funkcij protokola](./mcp-protocol-features/README.md) | Funkcije protokola | Obvladajte napredne funkcije protokola, vključno z obvestili o napredku, preklicem zahtev, predlogami virov in vzorci za obravnavo napak. |
| [5.17 Nasprotovalno sklepanje več agentov](./mcp-adversarial-agents/README.md) | Nasprotovalni agenti | Uporabite dva agenta z nasprotnima stališčema, ki si delita isti nabor orodij MCP, da odkrijete halucinacije, izpostavite robne primere in s strukturirano razpravo ustvarite bolje umerjene rezultate. |
| [5.18 Gostovani agent z orodjarno Foundry](./mcp-foundry-toolbox/README.md) | Orodjarna Foundry | **Izbirno – potrebujete oblak.** Ustvarite gostovanega agenta v Pythonu ali .NET, ki orodja pridobiva iz orodjarne Microsoft Foundry, pred uporabo orodij, ki zahtevajo odobritev, vprašajte uporabnika, pripnite različice orodjarne in uporabite iskanje orodij. Potrebujete Azure (plačljive vire). |
| [5.19 Razširitve beta](./mcp-beta-extensions/README.md) | Razširitve | **Izbirno.** Primerjajte Skills, Server Cards in Events glede na fazo življenjskega cikla in datum, nato pa zaženite lokalni preizkusni primerek Events v načinu polling. Nič od tega ni obvezen del jedra. |
| [5.20 Razširitev Tasks: vrnite opravilo, ne obljube](./mcp-tasks/README.md) | Razširitve | Dogovorite se za uporabo razširitve Beta Tasks, vrnite trajni ročaj opravila za dolgotrajen klic orodja, nato preverjajte stanje in posredujte vhod z `tasks/update`, prekličite opravilo in nadaljujte po ponovnem zagonu. Opravila ostanejo neuporabljena, če jih izrecno ne omogočite. |
| [5.21 Pravilnik prehoda: avtorizirajte zahtevo, ki jo prehod dejansko posreduje](./mcp-gateway-policy/README.md) | Prehodi | Preverite usmerjanje in `Mcp-Param-*` glave glede na telo, avtorizirajte na podlagi žetona, zahtevajte dodatne obsege, posredujte kontekst sledenja W3C in varno ponovite izgubljene zapise. Python in TypeScript z izbirnim pravilnikom APIM. |
| [5.22 Preverjanje pristnosti za podjetja: kdo je izdal ta žeton in komu je namenjen?](./mcp-enterprise-auth/README.md) | Avtorizacija za podjetja (izbirno) | Primerjajte delegiranje uporabnika, poverilnice odjemalca in izmenjavo Enterprise-Managed Authorization ID-JAG glede na izdajatelja in občinstvo ter uporabite samo lokalne izdajatelje. Python, TypeScript. |
## Zaženi in preveri

Za lokalne primere Pythona odprite PowerShell v `05-AdvancedTopics` in
ustvarite in aktivirajte navidezno okolje:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Odjemalec izpiše izbrani protokol, orodja, vir in omejen
rezultat opazovanja. Ukaz za preizkus poroča o povzetku uspeha/neuspeha. Če
Če pravilnik PowerShell preprečuje aktivacijo, uporabite `.\.venv\Scripts\python.exe`
namesto `python` v vsakem ukazu. Če odvisnosti ni mogoče namestiti,
pred ponovnim zagonom preverite različico Pythona in napako paketa.

V sistemu Windows s Pythonom 3.13.14 sta odjemalec stdio in beležnica brez povezave imela
časovno omejitev med odkrivanjem brez `PYTHONUNBUFFERED=1`; nastavitev te možnosti, kot je prikazano, je omogočila
da sta oba delovala. Osnovni vzrok ni znan, začasna rešitev pa se lahko vede
drugače pri Pythonu 3.13.17. Če pri odkrivanju še vedno pride do časovne omejitve, uporabite
preizkus čakalne vrste znotraj procesa in prijavite napako, namesto da bi ga obravnavali kot
uspešen zagon.

To [kazalo vzorcev](./samples/README.md) povezuje vsako lekcijo z izvedljivo izvorno kodo.
Preizkusi uporabljajo dejanske uradne odjemalce MCP z oponašanimi mejami oblaka/ponudnika.
Ta [beležnica za delo brez povezave](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
ne zahteva poverilnic za dostop do oblaka. Za integracijo z agentom uporabite most Python
in vajo protokola brez povezave.

**NEPREVERJENO:** Azure v živo/Foundry, zunanji ponudniki identitete, SerpAPI,
in uvedba posrednika tukaj niso bili preizkušeni, ker zahtevani viri
in poverilnice niso bili na voljo. Značilnosti obremenitve niso bile izmerjene;
izmerite jih glede na svojo uvedbo.
Sintetični lokalni podatki so izrecno označeni in
nikoli niso nadomestilo za produkcijsko okolje. Lokalni primeri aritmetike HTTP niso zavarovane uvedbe;
za zaščiten prenos uporabite vzorec OAuth in preglejte trenutne
[avtorizacijske](./mcp-security/README.md) zahteve.

## Dodatne reference

Za najnovejše informacije o naprednih temah MCP si oglejte:

- [Dokumentacija MCP](https://modelcontextprotocol.io/)
- [Specifikacija MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repozitorij GitHub](https://github.com/modelcontextprotocol)
- [Odprti svetovni projekt za varnost aplikacij (OWASP) tveganja][owasp] -
  Varnostna tveganja in ukrepi za njihovo zmanjšanje
- [Varnostna delavnica Sherpa](https://azure-samples.github.io/sherpa/) -
  Praktično usposabljanje za varnost

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Ključne ugotovitve

- Večmodalne implementacije MCP razširjajo zmožnosti UI onkraj obdelave besedila
- Razširite uvedbe v podjetjih z nadzorovanim horizontalnim in vertikalnim skaliranjem
- Celoviti varnostni ukrepi varujejo podatke in zagotavljajo ustrezen nadzor dostopa
- Azure OpenAI in Microsoft Foundry integrirajte z jasno opredeljenimi mejami
- Optimizirajte arhitekturo in premišljeno upravljajte vire

## Vaja

Načrtujte MCP implementacijo podjetniške kakovosti za specifičen primer uporabe:

1. Določite multimodalne zahteve za vaš primer uporabe
2. Opišite varnostne kontrole, potrebne za zaščito občutljivih podatkov
3. Načrtujte razširljivo arhitekturo, ki lahko obvladuje različne obremenitve
4. Načrtujte integracijske točke s podjetniškimi AI sistemi
5. Dokumentirajte morebitne ozka grla zmogljivosti in strategije za njihovo ublažitev

## Dodatni viri

- [Dokumentacija za Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentacija za Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Kaj sledi

V 3. stopnji začnite z [OAuth](./mcp-oauth2-demo/README.md). V 5. stopnji,
začnite z [integracijo](./mcp-integration/README.md) ali uporabite tabelo lekcij
za izbiro napredne teme. Ko končate izbrane teme, nadaljujte do
[prispevkov skupnosti](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->