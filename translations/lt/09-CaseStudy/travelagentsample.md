# Atvejo analizė: Azure AI Travel Agents

## Apžvalga

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
yra kelių agentų etaloninė programa. Jos koordinatorius interpretuoja kelionės
užklausą ir per MCP klientus iškviečia specializuotus įrankius. MCP standartizuoja šias
įrankių sąveikas; pats MCP nekoordinuoja agentų ir nesaugo pokalbių.

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Lygis:** Vidutinis. **Trukmė:** 20–40 minučių, neįskaitant parengimo, atsisiuntimų
ir debesijos išteklių parengimo. Pirmiausia perskaitykite [dokumentacijos atvejo analizę](./docs-mcp/README.md)
Šiam tyrimui reikės naršyklės ir pateikto šaltinio; paleisti
programos nebūtina.

„ *Koordinatorius* – tai programos kodas, koordinuojantis veiksmus. MCP klientas
prijungia programą prie serverio, kuris pateikia operacijas, vadinamas įrankiais.

Šis aprašas pagrįstas pradiniu
[README, versijos c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
peržiūrėtu 2026 m. gruodžio 3 d. Čia nepatikrinta, ar išorinė programa suderinama su
MCP 2026-07-28. Architektūros aprašas nėra protokolo palaikymo ar parengties naudoti gamyboje įrodymas.
“

## Mokymosi tikslai

- Atskirkite programos veiksmų koordinavimą nuo prieigos prie MCP įrankių.
- Atsekite naudotojo užklausą specializuotose tarnybose ir atgal į naudotojo sąsają.
- Palyginkite veiksmų koordinavimo sistemas, išlaikydami tą pačią įrankių ribą.
- Nustatykite, kur priklauso diegimas, tapatybės valdymas, modelio išvados ir stebimumas.

## Architektūra

![Kelionių programos naudotojo sąsaja, koordinatoriai ir atskirai talpinami MCP įrankių serveriai](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

Pradiniame projekte aprašyti trys atskirai naudojami veiksmų koordinavimo variantai:
**LangChain.js**, **LlamaIndex.TS**, ir **Microsoft Agent Framework**. Kiekvienas
koordinatorius koordinuoja agentus ir MCP klientus. MCP serveriai įgyvendinti
nepriklausomai, naudojant Python, Node.js, Java ir .NET.

Aprašytos šios agentų atsakomybės:

| Komponentas | Atsakomybė |
|---|---|
| Kliento užklausos supratimas | Iš naudotojo užklausos išskirti kelionės pageidavimus. |
| Kelionės tikslo rekomendacija | Pagal šiuos pageidavimus pasiūlyti kelionės tikslus. |
| Kelionės maršruto planavimas | Sudaryti maršrutą ir kelionės planą. |
| Echo Ping | Pateikti nedidelį MCP serverio pavyzdį ryšiui patikrinti. |

Diegimui į Azure Container Apps naudojami konteineriai. Pradiniame README
taip pat aprašoma OpenTelemetry instrumentuotė ir Aspire Dashboard. Veiksmų
koordinatorius, modelio teikėjas ir MCP serveriai yra atskiros sritys: pakeitus
modelio galinį punktą, įrankio įvesties schema neturi keistis.

Nemanykite, kad kiekviename diegime yra Azure AI Search, kad MCP
serveris tvarko pokalbį arba kad tapatybės valdikliai įjungti vien todėl,
kad programa veikia Azure. Patikrinkite pasirinkto pradinio varianto
ir diegimo konfigūracijos ypatybes.

## Atsekite kelionės užklausą

Panagrinėkime užklausą: „Suplanuokite trijų dienų apsilankymą Paryžiuje su muziejais ir viešuoju
transportu.“

1. Naudotojo sąsaja siunčia užklausą pasirinktam programos koordinatoriui.
2. Užklausos supratimo komponentas išskiria kelionės tikslą, trukmę ir
   pageidavimus. Pagrindinė programa išsaugo jai reikalingą pokalbio būseną.
3. Koordinatorius per MCP klientus iškviečia atitinkamus kelionės tikslo ir
   maršruto įrankius. Kiekvienas serveris atskirai patikrina įrankio argumentus.
4. Koordinatorius sujungia įrankių rezultatus su modelio išvestimi ir grąžina planą
   į naudotojo sąsają.
5. Stebimumo priemonės užfiksuoja atskirus iškvietimus, kad būtų galima
   atskirti gedimus nuo neišsamios ar nepalaikomos rekomendacijos.

Tai koncepcinis aprašytų komponentų veikimo atsekimas, o ne užfiksuotas
vykdymas. Kelionių rekomendacijos nėra patvirtintos rezervacijos. Bet kokiam plėtiniui,
kuris atlieka rezervacijas ar mokėjimus, reikia aiškaus patvirtinimo ir serverio pusėje taikomo autorizavimo;
įrankių anotacijos yra užuominos, o ne leidimų vykdymo mechanizmas.

## Praktinis tyrimas

Pasirinkite atitinkamos versijos pradiniame projekte pateiktas
[parengimo ir architektūros instrukcijas](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
ir nekopijuokite pasenusio diegimo scenarijaus.

1. Susietame README raskite architektūros schemą ir pasirinkite vieną
   koordinatorių. Schemoje nurodykite naudotojo sąsają, koordinatorių ir įrankių serverius.
2. Užrašykite Paryžiaus užklausos kelią nuo naudotojo iki maršruto tarnybos
   ir atgal. Palyginkite jį su [pirmiau pateiktu koncepciniu atsekimu](#follow-a-travel-request).
3. Pasirinktinai: patikrinkite pasirinktą įgyvendinimą, kad atsektumėte įrankio schemą ir
   įgyvendinimą. Užrašykite jo įvestis, išvestis, duomenų šaltinius ir klaidas.
4. Jei vykdote savo aplinkoje, patikrinkite faktinę protokolo versiją.
   MCP 2026-07-28 atveju siųskite užklausą su `2026-07-28` versija lauke
   `_meta` (pavyzdžiui `server/discover`, tada patikrinkite `supportedVersions`),
   ir išvardykite bei iškvieskite tik skaitymo įrankį. Sėkmingas `initialize` pasikeitimas įrodo
   tik suderinamumą su senąja versija, o ne dabartinio protokolo palaikymą.
5. Palyginkite tą pačią įrankio ribą kitame veiksmų koordinavimo variante. Atskirai įvertinkite
   konkrečiai sistemai būdingą būseną, protokolo pranešimus ir verslo logiką.

Pradiniame projekte vietinei peržiūrai naudojami Docker Model Runner ir didelis modelis; tai
neįeina į šio modulio autonominių Python testų rinkinį. Diegiant Azure galima sukurti
mokamų išteklių. Prieš paleisdami peržiūrėkite būtinas sąlygas, išlaidų įverčius,
tapatybės nustatymus ir išteklių išvalymo instrukcijas.

Jei šaltinio kelias pasikeitė, vadovaukitės pirmiau nurodytu konkrečios versijos README, o ne manykite,
kad naujausia šaka yra identiška. Jei nepavyksta paleisti vietinio modelio ar konteinerio,
patikrinkite pradinio projekto būtinas sąlygas ir žurnalus; schemos užduočiai
diegti nereikia.

## Pasitikrinkite, ką išmokote

Kuris komponentas koordinuoja agentus? Tai daro koordinatorius; MCP perduoda
kliento ir serverio įrankių užklausas. Rekomendacija nėra patvirtinta rezervacija.
Rezervavimo įrankiui būtinas aiškus patvirtinimas, o autorizavimą reikia užtikrinti
serveryje, ne vien raginime.

## Pritaikomi principai

Veiksmų koordinavimą palikite programoje, pateikite siauras įrankių sąsajas ir
tikrinkite duomenis serverio riboje. Apsaugotiems HTTP įrankiams naudokite kiekvienos užklausos tapatybės nustatymą ir autorizavimą,
o ne pasikliaukite ankstesniu ryšiu ar
seanso identifikatoriumi. Apsaugotiems nuotoliniams serveriams pirmenybę teikite
[dabartiniam MCP autorizavimo srautui](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
; stdio kredencialus gaukite iš aplinkos.

Tai yra jūsų įgyvendinimo projektavimo rekomendacijos, o ne teiginiai, kad
kiekvienas pradinis variantas jas jau įgyvendina.

## Nuorodos

- [Azure AI Travel Agents pradinis kodas](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [MCP 2026-07-28 versijų valdymas](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Vietinis šiuolaikinės MCP dokumentacijos klientas](./docs-mcp/solution/python/README.md)

## Kas toliau

- Ankstesnė: [Dokumentacijos paieška](./docs-mcp/README.md)
- Pasirinktinė kita atvejo analizė: [Azure DevOps elementų atnaujinimas iš YouTube](./UpdateADOItemsFromYT.md)
- Grįžti į: [Atvejų analizės apžvalga](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->