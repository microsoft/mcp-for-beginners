# Būsenos neturintis branduolys Python kalba

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sužinokite apie aptikimą, kiekvieno iškvietimo metaduomenis, aiškias nuorodas ir tarp replikų veikiančią
autorizaciją. Perskaitykite [pamoką ir įspėjimą apie tik vietinį tapatybės naudojimą](../../README.md)
prieš paleisdami HTTP režimą.

## Būtinosios žinios ir sąranka

Naudokite Python 3.13.17. Šiame kataloge sukurkite ir aktyvinkite virtualiąją aplinką,
tada įdiekite tiksliai nurodytas versijas:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Jei naudojate macOS/arba Linux, aktyvinkite naudodami `source .venv/bin/activate` vietoj to.
Nurodytos versijos: MCP SDK 2.3.0, Uvicorn 0.54.0 ir httpx2 2.17.0.
Minimali palaikoma SDK versija yra 2.0.0; šiame saugyklos projekte naudojama 2.3.0 versija.

## Paleiskite

```powershell
python -W error client.py
```

Tikėkitės, kad bus aptikta `2026-07-28`, atmesta tyčia nepalaikoma
versija (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`ir
`Documents: guide`. Abiem STDIO iškvietimais pranešama apie repliką `stdio`.

Naudodami HTTP, palikite šį serverį veikti:

```powershell
python -W error server.py --http
```

Kitame terminale, naudodami tą pačią aplinką:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Tikėkitės, kad kūrimui ir tęsimui bus naudojamos skirtingos replikos, taip pat `Documents: guide`.
Sustabdykite serverį paspausdami Ctrl+C.

Šliuzas nedelsdamas persiunčia atsakymo dalis, įskaitant prenumeratos
patvirtinimus. Tik `subscriptions/listen` netaikoma skaitymo skirtojo laiko riba; įprastiems
iškvietimams taikoma penkių sekundžių aukštesniojo serverio skirtojo laiko riba. Jis uždaro aukštesniojo serverio atsakymą
pasibaigus žemesniojo serverio srautui. Žr. [3.19 pamoką](../../../19-subscriptions/README.md)
apie pakeitimų įvykius ir pakartotinį klausymąsi; šio rinkinio katalogas nesikeičia.
Aiškiai nurodyta serverio versija pateikia rekomenduojamus atsakymo tapatybės
metaduomenis. Ši tapatybė niekada nepakeičia mokomojo kredencialo.

## Patikrinkite

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Tikėkitės, kad visi penki testai bus sėkmingi ir bus pateikti du įrankiai. Testai paleidžia ir sustabdo savo
serverius. API kilmė ir įrodymų ribos aptartos [pamokoje](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->