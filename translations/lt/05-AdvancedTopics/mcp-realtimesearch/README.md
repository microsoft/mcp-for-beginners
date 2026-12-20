# Kontekstinė paieška realiuoju laiku

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17** ir `mcp` **2.3.0**. Raskite `httpx` versiją faile
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatyta trukmė – 60–120 min.**, neįskaitant aplinkos paruošimo, atsisiuntimų
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md)
ir [žiniatinklio paieškos pamoką](../web-search-mcp/README.md). Tiesioginei paieškai reikia
SerpAPI paskyros; jos imitavimo testai jos nenaudoja.
Semantinis reitingavimas lygina reikšmes; mišrusis reitingavimas sujungia semantinius ir
raktiniais žodžiais pagrįstus signalus.
Serverio pusės užklausų klastojimas (SSRF) priverčia serverį gauti duomenis iš nenumatyto
tinklo adreso.

## Mokymosi tikslai

- Prijungti paieškos teikėją naudojant aktualius MCP įrankius.
- Atskirti užklausos laiką, publikavimo laiką, indeksavimo delsą ir šaltinio patikimumą.
- Kurti etapines, kontekstą atitinkančias paieškas su aiškiai nurodytais įvesties duomenimis.
- Įvertinti delsą, aprėptį, šaltinių kilmę, kainą ir atsparumą injekcijoms.

## Paleiskite pavyzdį

Naudokite [žiniatinklio paieškos serverį](../../../../05-AdvancedTopics/web-search-mcp/server.py) ir
[klientą](../../../../05-AdvancedTopics/web-search-mcp/client.py) vietoj jų. Jie išsaugo bendrąją, naujienų,
produktų ir atsakymų įrodymų paiešką per SerpAPI, naudodami šiuolaikinius
paieškos įrankius ir oficialųjį MCP SDK.

Vadovaukitės [paieškos sąrankos instrukcijomis](../web-search-mcp/README.md) ir pateikite teikėjo raktą
jo neįtraukdami į versijų valdymą. Paleidus `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

pagrindinė programa paleidžia atskirą stdio serverį. Ji nekviečia `initialize()` ir
neapsimeta, kad MCP protokolo sesija saugo naudotojo tyrimo kontekstą.

## Paieškos procesas

Pradėkite nuo naudotojo klausimo ir aiškių apribojimų, pavyzdžiui, temos, laikotarpio
ir priimtinų šaltinių tipų. Iškvieskite tinkamą leidžiamų paieškos
įrankių įrankį, patikrinkite gautus įrodymus ir patikslinkite užklausą tik tada, kai
pirmųjų rezultatų rinkinyje trūksta konkrečios informacijos.

Registruokite užklausą, gavimo laiką, šaltinio URL, jei nurodyta, publikavimo
datą ir teiginį, kurį pagrindžia kiekvienas šaltinis. Paieškos rezultatų tvarka neįrodo
naujumo ar teisingumo. Jei datos nėra, ji turi likti nežinoma, o ne būti
pakeista gavimo laiko žyma. Teikėjo atsakymo laukelis yra įrodymas,
o ne nepriklausomai patikrintas galutinis atsakymas.

Tyrimo būsenai tarp iškvietimų perduoti naudokite aiškius argumentus arba
[autorizuotą identifikatorių](../mcp-root-contexts/README.md). Nuostatas išsaugokite tik
gavę tinkamą sutikimą ir laikydamiesi saugojimo terminų; pats MCP nesimoko iš
naudotojo ir nepalaiko jo profilio.

## Našumas ir federavimas

Apribokite užklausos ilgį, rezultatų skaičių, užklausos skirtąjį laiką ir bendrą
tikslinimo etapų skaičių. Pakartotinai naudokite ryšį su teikėju ir aiškiai nurodykite kvotų klaidas,
o ne tyliai pateikite pasenusius duomenis. Jei įtraukiate
talpyklą, jos rakte nurodykite užklausos parametrus, naujumo politiką ir skambinančiojo autorizaciją.

Federacinėje paieškoje reikia normalizuoti rezultatus ir šalinti dublikatus pagal kanoninį šaltinį,
o ne vien sujungti teikėjų reitingus. Išsaugokite teikėjo tapatybę ir
laiko žymas. Apie lėtą arba neveikiantį teikėją praneškite kaip apie trūkstamą aprėptį;
nepakeiskite jo išgalvotais įrodymais.

Semantinį arba mišrųjį reitingavimą vertinkite pagal klausimus su žinomais atsakymais, įtraukdami
sudėtingus neigiamus pavyzdžius. Palyginkite aprėptį, citatų tikslumą, naujumą, delsą
ir kainą. Palyginkite kelių etapų procesą su tuo pačiu fiksuotu duomenų rinkiniu, kad
papildoma paieškos iteracija pateisintų savo sudėtingumą.

## Pasitikėjimo riba

Paieškos ištraukas ir susietus puslapius laikykite nepatikimu turiniu, įskaitant nurodymus,
kuriais prašoma agento nepaisyti politikos. Paieškos serveris teikia užklausas tik fiksuotam
teikėjo galiniam taškui; jis negauna duomenų iš savavališkų rezultatų URL. Jei pridedate puslapių
gaviklį, taikykite dydžio, MIME tipo, peradresavimo, DNS ir tinklo paskirties taisykles,
kad išvengtumėte SSRF.

Niekada neregistruokite teikėjo rakto, viso užklausos URL su prisijungimo duomenimis ar neapdorotos
teikėjo klaidos. Be aiškaus leidimo nesiųskite privačių naudotojo dokumentų
paieškos teikėjui.

## Praktinė užduotis ir įrodymai

```powershell
python -m pytest tests\test_search.py -q
```

Teikėjo imitavimo testai per tikrą MCP klientą išbando kiekvieną paieškos įrankį,
įskaitant apribojimus, netinkamai suformuotus atsakymus, skirtųjų laikų viršijimą, greičio ribojimą ir
duomenų slėpimą. Testai nepatvirtina tiesioginių SerpAPI rezultatų ar realaus pasaulio
reitingavimo ir naujumo. Įvertinkite tai naudodami prisijungimo duomenis ir vertinimo rinkinį.

Pridėkite išbandytą datos filtrą, atlikite dviejų etapų tyrimą ir nurodykite du
nepriklausomus šaltinius. Paaiškinkite, kurie teiginiai lieka neaiškūs net ir po
sėkmingo įrankio iškvietimo.

## Patikrinkite ir apibendrinkite

Ar gavimo laiko žyma gali pakeisti trūkstamą publikavimo datą? Ne. Nurodykite
publikavimo datą kaip nežinomą ir išsaugokite šaltinio URL. Imitavimo testai
išbando MCP paieškos ribą, o ne tiesioginių rezultatų naujumą.

## Kas toliau

**Ankstesnė tema:** [tiesioginis duomenų srautas](../mcp-realtimestreaming/README.md) ·
**Kita tema:** [Foundry agento integravimas](../mcp-foundry-agent-integration/README.md).
Jei norite atnaujinti žinias apie autorizavimą, grįžkite prie [3 etapo „Entra ID“](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->