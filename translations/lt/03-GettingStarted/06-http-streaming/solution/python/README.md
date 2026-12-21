# MCP eigos perdavimas per HTTP

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį HTTP serverį ir klientą, kurie praneša apie eigą įrankio iškvietimo metu.

## Ko išmoksite

Gauti su užklausa susietus eigos pranešimus per Streamable HTTP.
Šie pranešimai priklauso įrankio užklausai, kuri juos suaktyvino.

## Būtinosios sąlygos

Naudokite CPython **3.13.17** ir **mcp==2.3.0**.

## Sąranka ir paleidimas

Iš šio katalogo:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

„macOS“ arba „Linux“ aplinkoje aktyvinkite naudodami `source .venv/bin/activate`.
Antrame terminale, toje pačioje aplinkoje, paleiskite `python client.py`.
Galinis punktas yra `http://127.0.0.1:8000/mcp`.
Tikėkitės vis didėjančių eigos pranešimų `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, po jų
apdorotų failų pavadinimų ir pranešimo `hello`.

## Ką sužinosite

`process_files` imituoja darbą; jis neskaito failų iš disko.
`ctx.report_progress` siunčia pranešimus kaip Server-Sent Events (SSE) HTTP
POST atsakyme. Įprastas FastAPI `/stream` maršrutas nėra MCP
įgyvendinimas ir čia nenaudojamas. Senasis `welcome.html` nėra pateikiamas
šiame pavyzdyje.

Serveris neturi būsenos: kiekviena užklausa turi savo protokolo kontekstą. Jis
susiejamas tik su loopback ((vietiniu kompiuteriu)) ir tikrina Host bei Origin
antraštes, kad apribotų priimamus adresus ir naršyklių kilmes.
Klientas naudoja šiuolaikinį aptikimą ir kiekvienos užklausos metaduomenis. Jis nesiunčia
`initialize`, nenaudoja sesijos antraštės ir neatidaro atskiro GET srauto.
Neįjunkite `json_response=True` jei jums reikia srautu perduodamos eigos.
Ši vietinė pamoka be autentifikavimo nėra skirta diegti internete; prieš suteikdami kitiems naudotojams prieigą prie galinio punkto, pereikite prie
autorizavimo pamokos.

Paleiskite [bendruosius Python testus](../../../tests/python/README.md) iš
saugyklos šakninio katalogo. Jie tikrina tikrą HTTP eigos perdavimą, maršrutizavimo antraštes, versijų klaidas ir atmestas Host
ir/Origin reikšmes.

Šaltinio šablonai: [SDK eigos perdavimas](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
ir [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Trikčių šalinimas

Jei klientui nepavyksta prisijungti, patikrinkite, ar serveris vis dar veikia
pirmajame terminale ir ar 8000 prievadas dar nenaudojamas. Jei nepavyksta importuoti modulių,
aktyvinkite aplinką, kurioje įdiegėte reikalavimus.

## Pasitikrinkite, ar supratote

Ar `process_files` skaito failus iš disko? Ne. Jis imituoja darbą ir praneša apie
pateiktų pavadinimų eigą.

## Santrauka

Klientas gauna su užklausa susietus eigos pranešimus, kol veikia vietinis HTTP serveris.

## Kas toliau

Tęskite nuo [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->