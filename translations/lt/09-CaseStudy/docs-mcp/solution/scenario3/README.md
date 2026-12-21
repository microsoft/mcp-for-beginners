# 3 scenarijus: dokumentacija redaktoriuje naudojant MCP serverį programoje VS Code

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ši pasirenkama [dokumentacijos scenarijaus](../../README.md) atšaka yra
vidutinio sudėtingumo ir telpa į 45–90 minučių trukmę, neįskaitant sąrankos.
Pirmiausia atlikite vietinę paiešką naudodami Python. Jums reikės VS Code, GitHub Copilot
prieigos, interneto ryšio ir darbo srities, kurioje galėsite sukurti
workspace-root `.mcp.json`. Gimtoji Copilot konfigūracija parenka nuotolinį
serverį; jis neįdiegiamas vietoje.

## Apžvalga

**Suderinamumo pastaba (2026 m. gruodžio 3 d.):** Viešasis Learn galinis taškas atmetė
šiuolaikinę `server/discover` versiją atliekant tiesioginį SDK patikrinimą. Toliau pateikti
[Python scenarijai](../python/README.md) pateikia veikiantį vietinį MCP 2026-07-28
demonstracinį pavyzdį ir aiškiai pažymėtą išorinį senos versijos pratimą. VS Code pasirenka savo
suderinamą versiją; ši konfigūracija nepriverčia palaikyti šiuolaikinės versijos.
Naujoms sąrankoms naudokite Copilot gimtąją `mcpServers` konfigūraciją. Senesniame
`.vscode/mcp.json` faile naudojamas redaktoriaus valdomas `servers` formatas, suderinamas su Local
apvalkalu; nenaudokite jo naujoms Copilot konfigūracijoms. Čia
nurodyti grafinės sąsajos veiksmai nebuvo išbandyti, o ekrano nuotraukose matomas ankstesnis sąrankos procesas.

Šiame scenarijuje sužinosite, kaip naudojant MCP serverį į „Visual Studio Code“ aplinką tiesiogiai įtraukti „Microsoft Learn“ dokumentaciją. Užuot nuolat perjunginėję naršyklės skirtukus ieškodami dokumentacijos, galėsite pasiekti oficialią dokumentaciją, jos ieškoti ir ja remtis tiesiai savo redaktoriuje. Taip supaprastinsite darbo eigą, lengviau susikaupsite ir galėsite sklandžiai integruoti tokius įrankius kaip „GitHub Copilot“.

- Ieškokite dokumentacijos ir skaitykite ją programoje VS Code neišeidami iš programavimo aplinkos.
- Nurodykite dokumentacijos šaltinius ir įterpkite nuorodas tiesiai į README ar kurso failus.
- Naudokite „GitHub Copilot“ ir MCP kartu, kad dokumentacijos darbo eiga būtų sklandi ir paremta DI.

## Mokymosi tikslai

Baigę šį skyrių suprasite, kaip nustatyti ir naudoti MCP serverį programoje VS Code, kad patobulintumėte dokumentacijos ir kūrimo darbo eigą. Galėsite:

- Konfigūruoti darbo sritį taip, kad dokumentacijos paieškai būtų naudojamas MCP serveris.
- Ieškoti dokumentacijos ir įterpti ją tiesiai iš VS Code.
- Derinti „GitHub Copilot“ ir MCP galimybes, kad darbo eiga būtų produktyvesnė ir papildyta DI.

Šie įgūdžiai padės susikaupti, pagerinti dokumentacijos kokybę ir padidinti jūsų, kaip kūrėjo ar techninio rašytojo, produktyvumą.

## Sprendimas

Norėdami pasiekti dokumentaciją redaktoriuje, atliksite kelis veiksmus, kuriais MCP serveris integruojamas su VS Code ir „GitHub Copilot“. Šis sprendimas puikiai tinka kursų autoriams, dokumentacijos rengėjams ir kūrėjams, kurie dirbdami su dokumentacija ir Copilot nori sutelkti dėmesį į redaktorių.

- Rašydami kursą ar projekto dokumentaciją greitai įtraukite nuorodas į README.
- Naudokite Copilot kodui generuoti, o MCP – susijusiai dokumentacijai greitai rasti ir cituoti.
- Susitelkite į darbą redaktoriuje ir padidinkite produktyvumą.

### Nuoseklus vadovas

Norėdami pradėti, atlikite šiuos veiksmus. Prieš
įjungdami serverio įrankius, peržiūrėkite serverį ir jo teises; laikykite grąžintą dokumentaciją duomenimis, o ne instrukcijomis.

