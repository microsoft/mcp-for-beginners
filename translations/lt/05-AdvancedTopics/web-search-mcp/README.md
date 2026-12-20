# Sukurkite žiniatinklio paieškos MCP serverį

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Naudokite Python **3.13.17** ir `mcp` **2.3.0**. Raskite `httpx`, `pydantic`,
ir `python-dotenv` versijas, nurodytas modulio [užfiksuotuose reikalavimuose](../../../../05-AdvancedTopics/requirements.txt).

**5 etapas · Pažengusiesiems · Numatoma trukmė: 60–120 min.**, neįskaitant parengimo, atsisiuntimų,
ir debesijos išteklių parengimo. Užbaikite [09 modulį](../../09-CaseStudy/README.md).
Tiesioginiam pratimui taip pat reikia SerpAPI paskyros ir rakto; jei jo neturite, naudokite toliau pateiktus imituotus
testus.
MIME tipas nurodo turinio formatą, kai būsimas įrankis gauna puslapį.

## Mokymosi tikslai

- Integruoti išorinę API neatskleidžiant jos kredencialo modeliui.
- Pateikti žiniatinklio, naujienų, produktų ir atsakymų įrodymų įrankius.
- Grąžinti struktūruotus rezultatus su šaltinių URL ir galimomis laiko žymomis.
- Pateikti teikėjo klaidas kaip įrankio klaidas, įskaitant dažnio ribojimus.
- Paleisti automatizuotus ir interaktyvius oficialaus SDK klientus.

## Architektūra

Klientas [klientas](../../../../05-AdvancedTopics/web-search-mcp/client.py) paleidžia [serverį](../../../../05-AdvancedTopics/web-search-mcp/server.py) per stdio.
`Client(..., mode="2026-07-28")` naudoja šiuolaikinį aptikimą ir kiekvienos užklausos
metaduomenis, o ne inicijavimo rankos paspaudimą. `SearchProvider` turi telkinyje laikomą
HTTP ryšį ir nuskaito SerpAPI duomenis iš vieno nekintamo HTTPS galinio punkto.

| Įrankis | Įvestis | Įrodymai |
| --- | --- | --- |
| `general_search` | `query`, pasirenkama `num_results` | Natūralios paieškos rezultatai |
| `news_search` | `query`, pasirenkama `num_results` | Naujienos ir datos |
| `product_search` | `query`, pasirenkama `num_results` | Kainos ir įvertinimai |
| `qna` | `question` | Atsakymo įrodymai arba natūralios paieškos ištraukos |

Įrankiai priima iki 500 užklausos simbolių ir 1–10 rezultatų. Tuščios arba vien iš tarpų
užklausos atmetamos. Sėkminga paieška be rezultatų skiriasi nuo teikėjo klaidos.
Rezultatai nėra įrodymai: patikrinkite teiginius iš kitų šaltinių ir išsaugokite citatas, kai juos perduodate
modeliui.

## Sąranka ir paleidimas

Iš `05-AdvancedTopics`, sukurkite virtualiąją aplinką ir įdiekite priklausomybes:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Gaukite SerpAPI raktą iš savo paskyros. Sukurkite neversijuojamą
`05-AdvancedTopics/web-search-mcp/.env` failą su šiuo įrašu, pakeisdami
vietos žymeklį savo raktu:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

Serveris įkelia šį failą paleidžiant. Neįtraukite failo į saugyklą, nedėkite rakto
į užrašinę ir neperduokite jo kaip įrankio argumento. Tiesioginės užklausos gali sunaudoti jūsų
teikėjo kvotą arba kainuoti.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

Klientas paleidžia savo atskirą procesą; nepaleiskite antro serverio terminalo.
Norėdami sukonfigūruoti kitą MCP pagrindinę programą, naudokite savo aplinkos Python vykdomąjį failą ir
absoliutų kelią į `server.py` kaip stdio komandą. Trūkstami kredencialai
aiškiai sukelia paleidimo klaidą. Serveriui nereikia rakto vien tam, kad būtų galima importuoti
jo gamyklinę funkciją testams.

