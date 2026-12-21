# MCP edasijõudnute teemad

See õppetund põhineb [MCP spetsifikatsioonil 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Pythoni näited kasutavad versiooni **3.13.17** ja ametliku `mcp` SDK versiooni **2.3.0**.
OAuthi näide kasutab Java versiooni **25.0.5.1+2**, Spring AI versiooni **2.1.0**, ja MCP Java
SDK versiooni **2.2.0**. Vaata [käivitatavaid näiteid](./samples/README.md) kõigi teenusepakkujate fikseeritud versioonide kohta
ja [OAuthi seadistusjuhendit](./mcp-oauth2-demo/README.md) Maveni ja Spring Booti versioonide kohta.

[![MCP edasijõudnutele: turvalised, skaleeritavad ja multimodaalsed tehisintellektiagendid](../../../translated_images/et/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Õppetunni video vaatamiseks vali pilt.

Tutvu multimodaalse integratsiooni, skaleeritavuse, turvalisuse ja ettevõttesüsteemidega
integreerimisega Model Context Protocoli (MCP) rakendustes.

## Mooduli koht õpiteel

Moodulite numbrid ei määra kõigi õppetundide lugemise järjekorda. Naase selle
sisukorra juurde juhendatud õpiteel kahes etapis:

1. **3. etapp: autoriseerimine.** Läbi [mooduli 02 turvaõppetund](../02-Security/README.md)
   ja [lihtne autentimine](../03-GettingStarted/11-simple-auth/README.md).
   Seejärel läbida [OAuthi](./mcp-oauth2-demo/README.md) ja
   [Microsoft Entra ID](./mcp-security-entra/README.md)õppetund selles järjekorras. Naase
   seejärel [testimise](../03-GettingStarted/08-testing/README.md) ja juurutamise juurde.
2. **5. etapp: edasijõudnute teemad.** Pärast [moodulit 09](../09-CaseStudy/README.md),
   naase siia ja vali oma eesmärkidele vastavad ülejäänud õppetunnid. Alusta
   [integratsioonist](./mcp-integration/README.md)või vali tabelist mõni teema.

OAuthi ja Entra õppetunnid on kesktasemel; ülejäänud õppetunnid on edasijõudnutele.
Arvesta hinnanguliselt **60–120 minutit õppetunni kohta**, välja arvatud seadistamine, allalaadimine
ja pilveressursside ettevalmistamine. Sisukord on navigeerimiseks, mitte ajaliselt piiritletud õppetund.

## Ülevaade

Kasuta protokolli käitumise õppimiseks kohalikke näiteid ning hinda enne juurutamist eraldi identiteeti,
teenuse kättesaadavust ja võimsust.

Käivitatavad õppetunnid kasutavad tänapäevast tuvastamist ja päringupõhiseid metaandmeid ilma
algse käepigistuse või protokolliseansita. Aegunud Rootsi ja Samplingi
näited on asendatud selgesõnalise konteksti ja otseste teenusepakkuja väljakutsetega.
Tasks on valikuline laiendus, mitte eksperimentaalne põhifunktsioon.
Mitme edasi-tagasi suhtlusvooruga päring (MRTR) võimaldab serveril küsida lisasisendit ja
kliendil vastusega toimingut uuesti proovida.

## Õpieesmärgid

Selle õppetunni lõpuks oskad:

- Rakendada MCP raamistikes multimodaalseid võimalusi
- Kujundada suure koormusega olukordade jaoks skaleeritavaid MCP arhitektuure
- Rakendada MCP turvapõhimõtetega kooskõlas olevaid turvalisuse parimaid tavasid
- Integreerida MCP ettevõtte tehisintellektisüsteemide ja -raamistikega
- Optimeerida tootmiskeskkondade jõudlust ja töökindlust

## Õppetunnid ja näidisprojektid

| Link | Pealkiri | Kirjeldus |
| ------ | ------- | ------------- |
| [5.1 Integreerimine Azure'iga](./mcp-integration/README.md) | Integreerimine Azure'iga | Õpi oma MCP serverit Azure'iga integreerima |
| [5.2 Multimodaalne näide](./mcp-multi-modality/README.md) | MCP multimodaalsed näited | Heli-, pildi- ja multimodaalsete vastuste näited |
| [5.3 MCP OAuth2 näide](./mcp-oauth2-demo/README.md) | OAuth2 demo | Kohalik ressursiga seotud autoriseerimine ja tegelikud MCP tööriistad; Azure'is juurutamine nõuab eraldi seadistamist ja valideerimist. |
| [5.4 Selgesõnaline kontekst](./mcp-root-contexts/README.md) | Selgesõnaline kontekst | Edasta kontekst argumentide, ressursi URI-de ja serveri väljastatud volitatud pidepunktide kaudu |
| [5.5 Marsruutimine](./mcp-routing/README.md) | Marsruutimine | Tutvu marsruutimise eri tüüpidega |
| [5.6 Mudeli otsene väljakutsumine](./mcp-sampling/README.md) | Mudeli otsene väljakutsumine | Asenda aegunud Sampling piiratud ja selgesõnaliselt seadistatud teenusepakkuja väljakutsetega |
| [5.7 Skaleerimine](./mcp-scaling/README.md) | Skaleerimine | Tutvu skaleerimisega |
| [5.8 Turvalisus](./mcp-security/README.md) | Turvalisus | Turva oma MCP server |
| [5.9 Veebiotsingu näide](./web-search-mcp/README.md) | Veebiotsingu MCP | Pythoni MCP server ja klient, mis integreeruvad SerpAPIga reaalajas veebi-, uudiste- ja tooteotsinguks ning küsimustele vastamiseks. Näitab mitme tööriista orkestreerimist, välise API integreerimist ja töökindlat veakäsitlust. |
| [5.10 Reaalajas voogedastus](./mcp-realtimestreaming/README.md) | Voogedastus | Reaalajas andmete voogedastus on tänapäeva andmepõhises maailmas muutunud hädavajalikuks, sest ettevõtted ja rakendused vajavad õigeaegsete otsuste tegemiseks kohest juurdepääsu teabele. |
| [5.11 Reaalajas veebiotsing](./mcp-realtimesearch/README.md) | Veebiotsing | Tutvu, kuidas MCP muudab reaalajas veebiotsingut, pakkudes standardiseeritud lähenemist konteksti haldamiseks tehisintellektimudelite, otsingumootorite ja rakenduste vahel. |
| [5.12 Entra ID autentimine Model Context Protocoli serveritele](./mcp-security-entra/README.md) | Entra ID autentimine | Microsoft Entra ID pakub töökindlat pilvepõhist identiteedi- ja juurdepääsuhalduse lahendust, mis aitab tagada, et sinu MCP serveriga saavad suhelda ainult volitatud kasutajad ja rakendused. |
| [5.13 Microsoft Foundry agentide integreerimine](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry integreerimine | Õpi integreerima Model Context Protocoli servereid Microsoft Foundry agentidega, et võimaldada võimsat tööriistade orkestreerimist ja ettevõtte tehisintellekti võimalusi standardiseeritud väliste andmeallikate ühenduste abil. |
| [5.14 Kontekstitehnika](./mcp-contextengineering/README.md) | Kontekstitehnika | MCP serverite kontekstitehnika tulevikuvõimalused, sealhulgas konteksti optimeerimine, dünaamiline kontekstihaldus ja tõhusa viibatehnika strateegiad MCP raamistikes. |
| [5.15 MCP kohandatud transport](./mcp-transport/README.md) | Kohandatud transport | Õpi rakendama kohandatud transpordimehhanisme MCP erisuhtlusolukordade jaoks. |
| [5.16 Protokolli funktsioonide süvaülevaade](./mcp-protocol-features/README.md) | Protokolli funktsioonid | Õpi põhjalikult tundma protokolli täiustatud funktsioone, sealhulgas edenemisteavitusi, päringute tühistamist, ressursimalle ja veakäsitlusmustreid. |
| [5.17 Vastanduvate mitme agendi arutlus](./mcp-adversarial-agents/README.md) | Vastanduvad agendid | Kasuta kahte vastanduvate seisukohtadega agenti, mis jagavad üht MCP tööriistakomplekti, et tuvastada hallutsinatsioone, tuua esile piirjuhte ja luua struktureeritud arutelu abil paremini kalibreeritud väljundeid. |
| [5.18 Majutatud agent Foundry Toolboxiga](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Valikuline – nõuab pilve.** Loo Pythonis või .NETis majutatud agent, mis saab oma tööriistad Microsoft Foundry tööriistakastist, küsib enne kinnitust vajavate tööriistade kasutamist kasutajalt luba, fikseerib tööriistakasti versioonid ja kasutab tööriistaotsingut. Vajab Azure'i (tasulisi ressursse). |
| [5.19 Beetalaiendused](./mcp-beta-extensions/README.md) | Laiendused | **Valikaine.** Võrdle Skillsi, Server Cardsi ja Eventsi olelusringi etapi ja kuupäeva järgi ning käivita seejärel Eventsi kohalik küsitlusrežiimi testnäide. Ükski neist ei ole kohustuslik põhifunktsioon. |
| [5.20 Tasksi laiendus: tagasta ülesanne, mitte lubadus](./mcp-tasks/README.md) | Laiendused | Leppige kokku Tasksi beetalaienduse kasutamises, tagasta pika tööriistakutse jaoks püsiv ülesandepide, seejärel päri olekut, anna sisend käsuga `tasks/update`, tühista ja jätka pärast taaskäivitust. Tasks jääb kasutamata, kui seda pole eraldi lubatud. |
| [5.21 Lüüsipoliitika: autoriseeri päring, mille lüüs tegelikult edasi saadab](./mcp-gateway-policy/README.md) | Lüüsid | Kontrolli marsruutimise ja `Mcp-Param-*` päiste vastavust sõnumi sisule, autoriseeri loa alusel, suurenda vajaduse korral õiguste ulatust, edasta W3C jälituskontekst ja proovi kadunud kirjutustoiminguid ohutult uuesti. Python ja TypeScript, valikulise APIM-poliitikaga. |
| [5.22 Ettevõtte autentimine: kes selle loa väljastas ja kellele?](./mcp-enterprise-auth/README.md) | Ettevõtte autoriseerimine (valikaine) | Võrdle kasutaja delegeerimist, kliendi identimisteavet ja Enterprise-Managed Authorizationi ID-JAG vahetust väljastaja ja sihtrühma järgi, kasutades ainult kohalikke väljastajaid. Python, TypeScript. |
## Käivitamine ja valideerimine

Kohalike Pythoni näidete jaoks ava PowerShell asukohas `05-AdvancedTopics` ja
loo ning aktiveeri virtuaalkeskkond:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klient väljastab valitud protokolli, tööriistad, ressursi ja piiratud
vaatlustulemuse. Testikäsk väljastab õnnestumiste/ebaõnnestumiste kokkuvõtte. Kui
PowerShelli poliitika takistab aktiveerimist, kasuta igas käsus `.\.venv\Scripts\python.exe`
järgmise asemel `python` Kui sõltuvust ei saa installida,
kontrolli enne uuesti käivitamist Pythoni versiooni ja paketiga seotud veateadet.

Windowsis koos Python 3.13.14-ga aegusid standardvoogudel põhinev klient ja võrguühenduseta märkmik
tuvastamise ajal ilma seadiseta `PYTHONUNBUFFERED=1`; selle näidatud viisil määramine võimaldas
mõlemal töötada. Algpõhjus pole teada ja ajutine lahendus võib
Python 3.13.17-ga toimida teisiti. Kui tuvastamine aegub endiselt, kasuta
protsessisisese järjekorra harjutust ja teata veast, selle asemel et lugeda seda
edukaks käivituseks.

Näidete [sisukord](./samples/README.md) seob iga õppetunni käivitatava lähtekoodiga.
Testid kasutavad tegelikke ametlikke MCP kliente koos imiteeritud pilve/teenusepakkuja liidestega.
See [võrguühenduseta märkmik](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
ei nõua pilve identimisteavet. Agendi integreerimiseks kasuta Pythoni silda
ja võrguühenduseta protokolliharjutust.

**KONTROLLIMATA:** Tegelikku Azure'i/Foundryt, väliseid identiteedipakkujaid, SerpAPIt
ja vahendaja juurutamist pole siin testitud, sest vajalikud ressursid
ja identimisteave polnud saadaval. Koormusnäitajaid pole mõõdetud;
mõõda need oma juurutuses.
Sünteetilised kohalikud andmed on selgelt märgistatud ja neid
ei kasutata kunagi tootmiskeskkonna varulahendusena. Kohalikud aritmeetika HTTP-näited ei ole turvatud juurutused;
kaitstud transpordi jaoks kasuta OAuthi näidet ja vaata üle kehtivad
[autoriseerimisnõuded](./mcp-security/README.md) .

## Lisaviited

Kõige ajakohasema teabe saamiseks MCP edasijõudnute teemade kohta vaata:

- [MCP dokumentatsioon](https://modelcontextprotocol.io/)
- [MCP spetsifikatsioon (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHubi repositoorium](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Projecti (OWASP) riskid][owasp] -
  Turvariskid ja nende maandamine
- [Sherpa turvatöötuba](https://azure-samples.github.io/sherpa/) -
  Praktiline turvakoolitus

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Põhijäreldused

- Multimodaalsed MCP teostused laiendavad tehisintellekti võimalusi tekstitöötlusest kaugemale
- Skaleeri ettevõtte juurutusi mõõdetud horisontaalse ja vertikaalse skaleerimise abil
- Põhjalikud turvameetmed kaitsevad andmeid ja tagavad nõuetekohase juurdepääsukontrolli
- Integreeri Azure OpenAI ja Microsoft Foundry selgesõnaliselt määratletud piiride kaudu
- Optimeeri arhitektuuri ja halda ressursse läbimõeldult

## Harjutus

Kujunda konkreetse kasutusjuhu jaoks ettevõttetasemel MCP teostus:

1. Määra oma kasutusjuhu multimodaalsed nõuded
2. Kirjelda tundlike andmete kaitseks vajalikke turvameetmeid
3. Kujunda skaleeritav arhitektuur, mis suudab toime tulla muutuva koormusega
4. Kavanda integratsioonipunktid ettevõtte tehisintellektisüsteemidega
5. Dokumenteeri võimalikud jõudluse kitsaskohad ja nende leevendamise strateegiad

## Lisaressursid

- [Azure OpenAI dokumentatsioon](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry dokumentatsioon](https://learn.microsoft.com/azure/foundry/)

---

## Mis järgmiseks

Alusta 3. etapis [OAuthist](./mcp-oauth2-demo/README.md). 5. etapis
alusta [integratsioonist](./mcp-integration/README.md) või kasuta õppetundide tabelit,
et valida edasijõudnute teema. Pärast valitud teemade lõpetamist jätka
[kogukonna panustega](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->