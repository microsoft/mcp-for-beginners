# Įrankių kūrimas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython **3.13.17**, **mcp 2.3.0**, ir pasirenkamą Inspector **2.18.0**.
Visi įrankiai yra [kanoniniame serveryje](../../../../11-MCPServerHandsOnLabs/solution/server.py); nekonstruokite
antros programos iš atskirų fragmentų.
Skirkite 45–90 minučių, neįskaitant paruošimo. Užbaikite
[serverio įgyvendinimą](../05-MCP-Server/README.md) ir įdiekite
[testavimo reikalavimus](../solution/README.md#run-without-external-services).

## Mokymosi tikslai

- Kurti įrankius su patvirtinamais parametrais.
- Įgyvendinti nuo SQL injekcijų apsaugotą prieigą prie duomenų bazės.
- Pateikti naudingą schemos informaciją.
- Kurti pasirinktines pardavimo analizes.
- Aiškiai pateikti klaidas ir, trūkstant duomenų, nekurti išgalvotų rezultatų.
- Riboti įrankių darbo apimtį ir matuoti našumą.

## Pasirinkite siaurą sąsają

| Įrankis | Privalomi verslo argumentai | Rezultatas |
| --- | --- | --- |
| `health` | `store_id` | Duomenų bazės parengtis |
| `schema` | `store_id` | Matoma mažmeninės prekybos lentelė/stulpelių metaduomenys |
| `sales_summary` | `start`, `end`; `store_id` pateikiami arba pasirenkami per MRTR | 50 populiariausių produktų pajamų suvestinės |
| `search_products` | `store_id`, `query`; pasirenkama apribota `limit`, `mode` | Semantiniai arba mišrūs produktų atitikmenys |
| `recommend_products` | `store_id`, teigiami `product_id`; pasirenkama apribota `limit` | Panašūs autorizuoti produktai, neįtraukiant pradinio produkto |

Datos apibrėžia pusiau atvirą intervalą `[start, end)` ne ilgesnį kaip 366 dienos. Paieškos
tekstas yra 1–1000 simbolių; rezultatų skaičius – nuo 1 iki 50. Parduotuvių identifikatoriai turi
apribotą formatą, tačiau **principalo leidžiamų reikšmių sąrašas,**, o ne šis formatas suteikia prieigą.

Tik skaitymui skirtos įrankių anotacijos padeda pagrindinėms programoms priimti sprendimus. Jos neįgyvendina
leidimų. Tai daro autorizavimas, tik skaitymui skirtos transakcijos, tik SELECT leidimai, RLS
ir parametrizavimas.

## Pakeiskite laisvos formos SQL pavadintomis užklausomis

Programa palaiko schemos aptikimą ir pajamų analizę per aiškiai apibrėžtas
operacijas. Modelis negali pateikti SQL, pasirinkti ryšio
vaidmens, tiesiogiai nustatyti RLS konteksto ar pateikti savavališkų identifikatorių.

Peržiūrėkite `SALES_SQL` ir `SEARCH_SQL` faile [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Parduotuvių ID, datos, vektoriai, tekstas ir apribojimai perduodami kaip susietos reikšmės. Raktinių žodžių blokavimo sąrašas
arba eilutės patikra „tik SELECT“ nėra SQL analizatorius ar saugumo riba.

Norėdami įtraukti naują ataskaitą, nurodykite jos verslo parametrus, parašykite fiksuotą užklausą,
apribokite jos nuomininkų sujungimus ir prieš registruodami įrankį patikrinkite autorizavimą bei SQL parametrų susiejimą.
Jei identifikatoriai turi keistis, susiekite nedidelį aiškiai apibrėžtą enum su fiksuotais SQL
fragmentais; vietaženkliai susieja reikšmes, o ne SQL sintaksę.

## Vadovaukitės MRTR eiga

Iškvieskite `sales_summary` nurodę datas, bet nenurodę parduotuvės:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

Tai yra įrankio iškvietimo parametrų objektas, o ne visas neapdorotas JSON-RPC apvalkalas.
SDK prideda esamo užklausos konteksto metaduomenis.

Serveris grąžina `input_required` su `inputRequests.store` įrašu, kurio
metodas yra `elicitation/create` o jo `params.requestedSchema` yra objekto
schema. Suderinamas klientas pateikia pasirinkimą, tada iš naujo iškviečia tą patį įrankį
ir argumentus su `inputResponses`. Nepermatomą reikšmę atkartokite `requestState` nepakeistą, jei
ją grąžino SDK.

Python kalboje apdorojimo funkcija naudoja `ctx.input_responses` ir `types.ElicitResult` ,
o ne spėlioja pagal perdavimo formato camelCase atributų pavadinimus. Ji patikrina, ar pasirinkimas priimamas,/atmetamas/ar atšaukiamas,
patikrina pasirinktos reikšmės tinkamumą ir prieš pateikdama užklausą iš naujo atlieka autorizavimą. Jokie duomenų bazės
veiksmai neatliekami nei klausimo etape, nei atšaukus operaciją.

Dabartinei eigai nereikia programos tęsinio žymeklio: datos lieka
aiškiai nurodytos, o parduotuvės atsakymas nėra prieigos teisė. Nelaikykite pakartotinių ar
neprašytų įvesties atsakymų autorizavimu. Jei vėlesnėje užduotyje atsiras
su patvirtinimu susieto darbo, susiekite patvirtinimo/būseną su autentifikuotu iškvietėju ir
konkrečiu veiksmu; šis parduotuvės pasirinkimo pavyzdys nėra leidimas šalutiniams poveikiams.

## Grąžinkite faktus ir naudingus klaidų pranešimus

Ataskaita naudoja `CallToolResult` su žmogui suprantamu turiniu ir
`structured_content`. Kiti įrankiai grąžina žodynus, kuriuos SDK apgaubia
esamais rezultatais. Uždrausta parduotuvė, netinkamas intervalas, trūkstamas įterpinys ar priklausomybės
klaida yra klaida, o ne sėkmingas tuščias atsarginis atsakymas.

Jei sugenda įterpinių paslauga, paieška tyliai negrąžina raktiniais žodžiais pagrįstų rezultatų.
Parodykite klaidą, kad pagrindinė programa galėtų ją paaiškinti, pakartoti veiksmą pagal aiškiai
apribotą politiką arba pasirinkti kitą įrankį. Neatskleiskite modeliui tiekėjo atsakymų ar
duomenų bazės ryšio informacijos.

## Praktinė užduotis

Iš `solution`vykdykite MRTR ir patvirtinimo testus:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

Palyginkite iškvietimus, kai parduotuvė nenurodyta, kai jos pasirinkimas atšauktas ir kai jai nėra autorizavimo, su
[testų šaltinio](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py). Patvirtinkite,
kad Redmondo pasirinkimas, kai principalas turi leidimą tik Sietlui, nepasiekia nei
saugyklos, nei tiekėjo.

Sukurkite apribotą atsargų ataskaitą naudodami esamą produkto atsargų stulpelį.
Prieš ją įtraukdami apibrėžkite autorizavimo ir išvesties sąsają. Įvertinkite
užklausą su tikrais duomenimis, o ne laikykite trumpų bandymų neprisijungus laikus
apkrovos testų rezultatais.

Pasitikrinkite, ar supratote: parduotuvės prašymas per MRTR pateikia įvestį,
o ne leidimą. Prieš pasiekdamas saugyklą ar tiekėją, serveris turi autorizuoti
pasirinktą parduotuvę.

## Ką išmokote

Geri įrankiai pateikia verslo operacijas, o ne neribotą prieigą.
[Ankstesnė: serverio įgyvendinimas](../05-MCP-Server/README.md) |
[Kita: semantinė paieška](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->