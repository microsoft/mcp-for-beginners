# Protokolo funkcijos būsenos neturinčioje MCP programoje

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Visuose vykdomuose Python pavyzdžiuose naudojama **3.13.17** ir oficialusis `mcp` SDK
**2.3.0**. Įdiekite [requirements-test.txt](../../../../05-AdvancedTopics/requirements-test.txt) skirtą
`pytest` **9.2.0** ir prisegtą priklausomybių rinkinį.

**5 etapas · Pažengusiesiems · Numatyta trukmė – 60–120 min.**, neįskaitant parengimo, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md),
tada paruoškite [vietinę testavimo aplinką](../README.md#run-and-validate).
Galiojimo laikas (TTL) nurodo, kiek laiko galima pakartotinai naudoti talpykloje saugomą rezultatą.
JSON-RPC yra pranešimų formatas, naudojamas užklausoms, atsakymams ir klaidoms.
Serverio siunčiami įvykiai (SSE) perduoda serverio įvykius per HTTP.

## Mokymosi tikslai

- Atrasti serverio galimybes neatliekant inicijavimo pasikeitimo.
- Išbandyti įrankius, išteklius, išteklių šablonus ir raginimus.
- Pranešti apie užklausos apimties eigą ir išvalyti atšauktą darbą.
- Užbaigti kelių užklausų ir atsakymų ciklų užklausą (MRTR).
- Atskirti protokolo klaidas nuo įrankio vykdymo nesėkmių.
- Taikyti dabartines talpyklos užuominas, registravimo taisykles ir plėtinių ribas.

## Paleiskite tikruosius pavyzdžius

Iš `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Serveris [serveris](../../../../05-AdvancedTopics/samples/advanced_server.py) ir
[klientas](../../../../05-AdvancedTopics/samples/advanced_client.py) yra vykdomasis šios
pamokos pradinis kodas. Klientas paleidžia tikrą stdio antrinį procesą su `sys.executable`,
naudoja `Client(..., mode="2026-07-28")`, taip pat iškviečia aptikimo, įrankių sąrašo,
išteklių nuskaitymo, raginimo gavimo ir įrankio su naudotojo įvesties užklausa operacijas. Jis neiškviečia
`initialize()` ir nereklamuoja Roots, Sampling ar Logging.

Klientas išveda `Protocol: 2026-07-28 complete`, įrankių sąrašą, išteklių
ir trumposios bei stebėjimo priemonių rezultatus. Testavimo komanda pateikia
sėkmių/ir nesėkmių suvestinę. Jei `mcp` importuoti nepavyksta, aktyvinkite aplinką iš
modulio [sąrankos](../README.md#run-and-validate) ir vėl paleiskite komandas.

## Aptikimas ir užklausos metaduomenys

`server/discover` skelbia palaikomas versijas, galimybes ir serverio
tapatybę. Kiekviena užklausa atskirai pateikia savo versiją ir kliento
galimybes per `_meta`; rekomenduojama nurodyti kliento tapatybę. SDK
automatiškai užpildo šiuos laukus. Aptikimas nėra autentifikuota sesija ar leidimo
suteikimas. Nepasitikėkite kliento tapatybės metaduomenimis kaip skambinančiojo įrodymu.

Klientas aiškiai iškviečia `client.session.send_discover("2026-07-28")`,
patikrina gautą `DiscoverResult`, ir ją pritaiko. SDK 2.3.0 versijoje priverstinis
šiuolaikinis režimas gali iš anksto užpildyti sintetinį aptikimo rezultatą; vien tai, kad vėliau iškviečiamas
`session.discover()` , neįrodo, kad buvo atliktas tinklo zondavimas.
Pritaikius tikrąjį rezultatą atnaujinami vietiniai metaduomenys, bet nesukuriama protokolo
sesija.

Sėkminguose įprastuose rezultatuose yra `resultType: "complete"`. Aptikimo rezultatuose,
sąrašuose, išteklių nuskaitymo ir išteklių šablonų sąrašo rezultatuose taip pat yra `ttlMs`
ir `cacheScope`. Nulinė TTL reikšmė reiškia, kad šviežumo laikotarpiu rezultatas pakartotinai nenaudojamas. Privatūs talpykloje saugomi duomenys
turi likti pasiekiami tik įgaliotam naudotojui, net jei ištekliaus URI sutampa.
Pateikite deterministinę įrankių tvarką; ji nebūtinai turi būti abėcėlinė.

## MRTR

Įrankiui `prepare_brief` reikalingas neskelbtinas auditorijos pasirinkimas:

1. Klientas iškviečia įrankį ir nurodo temą.
2. Serveris patikrina kliento galimybę pateikti papildomos informacijos užklausą ir grąžina
   `InputRequiredResult` su `elicitation/create` užklausa ir objekto schema.
3. Klientas surenka auditorijos informaciją ir pakartotinai iškviečia tą patį įrankį su
   `inputResponses`, naudodamas naują JSON-RPC užklausos ID.
4. Serveris nuskaito `ctx.input_responses`, patikrina atsakymą ir grąžina
   užbaigtą santrauką.

Aukšto lygio `Client` apdoroja pakartotinius bandymus per savo atgalinio iškvietimo funkciją. Testas taip pat
naudoja `client.session.call_tool(..., allow_input_required=True)` tarpiniam rezultatui patikrinti
ir atsakymui aiškiai pateikti. SDK 2.3.0 pasenęs
`ctx.elicit()` atgalinio kanalo pagalbinis įrankis sąmoningai **nenaudojamas** šiuolaikiniame
serveryje. Prieš patvirtinant atsakymą neatliekamas joks šalutinių poveikių turintis darbas.

Nepermatomą `requestState`, jei jis pateikiamas, būtina atkartoti nepakeistą. Apsaugokite
serverio būseną, turinčią įtakos prieigai ar verslo logikai, susiedami ją su vientisumu, subjektu,
užklausos parametrais ir galiojimo pabaiga. Vienkartiniams veiksmams taip pat reikia serverio pusėje
apsaugoti nuo pakartojimo. Šiam tik skaitymui skirtam auditorijos pavyzdžiui nereikia tęstinės
būsenos; papildomos informacijos užklausa nelaikoma autentifikavimu ar veiksmo patvirtinimu.

## Eigos pranešimai ir atšaukimas

`stream_observations` apdoroja riboto dydžio sintetinę paketų seką. Apdorojus kiekvieną
įrašą sukuriamas `ctx.report_progress(...)`; rezultatas grąžinamas tik
užbaigus paketą. Klientas pateikia eigos atgalinio iškvietimo funkciją, kad gautų šiuos
su užklausa susietus pranešimus.

Naudokite atšaukimą stebinčius await iškvietimus, riboto dydžio paketus, terminus ir `finally`
išvalymą. Neužfiksuokite `BaseException` atšaukimo ir jo neužgniaužkite. Atšaukus
MCP užklausą, tolesnės sistemos įrašymas neatšaukiamas. Prieš pakartotinai siunčiant nutrūkusią
užklausą, įvertinkite, ar programai reikia idempotentiškumo rakto.

Ilgalaikiai pakeitimų pranešimai priklauso `subscriptions/listen`, pasirinktinai įjungiamam
srautui po POST atsakymo, o ne atskiram GET ar visai sesijai skirtam SSE kanalui.
Vienos operacijos eigos pranešimai lieka tos operacijos atsakymo sraute.

## Ištekliai, raginimai ir klaidos

Serveris pateikia `lesson://catalog`, šabloną
`lesson://documents/{document}`ir `review_evidence`. Dokumento parametras
įtrauktas į leidžiamų reikšmių sąrašą, o ne interpretuojamas kaip failų sistemos kelias. Raginimas
sukuria siūlomą modelio įvestį; tai nėra vykdoma autorizavimo politika.

| Nesklandumas | Dabartinis apdorojimas |
| --- | --- |
| Nepalaikoma versija | JSON-RPC `-32022`, nurodomos palaikomos versijos |
| HTTP maršruto parinkimo/antraštės neatitikimas | JSON-RPC `-32020` |
| Trūksta būtinos galimybės | JSON-RPC `-32021` |
| Trūksta ištekliaus arba parametrai netinkami | JSON-RPC `-32602` |
| Nežinomas metodas | JSON-RPC `-32601` |
| Įrankio patikra/teikėjo klaida | Įrankio rezultatas su `isError: true` |

Naudojant Streamable HTTP, dalį atsakymo perduoda būsenos kodas:

- Nepalaikomas metodas, pavyzdžiui, pašalintas `ping`, grąžina HTTP `404` su
  `-32601`. Tai skiriasi nuo paprasto `404` atsakymo iš galinio punkto, kuris apskritai nepalaiko
  MCP.
- Priimtas pranešimo POST grąžina `202 Accepted` be turinio. Liepos mėnesio pagrindinė specifikacija
  nenumato, kad HTTP klientas turėtų siųsti kokį nors kliento pranešimą; norėdami atšaukti
  HTTP užklausą, uždarykite jos atsakymą.
- Kai iškvietimas prieš užbaigiamas išsiunčia eigos pranešimą, serveris užbaigia
  `text/event-stream` atsakymą. Serveriai TURĖTŲ siųsti `X-Accel-Buffering: no` kad
  tarpiniai serveriai nekauptų duomenų buferyje, o periodiniai SSE komentarai palaikytų ryšį. Iškvietimas, kuris
  nieko neišsiunčia, grąžina paprastą JSON.

`test_http_request_contract_and_boundary` ir
`test_progress_commits_an_unbuffered_sse_response_and_plain_results_stay_json`
failuose [testai/test_advanced.py](../../../../05-AdvancedTopics/tests/test_advanced.py) patikrina kiekvieną atvejį.

Lauktais įrankio gedimo atvejais iškelkite SDK `ToolError` ; negrąžinkite
tariamai sėkmingos eilutės, prasidedančios „Error“. Neatskleiskite teikėjo
URL, kuriuose yra raktų, prieigos žetonų ar neapdorotų išimčių duomenų.

## Registravimas ir plėtiniai

Operacinius žurnalus rašykite į stderr, jei naudojamas stdio; niekada nerašykite į stdout. Diegiamai telemetrijai pirmenybę teikite
OpenTelemetry. Protokolo Logging nebenaudojamas; jei
jį prižiūrite, nustatykite `io.modelcontextprotocol/logLevel` kiekvienam **ją** prašančiam
iškvietimui ir nesiųskite protokolo pranešimo iškvietimams, kuriuose to neprašoma. `logging/setLevel`
ir `ping` pašalinti.

Ilgai vykdomos Tasks perkeltos iš pagrindinės specifikacijos į
[Tasks plėtinį](https://modelcontextprotocol.io/extensions/tasks).
Aiškiai suderinkite plėtinių palaikymą. Nekopijuokite buvusių eksperimentinių
`tasks/result` arba `tasks/list` pavyzdžių į dabartinį įgyvendinimą. Šis
ribotos apimties pagrindinės specifikacijos pavyzdys neskelbia Tasks palaikymo.

## Praktika

Patikrinkite neapdorotą MRTR rezultatą teste. Atmeskite papildomos informacijos užklausą ir įsitikinkite,
kad santrauka negrąžinama. Pridėkite atšaukimo testą aplink jūsų valdomą teikėjo operaciją,
įtraukdami jos išteklių išvalymą, užuot darę prielaidą, kad atšaukimas
anuliuoja išorinį veiksmą.

## Patikrinimas ir apibendrinimas

Ar `input_required` rezultatas suteikia teisę atlikti šalutinį veiksmą? Ne. Juo prašoma
papildomos informacijos; autorizavimas ir bet koks būtinas patvirtinimas lieka atskiri.
Aptikimas aprašo galimybes, o kiekviena dabartinė užklausa pateikia savo
metaduomenis, užuot rėmusis protokolo sesija.

## Nuorodos

- [Versijų pakeitimų žurnalas](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Python SDK šaltinio kodas, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Kas toliau

**Ankstesnė:** [pasirinktinis transportas](../mcp-transport/README.md) ·
**Kita:** [adversarinis kelių agentų samprotavimas](../mcp-adversarial-agents/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->