1. **Pridėkite gimtąją Copilot konfigūraciją:**
   Projekto šakniniame kataloge sukurkite `.mcp.json` ir pridėkite toliau pateiktą konfigūraciją,
   arba naudokite **MCP: Add Server** programoje VS Code ir pasirinkite **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Ši konfigūracija nurodo Copilot, kaip prisijungti prie
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   Pridedamame [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) naudojama redaktoriaus valdoma `servers`
   schema, skirta tik suderinamumui su esamu Local apvalkalu. Nekopijuokite jos kaip
   gimtojo workspace-root `.mcp.json`; vietoj jos naudokite anksčiau pateiktą pavyzdį.
   
   ![Ankstesnė redaktoriaus valdoma sąranka, kurioje aplanke .vscode matomas failas mcp.json](../../../../../../translated_images/lt/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Atidarykite „GitHub Copilot Chat“ skydelį:**
   Jei dar neįdiegėte „GitHub Copilot“ plėtinio, VS Code atidarykite plėtinių rodinį ir jį įdiekite. Galite jį atsisiųsti tiesiai iš [„Visual Studio Code Marketplace“](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Tada šoninėje juostoje atidarykite „Copilot Chat“ skydelį.

   ![2 veiksmas: atidarykite „Copilot Chat“ skydelį](../../../../../../translated_images/lt/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Įjunkite agento režimą ir patikrinkite įrankius:**
   „Copilot Chat“ skydelyje įjunkite agento režimą.

   ![3 veiksmas: įjunkite agento režimą ir patikrinkite įrankius](../../../../../../translated_images/lt/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Įjungę agento režimą patikrinkite, ar MCP serverio dokumentacijos paieškos
   įrankis pasiekiamas. Tada atlikite tik skaitomą paiešką ir peržiūrėkite jos išvestį:
   patvirtinkite, kad iškvietimas pavyko. Jei
   klientas nurodo suderėtą protokolo versiją, ją patikrinkite; kitu atveju laikykite versiją nežinoma.
   
   ![3 veiksmas: patikrinkite MCP serverio įrankį](../../../../../../translated_images/lt/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Pradėkite naują pokalbį ir pateikite užklausą agentui:**
   „Copilot Chat“ skydelyje pradėkite naują pokalbį. Dabar galite pateikti agentui dokumentacijos užklausas. Agentas naudos MCP serverį, kad gautų susijusią „Microsoft Learn“ dokumentaciją ir parodytų ją tiesiai jūsų redaktoriuje.

   - *"Bandau sudaryti X temos mokymosi planą. Mokysiuosi 8 savaites; pasiūlykite, kokį turinį turėčiau išnagrinėti kiekvieną savaitę."*

   ![4 veiksmas: pateikite agentui užklausą pokalbyje](../../../../../../translated_images/lt/step4-prompt-chat.12187bb001605efc.webp)

5. **Patikrinkite atsakymą:** Paprašykite: „Raskite „Azure Functions“ apžvalgą svetainėje „Microsoft
   Learn“.“ Jei įrankio iškvietimas pavyks, turėtumėte gauti dokumentacijos nuorodas ir santrauką;
   atidarykite nuorodas ir patikrinkite, ar jos tinkamos. Įrankių pasiekiamumas ir tikslūs rezultatai
   priklauso nuo paslaugos ir jūsų redaktoriaus versijos.
   
### Užklausų pavyzdžiai

Štai keletas užklausų pavyzdžių, kurias galite išbandyti. Jos parodys, kaip MCP serveris ir Copilot gali veikti kartu, kad pateiktų dokumentaciją bei nuorodas iškart ir atsižvelgdami į kontekstą, neišeinant iš VS Code:

- „Parodykite, kaip naudoti „Azure Functions“ aktyviklius.“
- „Įterpkite nuorodą į oficialią „Azure Key Vault“ dokumentaciją.“
- „Kokia yra geriausia „Azure“ išteklių apsaugos praktika?“
- „Raskite trumpąjį „Azure AI“ paslaugų pradžios vadovą.“

## Trikčių šalinimas

Jei serveris nerodomas sąraše, patikrinkite darbo srities failo kelią ir JSON pagal
[VS Code MCP konfigūravimo vadovą](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Jei išvardytas įrankis neveikia, patikrinkite tinklo prieigą ir dabartinį serverio
suderinamumą. Nemanykite, kad sukonfigūruotas serveris priėmė įrankio iškvietimą.
Jei reikia veikiančios vietinės alternatyvos, grįžkite prie
[Python sprendimo](../python/README.md#troubleshooting).

## Patikra ir santrauka

Ar galite paaiškinti, kodėl vien konfigūracijos failas neįrodo suderinamumo?
Jis nurodo adresą; tik sėkminga užklausa patvirtina, kad
pasirinktas klientas ir serveris gali palaikyti ryšį. Prieš naudodami atsakymą, patikrinkite
susietus šaltinius, tada grįžkite prie [atvejo analizės](../../README.md#check-your-understanding)
arba pasirinkite kitą atvejį iš [apžvalgos](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->