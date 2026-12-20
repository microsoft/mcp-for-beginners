# Praktinis Python serveris ir klientas

Ši pamoka skirta [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Naudokite CPython `3.13.17`, oficialų `mcp` SDK `2.3.0`ir pytest `9.2.0`.
Tai viena iš parinkčių [praktinio įgyvendinimo pamokoje](../../README.md):
Skirkite pamokai 60–120 minučių, neįskaitant sąrankos ir atsisiuntimų. Jūs
turėtumėte mokėti paleisti Python ir suprasti įrankius bei išteklius.
Paleisite klientą, seksite įrankio iškvietimą ir atskirsite raginimą nuo
modelio atsakymo.
SDK yra biblioteka, skirta MCP programai kurti. Ištekliaus šablonas
aprašo išteklių adresų šeimą, pvz., `greeting://{name}`.

[server.py](../../../../../04-PracticalImplementation/samples/python/server.py) atskleidžia šias funkcijas:

| Tipas | Pavadinimas arba URI | Paskirtis |
| --- | --- | --- |
| Įrankis | `completion` | Grąžinti imituotą atsakymą iš `demo-model` |
| Įrankis | `add` | Sudėti du sveikuosius skaičius |
| Išteklius | `models://` | Aprašyti vietinį demonstracinį modelį |
| Ištekliaus šablonas | `greeting://{name}` | Grąžinti suasmenintą pasisveikinimą |
| Raginimas | `review_code` | Sudaryti kodo peržiūros raginimą |

Joks modelio teikėjas nekviečiamas. Temperatūros ir žetonų parametrai yra
iliustracinės įvestys, o ne tikro modelio generavimo ar naudojimo įrodymai.
Žetonai – tai modelio naudojamos teksto dalys; temperatūra paprastai veikia
modelio atsakymų įvairovę. Nė vienas iš šių nustatymų nekeičia šio modeliavimo.

## Įdiegimas ir paleidimas

Šiame kataloge, naudodami tikslinį Python interpretatorių:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-test.txt
$env:PYTHONUNBUFFERED = "1"
python client.py
```

[client.py](../../../../../04-PracticalImplementation/samples/python/client.py) paleidžia ir uždaro savo serverio antrinį procesą naudodamas
tą patį Python interpretatorių. Nepaleiskite kito serverio atskirame terminale.
Jis išveda JSON, kuriame pateikiami aptikta versija, įrankių pavadinimai, suma, `12`,
imituota užbaigimo išvestis, modelio aprašas, pasisveikinimas ir peržiūros raginimas.
Pavyzdžiui, raskite `"sum": "12"` ir `"greeting": "Hello, MCP Explorer!"`.

Jei aktyvinimas blokuojamas, paleiskite
`.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt`,
tada `.\.venv\Scripts\python.exe client.py` neaktyvinę. Naudokite tą
patį interpretatorių toliau pateikiamiems testams. Jei importuoti nepavyksta, patikrinkite, ar
diegimas pavyko interpretatoriui, kuriuo paleidžiamas klientas.

**Windows apribojimas:** Bandant su Python aptikimo užklausa baigėsi skirtasis laikas
`3.13.14` ir `mcp` `2.3.0`. Aukščiau pateiktas nustatymas išjungia kliento buferizavimą, tačiau
SDK neperduoda `PYTHONUNBUFFERED` serverio antriniam procesui. Norėdami išjungti
šio proceso buferizavimą, aiškiai nustatykite `env={"PYTHONUNBUFFERED": "1"}` faile
`StdioServerParameters` arba pridėkite `-u` prieš serverio scenarijų jo Python
argumentuose. Nė vienas pakeitimas nėra patvirtintas kaip puslapiavimo laiko limitų problemos sprendimas.

Kad kitas stdio klientas galėtų paleisti serverį, sukonfigūruokite `python server.py`.
Tiesiogiai paleidus šią komandą laukiama MCP pranešimų standartine
įvestimi/išvestimi (stdio). Serverio žurnalai siunčiami į standartinį klaidų srautą (stderr), niekada ne į
standartinę išvestį (stdout), kuria perduodami protokolo pranešimai. Šiame pavyzdyje nėra nuotolinės
klausyklės ar OAuth. OAuth – tai prieigos prie
paslaugų suteikimo sistema.

## Dabartinio protokolo aptikimo supratimas

Aptikimas leidžia klientui sužinoti, ką palaiko serveris. Klientas pasirenka
`mode="2026-07-28"` kad negalėtų tyliai naudoti senesnės
versijos. SDK `2.3.0`, pasirinkus versiją taip pat iš anksto užpildomas vietinis aptikimo
rezultatas. Vien iškvietus `session.discover()` galima grąžinti šį išsaugotą rezultatą
nepaklausus serverio. Norėdamas patikrinti tikrąjį serverį, klientas siunčia
`session.send_discover`, patikrina atsakymą ir siūlomą versiją,
tada naudoja tą atsakymą.

Vėlesnėse užklausose pateikiama protokolo versija ir kliento metaduomenys,
klientą identifikuojanti informacija. Šiame šiuolaikiniame sraute nėra `initialize` /
`notifications/initialized` apsikeitimo.

## Paleiskite testus

```powershell
python -m pytest -q tests
```

Penki patikrinimai paleidžia tikrus SDK serverius, išbando visas funkcijas, atmeta
nepalaikomus modelius ir netinkamai suformuotus argumentus, paleidžia abu dokumentuotus klientus
ir patikrina neapdorotų stdio rezultatų metaduomenis bei nepalaikomos versijos klaidas.
Rinkinyje taip pat tikrinamas
[puslapiavimo serveris ir klientas](../../pagination/README.md), įskaitant visus
puslapius, pasenusius ir netinkamus žymeklius bei trūkstamus išteklius.

## Serverio tikrinimas

Vadovaukitės [Inspector CLI sąrankos instrukcijomis](../../README.md#inspector-cli-setup):

```powershell
node $env:INSPECTOR_CLI python server.py `
  --method tools/list --protocol-era modern --connect-timeout 15000
node $env:INSPECTOR_CLI python server.py `
  --method tools/call --tool-name completion --protocol-era modern `
  --tool-arg model=demo-model prompt=Hello
```

Palikite virtualiąją aplinką aktyvią, kad Inspector paleistų tą patį interpretatorių
ir įdiegtą SDK.

## Patikrinkite ir tęskite

Raskite `add` faile [server.py](../../../../../04-PracticalImplementation/samples/python/server.py) ir jo iškvietimą faile [client.py](../../../../../04-PracticalImplementation/samples/python/client.py).
Kodėl pats `review_code` nėra kodo peržiūra? Jis grąžina raginimą; jis
nekviečia modelio.

Klientas aptinka serverį ir naudoja jo įrankius, išteklius bei raginimą.
Užbaigimo atsakymas yra imituojamas, o ne modelio sugeneruotas. Grįžkite į
pamokos [užduotį](../../README.md#exercise) arba išbandykite
[puslapiavimą](../../pagination/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->