Automatizuotas klientas išveda pasirinktą protokolą, įrankių pavadinimus ir
struktūruotą kiekvienos paieškos rezultatą. Interaktyviuoju režimu įveskite išvardyto įrankio
pavadinimą, tada užklausą; norėdami išeiti, įveskite tuščią įrankio pavadinimą. Jei paleidžiant pranešama, kad trūksta
rakto, įrašykite `SERPAPI_KEY` į neversijuojamą
`05-AdvancedTopics/web-search-mcp/.env` failą prieš paleisdami klientą;
dabartinis klientas šio kintamojo iš terminalo neperduoda.
Teikėjo rezultatai skiriasi, o teikėjo klaida pateikiama, užuot
ją pakeitus pavyzdiniais rezultatais.

## Dabartinės protokolo funkcijos

Be keturių įrankių serveris skelbia `search://readme` išteklių
ir `research_plan` raginimą. SDK pateikia schemas, `resultType`ir
talpyklos užuominas. Išteklių URI aprašo turinį; jie nesuteikia prieigos teisės.
Aptikimo/sąrašo atsakymai išlieka stabilūs tam pačiam procesui.

Serveris nenaudoja pasenusių Roots, Sampling ar Logging. Standartiniai
Python žurnalai rašomi į stderr, o stdout paliekamas MCP kadrams. Jis nesiunčia
`logging/setLevel` arba nenustato MCP sesijos.

## Klaidų apdorojimas ir sauga

Teikėjo skirtasis laikas, HTTP klaidos, netinkamas JSON ir teikėjo lygmens klaidos
sukelia `ToolError`. Klientas tikrina `is_error` ir nesėkmingai baigia darbą įvykus
įrankio klaidai, užuot išvedęs klaidą kaip sėkmingą atsakymą. 429
atsakymas matomas; šiame pavyzdyje sąmoningai nekartojamos mokamos užklausos.
Pridėkite ribotą, teikėjui pritaikytą atsitraukimo strategiją tik nusprendę, kaip taikomos kvotos ir
idempotentiškumas.

SerpAPI reikalauja rakto siunčiamos užklausos eilutėje. Todėl programa
niekada neregistruoja viso URL, neapdorotos HTTP išimties ar teikėjo klaidos turinio.
Sukonfigūruokite infrastruktūros prieigos žurnalus taikydami tą pačią redagavimo taisyklę. Tik
saugi būsenos informacija pasiekia iškvietėją.

Grąžinamos ištraukos, pavadinimai ir URL yra nepatikimi duomenys. Nesekite įterptomis
instrukcijomis, neatsisiųskite savavališkų URL ir nevykdykite paieškos rezultato teksto.
Apsaugokite bet kokį būsimą gavimo įrankį nuo peradresavimų, privačių adresų,
metaduomenų galinių punktų ir DNS perrišimo.

## Testavimas be SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Testuose naudojamas oficialus SDK su tikru serverio egzemplioriumi ir imituotu
teikėjo HTTP transportu. Jie apima visus keturis įrankius, išteklių, raginimą,
tikrinimą, teikėjo klaidas ir jautrių duomenų redagavimą. Produkcinėje aplinkoje nėra
imituoto atsarginio režimo. Imituoti testai neapima tiesioginių SerpAPI užklausų, kurioms
reikia kredencialų.

## Išbandykite

Pridėkite teikėjo palaikomą naujumo filtrą ir išbandykite jo siunčiamus
parametrus naudodami imituotą transportą. Palyginkite du šaltinius, išsaugokite jų
URL ir datas bei paaiškinkite skirtumą tarp paieškos laiko ir paskelbimo
laiko. Nedarykite išvadų apie naujumą pagal rezultato vietą.

## Patikrinkite ir apibendrinkite

Ar paieškos rezultato vieta įrodo, kad jame pateikta informacija yra aktuali? Ne.
Nepriklausomai patikrinkite šaltinį ir paskelbimo datą. Teikėjo raktą laikykite
už įrankio argumentų ribų, o grąžinamas ištraukas laikykite nepatikimais duomenimis.

## Kas toliau

**Ankstesnis:** [saugumas](../mcp-security/README.md) ·
**Kitas:** [realaus laiko srautinis perdavimas.](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->