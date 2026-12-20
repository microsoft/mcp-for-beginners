# Pažangi MCP sauga naudojant „Azure Content Safety“

Ši pamoka skirta [MCP specifikacijai 2026-07-28][mcp-spec].
Prieš pridėdami turinio tikrinimą, taikykite galiojančius [autorizacijos reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir [saugos geriausią praktiką](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
Turinio filtravimas yra vienas iš apsaugos sluoksnių,
o ne įrodymas, kad operacija autorizuota arba įrankio išvestis yra saugi.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Lygis:** Pradedančiųjų ir pažengusiųjų lygio koncepcija. **Numatoma trukmė:** 20 minučių,
neįskaitant parengimo.

**Būtinosios sąlygos:** Pirmiausia užbaikite [saugos pamoką](./README.md) Bandymas
**apeiti apsaugos priemones** yra mėginimas priversti DI sistemą nepaisyti jos apsaugos priemonių.
Turinio tikrinimas padeda aptikti teksto keliamą riziką; jis nenustato, ar skambinantysis
turi leidimą. Šiai koncepcijai nereikia „Azure“ paskyros ar diegimo.

## Mokymosi tikslai

Perskaitę šią koncepciją, galėsite:

- Apibūdinti, kaip turinio tikrinimas gali padėti atpažinti rizikingą tekstą.
- Paaiškinti, kodėl sėkmingo tikrinimo rezultatas nepakeičia autorizacijos.

Apie JWT ir MRTR skaitykite [pažangių temų apraše](./README.md#terms-for-the-advanced-references).

> **OWASP sprendžiama MCP rizika**: [MCP06 – ketinimų srauto nukreipimas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

„Azure Content Safety“ suteikia kelis galingus įrankius, galinčius padidinti jūsų MCP diegimų saugą. Jei norite praktiškai išbandyti diegimą, žr. [MCP saugos aukščiausiojo lygio susitikimo praktinį seminarą („Sherpa“)](https://azure-samples.github.io/sherpa/) 3 stovykla: I/O sauga.

## „Prompt Shields“

„Microsoft“ DI „Prompt Shields“ padeda aptikti tiesioginio ir netiesioginio promptų injekcijos
bandymus naudojant:

1. **Pažangus aptikimas**: Naudojamas mašininis mokymasis, siekiant atpažinti turinyje įterptas kenkėjiškas instrukcijas.
2. **Išryškinimas**: Transformuojamas įvesties tekstas, kad DI sistemos galėtų atskirti tinkamas instrukcijas nuo išorinių įvesčių.
3. **Skirtukai ir duomenų žymėjimas**: Pažymimos patikimų ir nepatikimų duomenų ribos.
4. **Integracija su „Content Safety“**: Veikia su „Azure AI Content Safety“, kad aptiktų bandymus apeiti apsaugos priemones ir žalingą turinį.
5. **Nuolatiniai naujinimai**: „Microsoft“ reguliariai atnaujina apsaugos mechanizmus, kad šie atremtų naujas grėsmes.

## „Azure Content Safety“ diegimas su MCP

Programa gali derinti kelias apsaugos priemones:
- Nuskaityti įvestis prieš jas apdorojant
- Patikrinti išvestis prieš jas grąžinant
- Naudoti žinomų žalingų šablonų blokavimo sąrašus
- Pasitelkti nuolat atnaujinamus „Azure“ turinio saugos modelius

## Išsaugokite užklausų ir pasitikėjimo ribas

Autorizuokite kiekvieną užklausą atskirai. Patikrinkite reikiamus `_meta` laukus
ir HTTP `MCP-Protocol-Version`, `Mcp-Method`, taip pat taikomas `Mcp-Name`
antraštes prieš perduodami užklausą apdoroti. Čia nėra MCP patvirtinimo ar protokolo seanso.
Naudokite `server/discover`, aiškius įrankio argumentus ir su pagrindiniu subjektu susietą būseną
kaip aprašyta [modulio kontroliniame sąraše](./README.md#secure-the-current-request-model).

Gautus dokumentus ir įrankio išvestį laikykite nepatikimais duomenimis net ir tada, kai
klasifikatorius juos patvirtina. Apribokite įrankių teises, užrakinkite prieigą prie failų sistemos
ir reikalaukite patvirtinimo atliekant jautrius veiksmus. Aptikimo sistema gali nepastebėti injekcijos;
ji niekada neturi suteikti naujų teisių ar pakeisti JWT/apimties tikrinimo.
MRTR bandymams iš naujo reikia pakartotinės autorizacijos ir turinio tikrinimo.

## Pasitikrinkite, ar supratote

Autorizuotas skambinantysis paprašo apibendrinti gautą dokumentą. Turinio
tikrinimo paslauga dokumente nieko įtartino neaptinka, tačiau jame yra instrukcija
išsiųsti kitus failus kitur. Ar asistentas turėtų juos išsiųsti?

**Atsakymas:** Ne. Aptikimo sistema gali nepastebėti atakos, o sėkmingas tikrinimo
rezultatas nesuteikia leidimo siųsti failus. Laikykite dokumentą nepatikimais duomenimis ir atskirai
patikrinkite, ar siūlomam veiksmui suteiktas leidimas, ir, kai tinka, paprašykite jį patvirtinti.

## „Azure Content Safety“ ištekliai

Norėdami sužinoti daugiau apie „Azure Content Safety“ diegimą savo MCP serveriuose, peržiūrėkite šiuos oficialius išteklius:

1. [„Azure AI Content Safety“ dokumentacija](https://learn.microsoft.com/azure/ai-services/content-safety/) – oficiali „Azure Content Safety“ dokumentacija.
2. [„Prompt Shield“ dokumentacija](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – sužinokite, kaip apsisaugoti nuo promptų injekcijos atakų.
3. [„Content Safety“ API nuoroda](https://learn.microsoft.com/rest/api/contentsafety/operation-groups) – išsami API nuoroda, skirta „Content Safety“ diegti.
4. [Trumpasis vadovas: „Azure Content Safety“ su C#](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text?pivots=programming-language-csharp) – trumpas diegimo vadovas naudojant C#.
5. [„Content Safety“ klientų bibliotekos](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text) – klientų bibliotekos įvairioms programavimo kalboms.
6. [Bandymų apeiti apsaugos priemones aptikimas](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) – konkrečios gairės, kaip aptikti bandymus apeiti apsaugos priemones ir nuo jų apsisaugoti.
7. [„Azure AI“ saugos geriausia praktika](https://learn.microsoft.com/azure/security/fundamentals/ai-security-best-practices) – daugiasluoksnės apsaugos gairės, įskaitant turinio filtravimą ir „Prompt Shields“.

Išsamesnį diegimo aprašą rasite mūsų [„Azure Content Safety“ diegimo vadove](./azure-content-safety-implementation.md).

## Svarbiausia mintis

Turinio tikrinimas padeda atpažinti rizikingą tekstą, tačiau nepaverčia nepatikimo turinio
autorizuota instrukcija.

## Kas toliau

- Ankstesnė: [Saugos pamoka](./README.md)
- Pasirinktinė kita pamoka: [„Azure Content Safety“ diegimo šablonas](./azure-content-safety-implementation.md)
- Grįžti į: [Saugos modulio apžvalga](./README.md)
- Tęskite pagrindinį mokymosi kelią: [Paprastas autentifikavimas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->