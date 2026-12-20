# Žemo lygio Python stdio serveris

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Susipažinkite su serveriu, kuris per standartinę įvestį ir išvestį apdoroja MCP įrankių užklausas.
Pagrindinis procesas paleidžia serverį kaip antrinį procesą ir keičiasi JSON-RPC pranešimais
(struktūrizuotomis užklausomis ir atsakymais) per šiuos srautus.

## Ko išmoksite

Naudoti žemo lygio apdorojimo funkcijas įrankiams išvardyti ir iškvietimams tikrinti.

## Būtinosios sąlygos

Naudokite CPython **3.13.17** ir **mcp==2.3.0**.

## Sąranka ir paleidimas

Šiame kataloge:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

macOS arba Linux sistemoje aktyvinkite naudodami `source .venv/bin/activate`.
Serveris laukia duomenų iš stdin. Prijunkite šiuolaikinį MCP pagrindinį procesą naudodami šios aplinkos
Python vykdomąjį failą ir absoliutų kelią iki `server.py`.
Diagnostikos išvestį nukreipkite į stderr: stdout perduoda tik JSON-RPC.
Serveris į stderr įrašo pateiktus vardus ir skaičius. Naudokite nejautrias
pavyzdines reikšmes ir prieš bendrindami žurnalus juos peržiūrėkite.

## Ko išmoksite

Žemo lygio `Server` gauna `on_list_tools` ir `on_call_tool` apdorojimo funkcijas,
o ne pasenusias dekoratorių funkcijas. Jis pateikia `add`, `multiply`, `get_greeting`, ir
`get_server_info`. Skirtingai nei `MCPServer`, žemo lygio apdorojimo funkcija turi patikrinti
argumentus; šiame pavyzdyje kiekvienas iškvietimas tikrinamas pagal nurodytą JSON schemą.
Schema aprašo laukiamus argumentų pavadinimus ir tipus.
Netinkami argumentai ir nežinomi įrankiai pateikia aiškius klaidos rezultatus.
Pavyzdžiui, iškvietus `add` su `{"a": 5, "b": 3}` pateikiamas tekstas `8`.

Paleiskite [bendrinamus Python testus](../../../tests/python/README.md) iš
saugyklos šakninio katalogo. Jie aptinka tikrą antrinį procesą, iškviečia kiekvieną įrankį ir
patikrina šiuolaikinių rezultatų metaduomenis bei nepalaikomos versijos klaidas.

Šaltinio pavyzdys: [oficialus žemo lygio serverio vadovas](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Išbandykite serverį

Įdiegę bendrinamus testų reikalavimus, paleiskite šią komandą iš saugyklos
šakninio katalogo, naudodami tą pačią Python aplinką:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Pasirinkti testai turėtų sėkmingai baigtis. Jie paleidžia atskirą serverio antrinį procesą, todėl
baigę darbą sustabdykite serverį pirmajame terminale.

## Trikčių šalinimas

Jei nepavyksta importuoti, aktyvinkite aplinką, kurioje yra pavyzdys ir bendrinami
testų reikalavimai. Jei sistemoje Windows aptikimas baigiasi laukimo laiku, pabandykite prieš iš naujo paleisdami komandą nustatyti
`PYTHONUNBUFFERED=1` testų terminale.
PowerShell aplinkoje nustatykite jį naudodami `$env:PYTHONUNBUFFERED = "1"`.

## Pasitikrinkite, ką išmokote

Ką žemo lygio apdorojimo funkcija turi daryti su įrankio argumentais? Prieš paleisdama įrankį patikrinti juos pagal
nurodytą schemą.

## Santrauka

Serveris tikrina įrankių įvestis ir per stdio keičiasi MCP pranešimais.

## Kas toliau

Tęskite su [Srautu perduodamas HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->