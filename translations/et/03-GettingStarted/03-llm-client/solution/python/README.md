# Ühenda mudel MCP-tööriistadega

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ühenda mudel kohaliku MCP-kalkulaatoriga Pythoni kliendi kaudu.

## Mida õpid

Lase mudelil tööriist valida ja tagasta selle tulemus lõpliku vastuse jaoks.

## Eeldused

Kasuta CPythonit **3.13.17**, **mcp==2.3.0**, ja **openai==3.44.0**.
Vajad OpenAI-ga ühilduvat pakkujat ja seadistatud mudelit.
Vaata üle [Pythoni kliendi näide](../../../02-client/solution/python/README.md)
tööriistade avastamiseks ja stdio kasutamiseks (standardne sisend ja väljund).

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS-is või Linuxis kasuta `source .venv/bin/activate` ja
`[ -e .env ] || cp .env.example .env`. Kopeerimistoiming jätab olemasoleva
`.env` faili alles.
Täida `OPENAI_BASE_URL`, `OPENAI_API_KEY`ja `OPENAI_MODEL` väljal `.env`.
Kasuta OpenAI-ga ühilduvat lõpp-punkti, näiteks oma Azure OpenAI ressursi
`https://<resource>.openai.azure.com/openai/v1/`ja juurutatud mudeli nime.
Ära kunagi tee commit'i `.env` ega saada pakkuja mandaati MCP-serverile.
Hoia fail privaatsena; pakkujapäringud võivad olla tasulised.
Pakkuja saab päringu, tööriistade kirjeldused ja tööriistade tulemused. Kasuta
mittetundlikke näiteid ja tutvu oma pakkuja andmekäitluse põhimõtetega.

```powershell
python client.py
```

Vaata üle pakutud tööriista nimi ja argumendid ning sisesta `y` et kinnitada
kutset. Keeldumise või mitteinteraktiivse sisendi korral katkestatakse toiming turvaliselt, ilma tööriista
kutsumata. Klient prindib mudeli lõpliku vastuse `Add 2 to 20`. Õige
aritmeetiline tulemus on `22`, kuid mudeli sõnastus ja käitumine võivad erineda.

Klient käivitab `server.py` stdio kaudu ning tuvastab selgesõnaliselt nüüdisaegse
serveri, edastab mudelile selle tööriistade skeemid, küsib enne valitud MCP-tööriista
käivitamist kinnitust ning tagastab tööriista tulemuse lõpliku vastuse saamiseks pakkujale.
Tundmatud tööriistanimed ja vigased JSON-argumendid annavad selgesõnalise vea.

## Tõrkeotsing

Kui nõutav `OPENAI_` keskkonnamuutuja puudub, kontrolli, et `.env` oleks selles
kataloogis ning sisaldaks lõpp-punkti, API-võtit ja juurutatud mudeli nime. Kui
pakkuja lükkab päringu tagasi, kontrolli neid väärtusi ja juurutuse
saadavust ilma võtit jagamata.

## Mida õpid ja kontrollid

Mudel valib tööriista; MCP klient käivitab selle. Tööriista skeem kirjeldab
selle sisendparameetreid. Algse assistendi tööriistakutse ja selle
`tool_call_id` (tunnus, mis seob tulemuse kutsega) säilitamine pakkuja
vestluses võimaldab mudelil tulemust kasutada, mitte seda ära arvata.

Käivita [ühised Pythoni testid](../../../tests/python/README.md) asukoha
hoidla juurkataloogist. Võrguta pakkuja imitatsioon küsib `add(2, 20)` päris SDK-kliendi
kaudu ning kontrollib, et tulemus `22` tagastatakse pakkujale.
Reaalajas pilves käivitamine nõuab pakkuja mandaate ja juurutatud mudelit.

Lähtekoodimuster: [ametlik SDK-klient](https://py.sdk.modelcontextprotocol.io/client/).

## Kontrolli oma arusaamist

Kes käivitab mudeli valitud tööriista? MCP klient kutsub MCP-serverit,
seejärel tagastab tulemuse mudelile.

## Kokkuvõte

Klient käivitab mudeli valitud tööriista ja tagastab selle tulemuse mudelile.

## Järgmisena

Jätka teemaga [serveri kasutamine VS Code'is](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->