# Priešiškas kelių agentų samprotavimas naudojant MCP

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17**, `mcp` **2.3.0**, ir `openai` **3.44.0**, nurodytas faile
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatyta trukmė – 60–120 minučių**, neįskaitant sąrankos, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Čia „priešiškas“ reiškia, kad agentai sąmoningai apsvarsto priešingus argumentus;
tai nesuteikia jiems leidimo apeiti įrankių apsaugos priemones.
Atskaitos metodas – tai palyginimo būdas, pavyzdžiui, atsakyti į tuos pačius klausimus
pasitelkus vieną agentą, su kuriuo vertinate debatus.

## Mokymosi tikslai

- Suteikite nepriklausomiems agentams priešingus samprotavimo vaidmenis, paremtus bendrais MCP įrodymais.
- Išsaugokite duomenų kilmę ir kartu išlaikykite atskirus kiekvieno agento pokalbius.
- Pridėkite ribotą teisėjo žingsnį, kuriame nurodomas neapibrėžtumas.
- Atskirkite susitarimą po debatų nuo teisingumo ir centralizuotai užtikrinkite įrankių naudojimo politiką.

## Išnagrinėkite pavyzdį

Funkcija [debatų funkcija](../../../../05-AdvancedTopics/samples/debate.py) naudoja dabartinį teikėjo SDK ir
oficialų MCP `Client`. Ji per jį gauna tuos pačius tik skaityti skirtus įrodymus
`route_query`, tada perduoda juos dviem nepriklausomiems Responses iškvietimams:

| Vaidmuo | Nurodymas |
| --- | --- |
| Už | Pagrįskite teiginį, nurodydami šaltinį ir neapibrėžtumą |
| Prieš | Pateikite argumentų prieš teiginį, remdamiesi tais pačiais įrodymais |
| Teisėjas | Palyginkite abu argumentus su įrodymais; susitarimas nėra įrodymas |

`asyncio.TaskGroup` apriboja dvi lygiagrečias argumentavimo užduotis ir atšaukia
kitą užduotį, jei viena nepavyksta. Rezultatus įvertina trečias, atskiras teikėjo iškvietimas.
Kiekvieno argumento išvestis apribota iki 400 žetonų, o teisėjo – iki 500 žetonų.
Agentai nėra kuriami rekursyviai ir nėra neriboto debatų ciklo.

Įrodymai paimti iš aiškiai apibrėžto sintetinių duomenų rinkinio faile
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Jis nepateikiamas kaip
tikros oro sąlygos ar kaip pakaitalas, jei teikėjas nepasiekiamas. Tiesioginiam tyrimo
pratimui sąmoningai pakeiskite jį
[išbandytu paieškos serveriu](../web-search-mcp/README.md), išsaugodami URL ir datas.

## Paleidimas ir testavimas

Iš `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

Testas iškviečia `debate` naudojant tikrą modernų MCP klientą ir imituojamą
teikėją. Tikrinami bendri įrodymai, priešingi vaidmenys, atskiri iškvietimai,
teisėjui pateikiama įvestis, išvesties limitai ir klaidų apdorojimas. „
[Foundry tiltas](../mcp-foundry-agent-integration/README.md) pateikia
tiesioginės prieglobos programos diegimo ir prisijungimo duomenų šabloną.

Norėdami iškviesti debatus iš tos prieglobos programos, pateikite sukonfigūruotą teikėjo klientą,
`Client(..., mode="2026-07-28")`, diegimo pavadinimą ir apibrėžtą teiginį.
Teikėjo prisijungimo duomenų nelaikykite raginimuose ar įrankių argumentuose.
Vietiniais testais netikrinami tiesioginiai modelių debatai ir nenustatoma, ar
pagerėja kokybė, taip pat netikrinama debesijos sąskaitų elgsena. Tam įvertinti reikia prisijungimo duomenų
ir vertinimo duomenų rinkinio.

## Ribos ir sauga

Du agentai gali remtis ta pačia klaidinga prielaida. Teisėjas gali teikti pirmenybę sklandžiam tekstui, o ne įrodymams.
Vertinkite šį metodą, palygindami su vieno agento atskaitos metodu ir naudodami
klausimus su žinomais atsakymais, citatų tikrinimą ir žmogaus atliekamą peržiūrą. Matuokite ne tik klaidų dažnį, bet ir papildomą
delsą bei išlaidas.

Prieiga prie įrankių tebėra pagrindinio/serverio politikos sprendimas. Priešingi vaidmenys nesuteikia
leidimo vykdyti kodą, naršyti privačius išteklius ar apeiti patvirtinimo procedūras.
Šiame pavyzdyje sąmoningai nepateikiamas joks savavališko kodo vykdymo įrankis.
Gautas tekstas lieka nepatikimais duomenimis, net jei jį cituoja abu agentai.

MCP neturi protokolo seanso, kuris netiesiogiai bendrintų agentų pokalbių istoriją. Ši
funkcija atskiriems teikėjo iškvietimams perduoda aiškų įrodymų rinkinį.
Jei išsaugote debatų artefaktus, susiekite jų identifikatorius su autentifikuotu subjektu,
apribokite saugojimo laiką ir iš naujo patikrinkite teises į skaitymą.

## Praktinė užduotis

Sukurkite nedidelį vertinimo rinkinį, kuriame būtų dviprasmiškų ir klaidingų teiginių. Palyginkite
vieno agento, debatų ir žmogaus peržiūrėtus rezultatus. Įtraukite teikėjo gedimo atvejį
ir patvirtinkite, kad programa praneša apie gedimą, o ne išgalvoja
argumentą ar skelbia, kad pasiektas sutarimas.

## Patikra ir apibendrinimas

Jei abu agentai sutaria, ar teiginys įrodytas? Ne. Jie gali remtis ta pačia klaidinga prielaida
arba klaidinančiais įrodymais. Nepriklausomai patikrinkite šaltinius ir palyginkite debatus
su atskaitos metodu; prieglobos programa ir toliau taiko tas pačias įrankių teises.

## Kas toliau

**Ankstesnė tema:** [protokolo funkcijos](../mcp-protocol-features/README.md) ·
**Kita tema:** grįžkite į [pažangių temų rodyklę](../README.md) ir pasirinkite kitą temą.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->