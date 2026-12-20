# Python MCP klientas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite klientą, kuris paleidžia vietinį MCP serverį ir su juo komunikuoja.

## Ko išmoksite

Sužinosite, kaip aptikti serverio galimybes, skaityti išteklių ir iškviesti įrankį.

## Būtinosios sąlygos

Naudokite CPython **3.13.17** ir **mcp==2.3.0**.

## Sąranka ir paleidimas

Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

macOS arba Linux sistemoje aktyvuokite naudodami `source .venv/bin/activate`.
Klientas paleidžia `server.py` per stdio naudodamas `sys.executable`, aptinka
serverį, išvardija įrankius ir išteklius, nuskaito `greeting://World`ir iškviečia
`add(1, 7)`. Įrankio rezultatas yra `{"result": 8}`.
Stdio reiškia, kad procesai keičiasi pranešimais naudodami standartinę įvestį ir išvestį;
`sys.executable` nurodo Python interpretatorių, kuriuo vykdomas klientas.

## Ko išmoksite

`Client(..., mode="2026-07-28")` neleidžia automatiškai grįžti prie senojo
paspaudimo (pradinio protokolo suderinimo apsikeitimo). Fiksuotasis režimas talpykloje saugo
sintetinį aptikimo rezultatą: sugeneruotą reikšmę
vietoje, o ne gautą iš serverio. Todėl
`session.discover()` gali grąžinti rezultatą nesusisiekęs su serveriu. Klientas
aiškiai naudoja `send_discover("2026-07-28")`, patikrina `DiscoverResult`ir
naudoja grąžintą rezultatą tolesnėms užklausoms.
Tipizuoti rezultatų objektai pateikia `.tools`, `.resources`ir `.resource_templates`;
tai nėra paprasti sąrašai.

Iš saugyklos šakninio katalogo paleiskite
[bendruosius Python testus](../../../tests/python/README.md).
Jie taip pat paleidžia klientą iš kito darbinio katalogo.

Jei norite atlikti pasirenkamą vietinę kodo paieškos užduotį, žr.
[kodo paiešką per stdio](./code-lookup/README.md). Joje nagrinėjamas skirtumas
tarp aplanko pasirinkimo, proceso leidimų ir modelio duomenų atskleidimo.

Šaltinio šablonas: [oficialiojo SDK kliento transportai](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Trikčių šalinimas

Jei klientas negali importuoti `mcp`, aktyvuokite aplinką, kurioje įdiegėte
priklausomybes. Jei aptikimas nepavyksta, patikrinkite klaidos išvestį ir įsitikinkite, kad
kliento ir serverio failai yra šiame sprendimo kataloge.

## Pasitikrinkite, ką išmokote

Kodėl šis klientas siunčia aiškią aptikimo užklausą? Vien fiksuotasis režimas gali
grąžinti talpykloje saugomą sintetinį rezultatą, užuot susisiekęs su serveriu.

## Santrauka

Klientas paleidžia serverį, aptinka jo galimybes ir iškviečia įrankį.

## Kas toliau

Tęskite su [LLM kliento pamoka](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->