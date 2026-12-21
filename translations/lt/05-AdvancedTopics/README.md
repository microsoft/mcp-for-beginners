# Išplėstinės MCP temos

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python pavyzdžiuose naudojama **3.13.17** ir oficialus `mcp` SDK **2.3.0**.
Java OAuth pavyzdyje naudojami **25.0.5.1+2**, Spring AI **2.1.0**, ir MCP Java
SDK **2.2.0**. Žr. [veikiančius pavyzdžius](./samples/README.md) visoms teikėjų versijoms
ir [OAuth konfigūraciją](./mcp-oauth2-demo/README.md) Maven ir Spring Boot versijoms.

[![Išplėstinis MCP: saugūs, plečiami ir daugiarūšiai DI agentai](../../../translated_images/lt/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Pasirinkite paveikslėlį, kad peržiūrėtumėte pamokos vaizdo įrašą.

Susipažinkite su daugiarūše integracija, plečiamumu, sauga ir įmonių
integracija į Model Context Protocol (MCP) programas.

## Kur šiame modulyje esate

Modulių numeriai nenurodo, kokia tvarka reikia perskaityti visas pamokas. Grįžkite į šį
rodyklę dviejuose nuoseklaus mokymosi etapuose:

1. **3 etapas: autorizavimas.** Užbaikite [02 modulį apie saugą](../02-Security/README.md)
   ir [paprastą autentifikavimą](../03-GettingStarted/11-simple-auth/README.md).
   Tada išnagrinėkite [OAuth](./mcp-oauth2-demo/README.md) ir
   [Microsoft Entra ID](./mcp-security-entra/README.md)būtent tokia tvarka. Grįžkite
   prie [testavimo](../03-GettingStarted/08-testing/README.md) ir diegimo.
2. **5 etapas: išplėstinės temos.** Užbaigę [09 modulį](../09-CaseStudy/README.md),
   grįžkite čia ir pasirinkite kitas pamokas pagal savo tikslus. Pradėkite nuo temos
   [integracija](./mcp-integration/README.md)arba pasirinkite temą iš lentelės.

OAuth ir Entra pamokos yra vidutinio sudėtingumo, kitos pamokos – išplėstinės.
Numatykite maždaug **60–120 minučių vienai pamokai**, neįskaitant sąrankos, atsisiuntimų
ir debesijos išteklių parengimo. Rodyklė skirta navigacijai, o ne pamokų trukmei matuoti.

## Apžvalga

Naudokite vietinius pavyzdžius, kad sužinotumėte, kaip veikia protokolas, o prieš diegdami atskirai įvertinkite tapatybę,
paslaugos pasiekiamumą ir pajėgumą.

Veikiančiose pamokose naudojamas šiuolaikinis aptikimas ir kiekvienos užklausos metaduomenys, be
pradinio inicijavimo rankų paspaudimo ar protokolo seanso. Nebenaudojami „Roots“ ir „Sampling“
pavyzdžiai pakeisti aiškiu kontekstu ir tiesioginiais teikėjo iškvietimais.
Užduotys yra pasirenkamas plėtinys, o ne eksperimentinė pagrindinė funkcija.
Kelių užklausų ciklo užklausa (MRTR) leidžia serveriui paprašyti papildomos įvesties, o
klientui pakartoti operaciją su gautu atsakymu.

## Mokymosi tikslai

Baigę šią pamoką galėsite:

- Įdiegti daugiarūšes galimybes MCP sistemose
- Projektuoti didelio apkrovimo scenarijams skirtas plečiamas MCP architektūras
- Taikyti MCP saugos principus atitinkančią geriausią saugos praktiką
- Integruoti MCP su įmonių DI sistemomis ir sistemomis kūrimo karkasais
- Optimizuoti našumą ir patikimumą gamybinėje aplinkoje

## Pamokos ir pavyzdiniai projektai

| Nuoroda | Pavadinimas | Aprašas |
| ------ | ------- | ------------- |
| [5.1 Integracija su Azure](./mcp-integration/README.md) | Integracija su Azure | Sužinokite, kaip integruoti MCP serverį į Azure |
| [5.2 Daugiarūšis pavyzdys](./mcp-multi-modality/README.md) | MCP daugiarūšiai pavyzdžiai | Garso, vaizdo ir daugiarūšio atsakymo pavyzdžiai |
| [5.3 MCP OAuth2 pavyzdys](./mcp-oauth2-demo/README.md) | OAuth2 demonstracija | Vietinė ištekliams pririšta autorizacija ir tikri MCP įrankiai; diegiant Azure būtina atskira konfigūracija ir patikra. |
| [5.4 Aiškus kontekstas](./mcp-root-contexts/README.md) | Aiškus kontekstas | Perduokite kontekstą per argumentus, išteklių URI ir autorizuotas serverio sukurtas nuorodas |
| [5.5 Maršrutizavimas](./mcp-routing/README.md) | Maršrutizavimas | Sužinokite apie skirtingus maršrutizavimo tipus |
| [5.6 Tiesioginis modelio iškvietimas](./mcp-sampling/README.md) | Tiesioginis modelio iškvietimas | Pakeiskite nebenaudojamą „Sampling“ ribotais, aiškiai sukonfigūruotais teikėjo iškvietimais |
| [5.7 Mastelio keitimas](./mcp-scaling/README.md) | Mastelio keitimas | Sužinokite apie mastelio keitimą |
| [5.8 Sauga](./mcp-security/README.md) | Sauga | Apsaugokite MCP serverį |
| [5.9 Žiniatinklio paieškos pavyzdys](./web-search-mcp/README.md) | MCP žiniatinklio paieška | Python MCP serveris ir klientas, integruojami su SerpAPI, skirti žiniatinklio, naujienų ir produktų paieškai realiuoju laiku bei klausimams ir atsakymams. Pademonstruojamas kelių įrankių orkestravimas, išorinių API integracija ir patikimas klaidų apdorojimas. |
| [5.10 Srautinis duomenų perdavimas realiuoju laiku](./mcp-realtimestreaming/README.md) | Srautinis duomenų perdavimas | Duomenų srautinis perdavimas realiuoju laiku tapo būtinas šiandieniniame duomenimis grįstame pasaulyje, kuriame įmonėms ir programoms reikia nedelsiant pasiekti informaciją, kad sprendimai būtų priimami laiku. |
| [5.11 Žiniatinklio paieška realiuoju laiku](./mcp-realtimesearch/README.md) | Žiniatinklio paieška | Sužinokite, kaip MCP pakeičia žiniatinklio paiešką realiuoju laiku, pateikdamas standartizuotą konteksto valdymo būdą įvairiuose DI modeliuose, paieškos sistemose ir programose. |
| [5.12 Model Context Protocol serverių autentifikavimas naudojant Entra ID](./mcp-security-entra/README.md) | Autentifikavimas naudojant Entra ID | Microsoft Entra ID yra patikimas debesijos tapatybės ir prieigos valdymo sprendimas, padedantis užtikrinti, kad su MCP serveriu galėtų sąveikauti tik autorizuoti naudotojai ir programos. |
| [5.13 Microsoft Foundry agentų integracija](./mcp-foundry-agent-integration/README.md) | Microsoft Foundry integracija | Sužinokite, kaip integruoti Model Context Protocol serverius su Microsoft Foundry agentais, taip įgalinant galingą įrankių orkestravimą ir įmonių DI galimybes su standartizuotais išorinių duomenų šaltinių ryšiais. |
| [5.14 Konteksto inžinerija](./mcp-contextengineering/README.md) | Konteksto inžinerija | Sužinokite apie konteksto inžinerijos metodų galimybes MCP serveriuose, įskaitant konteksto optimizavimą, dinaminį konteksto valdymą ir veiksmingo raginimų projektavimo strategijas MCP sistemose. |
| [5.15 Pasirinktinis MCP transportas](./mcp-transport/README.md) | Pasirinktinis transportas | Sužinokite, kaip įdiegti pasirinktinius transporto mechanizmus specializuotiems MCP ryšio scenarijams. |
| [5.16 Išsami protokolo funkcijų apžvalga](./mcp-protocol-features/README.md) | Protokolo funkcijos | Įvaldykite išplėstines protokolo funkcijas, įskaitant eigos pranešimus, užklausų atšaukimą, išteklių šablonus ir klaidų apdorojimo šablonus. |
| [5.17 Priešiškas kelių agentų samprotavimas](./mcp-adversarial-agents/README.md) | Priešiški agentai | Naudokite du priešingas pozicijas ginančius agentus, kuriems prieinamas tas pats MCP įrankių rinkinys, kad struktūruotomis diskusijomis aptiktumėte haliucinacijas, išryškintumėte ribinius atvejus ir gautumėte geriau kalibruotus rezultatus. |
| [5.18 Priglobtas agentas su Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Pasirenkama – reikalinga debesija.** Sukurkite priglobtą Python arba .NET agentą, kuris įrankius gauna iš Microsoft Foundry įrankių rinkinio; prieš naudodami patvirtinimo reikalaujančius įrankius paklauskite naudotojo, nurodykite konkrečias įrankių rinkinio versijas ir naudokite įrankių paiešką. Reikalingi Azure (mokami ištekliai). |
| [5.19 Beta plėtiniai](./mcp-beta-extensions/README.md) | Plėtiniai | **Pasirenkama.** Palyginkite „Skills“, „Server Cards“ ir „Events“ pagal gyvavimo ciklo etapą ir datą, tada paleiskite vietinį „poll-mode Events“ pavyzdį. Nė viena iš šių funkcijų nėra privaloma pagrindinė funkcija. |
| [5.20 „Tasks“ plėtinys: grąžinkite užduotį, o ne pažadą](./mcp-tasks/README.md) | Plėtiniai | Suderinkite „Beta Tasks“ plėtinį, grąžinkite ilgai trunkančio įrankio iškvietimo patvarų užduoties identifikatorių, tada tikrinkite būseną, pateikite įvestį naudodami `tasks/update`, atšaukite ir tęskite po paleidimo iš naujo. „Tasks“ nenaudojamas, jei aiškiai neįjungtas. |
| [5.21 Šliuzo politika: autorizuokite užklausą, kurią šliuzas iš tikrųjų persiunčia](./mcp-gateway-policy/README.md) | Šliuzai | Patikrinkite maršrutizavimą ir `Mcp-Param-*` antraštes pagal turinį, autorizuokite pagal prieigos raktą, prireikus reikalaukite platesnių apimčių, perduokite W3C sekimo kontekstą ir saugiai pakartokite prarastus įrašymo veiksmus. Python ir TypeScript, pasirinktinai – APIM politika. |
| [5.22 Įmonių autentifikavimas: kas išdavė šį prieigos raktą ir kam?](./mcp-enterprise-auth/README.md) | Įmonių autorizavimas (pasirenkama) | Palyginkite naudotojo delegavimą, kliento kredencialus ir „Enterprise-Managed Authorization ID-JAG“ apsikeitimą pagal išdavėją ir auditoriją, naudodami tik vietinius išdavėjus. Python, TypeScript. |
## Paleidimas ir patikra

Vietiniams Python pavyzdžiams atidarykite PowerShell aplanke `05-AdvancedTopics` ir
sukurkite bei suaktyvinkite virtualiąją aplinką:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klientas išveda pasirinktą protokolą, įrankius, išteklių ir ribotą
stebėjimo rezultatą. Testavimo komanda pateikia sėkmingų ir nesėkmingų testų/suvestinę. Jei
PowerShell politika neleidžia suaktyvinti aplinkos, vietoj to naudokite `.\.venv\Scripts\python.exe`
komandą `python` kiekvienoje komandoje. Jei nepavyksta įdiegti priklausomybės,
prieš kartodami patikrinkite Python versiją ir paketo klaidos pranešimą.

Windows aplinkoje su Python 3.13.14 standartinio įvesties ir išvesties klientas bei neprisijungus naudojamas užrašų sąsiuvinis aptikimo metu užstrigo
ir baigėsi skirtasis laikas, kai nebuvo nustatyta `PYTHONUNBUFFERED=1`; nustačius ją, kaip parodyta,
abu veikė. Pagrindinė priežastis nežinoma, o sprendimas gali veikti
kitaip su Python 3.13.17. Jei aptikimas vis tiek baigiasi skirtajam laikui pasibaigus, naudokite
procesuose veikiančių eilių užduotį ir praneškite apie nesėkmę, o ne laikykite ją
sėkmingu paleidimu.

Čia pateikta [pavyzdžių rodyklė](./samples/README.md) susieja kiekvieną pamoką su vykdomuoju šaltinio kodu.
Testuose naudojami tikri oficialūs MCP klientai ir imituojamos debesijos/teikėjų ribos.
Čia pateiktam [neprisijungus naudojamam užrašų sąsiuviniui](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
nereikia debesijos kredencialų. Agentams integruoti naudokite Python tiltą
ir neprisijungus atliekamą protokolo užduotį.

**NEPATIKRINTA:** Veikiantis Azure/Foundry, išorinių tapatybės paslaugų teikėjų, SerpAPI
ir tarpininko diegimas čia nebuvo išbandyti, nes nebuvo prieinamų reikiamų išteklių
ir kredencialų. Apkrovos charakteristikos nebuvo matuotos;
išmatuokite jas savo diegimo aplinkoje.
Sintetiniai vietiniai duomenys aiškiai pažymėti ir
niekada nenaudojami kaip gamybinės aplinkos pakaitalas. Vietiniai aritmetiniai HTTP pavyzdžiai nėra apsaugoti diegimai;
naudokite OAuth pavyzdį apsaugotam transportui ir peržiūrėkite galiojančius
[autorizavimo](./mcp-security/README.md) reikalavimus.

## Papildomos nuorodos

Naujausios informacijos apie išplėstines MCP temas ieškokite:

- [MCP dokumentacijoje](https://modelcontextprotocol.io/)
- [MCP specifikacijoje (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub saugykloje](https://github.com/modelcontextprotocol)
- [Atvirojo pasaulinio žiniatinklio programų saugumo projekte (OWASP) rizikos][owasp] -
  Saugos rizikos ir jų mažinimo priemonės
- [Sherpa saugos seminare](https://azure-samples.github.io/sherpa/) -
  Praktiniuose saugos mokymuose

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Svarbiausios išvados

- Daugiarūšės MCP realizacijos išplečia DI galimybes už teksto apdorojimo ribų
- Plėskite įmonių diegimus, įvertinę horizontalųjį ir vertikalųjį mastelio keitimą
- Išsamios saugos priemonės apsaugo duomenis ir užtikrina tinkamą prieigos valdymą
- Integruokite Azure OpenAI ir Microsoft Foundry, nustatydami aiškias ribas
- Optimizuokite architektūrą ir apgalvotai valdykite išteklius

## Praktinė užduotis

Suprojektuokite konkrečiam naudojimo atvejui skirtą įmonės lygio MCP sprendimą:

1. Nustatykite savo naudojimo atvejo daugiarūšius reikalavimus
2. Apibrėžkite saugos priemones, būtinas slaptiems duomenims apsaugoti
3. Suprojektuokite plečiamą architektūrą, galinčią atlaikyti kintančią apkrovą
4. Suplanuokite integravimo su įmonių DI sistemomis taškus
5. Užfiksuokite galimus našumo trikdžius ir jų mažinimo strategijas

## Papildomi ištekliai

- [Azure OpenAI dokumentacija](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Microsoft Foundry dokumentacija](https://learn.microsoft.com/azure/foundry/)

---

## Kas toliau

3 etape pradėkite nuo [OAuth](./mcp-oauth2-demo/README.md). 5 etape
pradėkite nuo temos [integracija](./mcp-integration/README.md) arba pasirinkite temą pamokų lentelėje
ir pasirinkę dominančias temas tęskite nuo
[bendruomenės indėlio](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->