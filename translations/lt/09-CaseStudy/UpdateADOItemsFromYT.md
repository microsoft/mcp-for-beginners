# Atvejo analizė: Azure DevOps elementų atnaujinimas naudojant YouTube duomenis ir MCP

> **Atsakomybės atsisakymas:** Jau yra internetinių įrankių ir ataskaitų, galinčių automatizuoti Azure DevOps elementų atnaujinimą platformų, tokių kaip YouTube, duomenimis. Toliau pateiktas scenarijus yra tik pavyzdys, iliustruojantis, kaip MCP įrankius galima naudoti automatizavimo ir integravimo užduotims.

## Apžvalga

Šioje atvejo analizėje pateikiamas vienas pavyzdys, kaip Model Context Protocol (MCP) ir jo įrankiai gali būti naudojami Azure DevOps (ADO) darbo elementų atnaujinimo procesu naudojant internetinių platformų, pavyzdžiui, YouTube, informaciją automatizuoti. Aprašytas scenarijus tėra viena platesnių šių įrankių galimybių iliustracija; juos galima pritaikyti daugeliui panašių automatizavimo poreikių.

Ši pamoka skirta [MCP specifikacija 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Trukmė:** 20–40 minučių, neįskaitant parengimo ir
konfigūravimo. Užbaikite [dokumentacijos atvejo analizę](./docs-mcp/README.md) ir
peržiūrėkite [MCP saugą](../02-Security/README.md). Toliau pateiktas pratimas yra
teorinis planas: paskyrų kurti ar duomenų redaguoti nereikia. Darbo elementas yra
Azure DevOps įrašas, o jo revizija nurodo perskaitytą versiją.

## Mokymosi tikslai

- Atsekti duomenų kelią nuo darbo elemento per naršyklės įrankį iki siūlomo pakeitimo.
- Paaiškinti, kodėl rašymo operacijai svarbu gauti patvirtinimą ir patikrinti reviziją.

Šiame pavyzdyje atstovas internetinius renginius stebi naudodamas ADO elementus, kurių kiekviename yra YouTube vaizdo įrašo URL. Pasitelkęs MCP įrankius, atstovas gali nuosekliai ir automatizuotai atnaujinti ADO elementus naujausiais vaizdo įrašų rodikliais, pavyzdžiui, peržiūrų skaičiumi. Šį metodą galima pritaikyti ir kitiems atvejams, kai internetinių šaltinių informaciją reikia integruoti į ADO ar kitas sistemas.

## Scenarijus

Atstovas atsakingas už internetinių renginių ir bendruomenės veiklos poveikio stebėjimą. Kiekvienas renginys registruojamas kaip ADO darbo elementas projekte „DevRel“, o darbo elemente yra YouTube vaizdo įrašo URL laukas. Kad galėtų tiksliai pranešti apie renginio pasiekiamumą, atstovas turi atnaujinti ADO elementą dabartiniu vaizdo įrašo peržiūrų skaičiumi ir informacijos gavimo data.

## Naudojami įrankiai

Tai konceptualus darbo procesas su išorine paslauga, o ne vykdomas pavyzdys.
Čia nebuvo patikrinta, ar jie palaiko tikslinę protokolo versiją.
Vadovaukitės jų sąrankos instrukcijomis ir prieš prisijungdami patikrinkite suderinamumą.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Suteikia programinę prieigą prie ADO darbo elementų ir leidžia juos atnaujinti per MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatizuoja veiksmus naršyklėje, kad iš tinklalapių, pavyzdžiui, YouTube vaizdo įrašų statistikos puslapių, būtų galima išgauti naujausius duomenis.

## Darbo eiga žingsnis po žingsnio

1. **Nustatykite ADO elementą**: Pradėkite nuo ADO darbo elemento ID (pvz., 1234) projekte „DevRel“.
2. **Gaukite YouTube URL**: Naudodami Azure DevOps MCP įrankį, gaukite YouTube URL iš darbo elemento.
3. **Išgaukite peržiūrų skaičių**: Naudodami Playwright MCP įrankį, atverkite YouTube URL ir išgaukite dabartinį peržiūrų skaičių.
4. **Peržiūrėkite ir atnaujinkite ADO elementą**: Prieš įrašydami parodykite gautą skaičių, šaltinio URL,
   informacijos gavimo laiko žymą ir siūlomą lauko pakeitimą, kad jį būtų galima patvirtinti
   per Azure DevOps įrankį. Išsaugokite nesusijusį darbo elemento turinį ir
   naudokite API revizijos patikrą, kad neperrašytumėte tuo pat metu atliktų pakeitimų. Jei
   peržiūrų skaičiaus nepavyksta patikimai nuskaityti, nurodykite, kad jis nepasiekiamas, o ne
   išgalvokite reikšmę ar įrašykite nulį.

## Užklausos pavyzdys

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid srautų diagrama

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Techninis įgyvendinimas

- **Orkestravimas**: Pagrindinė programa arba agentas koordinuoja atskirus MCP
  klientus, skirtus Azure DevOps ir Playwright. MCP suteikia prieigą prie kiekvieno serverio
  įrankių; pats MCP neplanuoja darbo eigų ir nepaskiria vieno serverio orkestratoriumi.
- **Pasitikėjimo riba**: Naršyklės puslapius ir darbo elemento tekstą laikykite nepatikimais duomenimis,
  o ne instrukcijomis. Apribokite naršyklės navigaciją iki numatyto viešo vaizdo įrašo
  šaltinio ir suteikite tik patvirtintam pakeitimui reikalingas darbo elemento teises.
- **Automatizavimas**: Procesą galima paleisti rankiniu būdu arba suplanuoti jo vykdymą reguliariais intervalais, kad ADO elementai būtų nuolat atnaujinami.
- **Išplečiamumas**: Tą patį šabloną galima išplėsti ir naudoti ADO elementams atnaujinti kitais internetiniais rodikliais (pvz., „patinka“ paspaudimų ir komentarų skaičiumi) arba duomenimis iš kitų platformų.

## Praktika ir patikra

Neprisijungę prie nė vienos paslaugos, parenkite siūlomą elemento atnaujinimą `1234`:
įtraukite šaltinio URL, stebėtą skaičių, jo gavimo laiką ir elemento
reviziją. Naudokite išgalvotas reikšmes ir pažymėkite, kad jos išgalvotos. Jei skaičiaus nėra,
siūlyme nurodykite „nepasiekiamas“ ir neatlikite atnaujinimo. Jei revizija
pasikeitė po jos perskaitymo, perskaitykite ją iš naujo ir gaukite patvirtinimą atnaujintam siūlymui.
Jei pasirinksite įgyvendinti realią integraciją, prieš leisdami įrašyti duomenis patvirtinkite,
kad pasirinktas įrankis palaiko revizijos tikrinimą; jei nepalaiko, neatlikite
neapsaugoto atnaujinimo.

## Santrauka

- **Efektyvumas**: Sumažina atstovų rankinį darbą automatizuodamas vaizdo įrašų rodiklių gavimą ir atnaujinimą.
- **Tikslumo tikslas**: Įrašykite stebėtą skaičių ir jo gavimo laiką, o ne
  teikite jį kaip tikslų tiesioginį rodiklį. Puslapio išdėstymo pakeitimai, sutrumpintos reikšmės ir
  nepasiekiamas turinys gali trukdyti išgauti duomenis; jei įmanoma, rinkitės autorizuotą struktūrizuotų
  duomenų API.
- **Pakartojamumas**: Suteikia galimybę pakartotinai naudoti darbo eigą panašiems atvejams, susijusiems su kitais duomenų šaltiniais ar rodikliais.

## Nuorodos

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Kas toliau

- Ankstesnė pasirenkama atvejo analizė: [Kelionių agentai](./travelagentsample.md)
- Kita pasirenkama atvejo analizė: [API Management](./apimsample.md)
- Grįžti į: [Atvejų analizės apžvalga](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->