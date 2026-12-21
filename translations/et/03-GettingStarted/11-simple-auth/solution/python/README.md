# Kontrolli scope'iga piiratud OAuthi access-tokeneid

See õppetund on suunatud [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Käivita kohalik MCP-server, mis aktsepteerib usaldatud väljastaja scope'iga piiratud tokeneid.

## Mida õpid

Kontrolli tokeni allkirja ja väiteid ning nõua kindlat scope'i.

## Eeldused

Kasuta CPython **3.13.17**, **mcp==2.3.0**, ja **PyJWT==2.15.1**.
Vajad usaldatud väljastajat, mis saab väljastada sellele kohalikule ressursile access-tokeni.
JWT, RS256 ja JWKS-i terminoloogia kohta vaata
[JWT laborit](../../code/jwt-lab/python/README.md).

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS-is või Linuxis kasuta `source .venv/bin/activate` ja
`[ -e .env ] || cp .env.example .env`. Kopeerimistoiming säilitab olemasoleva
`.env` faili.
Määra `OAUTH_ISSUER`, `OAUTH_JWKS_URL`ja `MCP_RESOURCE` oma usaldatud
autoriseerimisserveri ja kohaliku lõpp-punkti jaoks. Ressurss peab olema
`http://127.0.0.1:8000/mcp` selle käivituskäsu jaoks.
Hangi access-token selle ressursi/sihtrühma ja täpse scope'iga
`Admin.Write`; määra `MCP_ACCESS_TOKEN`. Verifier nõuab `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`ja tühikutega eraldatud `scope` stringi.
Hoia väljastaja konfiguratsioon kooskõlas tokeni täpse väljastaja URL-iga.
Kasuta väljastaja ja JWKS-i jaoks HTTPS-i väljaspool kohalikku arenduskeskkonda.

```powershell
python server.py
```

Käivita teises, sama keskkonnaga terminalis `python client.py`.
Tulemus sisaldab praegust kellaaega koos `+00:00` UTC nihkega.
Ära kunagi lisa versioonihaldusse `.env`. `util.py` kontrollib tokeneid; see ei loo enam
tokeneid ega kirjuta mandaate faili `.env`.

## Mida õpid ja kontrollid

Server valideerib RS256 allkirju seadistatud JWKS URL-i kaudu,
väljastajat, sihtrühma, aegumist, identiteediväiteid ja täpset scope'i kuulumist.
SDK `AuthSettings(validate_token_resource=True)` lisab ressursiga sidumise.
SDK pakub RFC 9728 kaitstud ressursi metaandmeid ja 401-väljakutseid;
RFC 8707 seob väljastatud tokenid selle ressursiga.
Server ei edasta access-tokeneid teisele teenusele.

See [põhietapp](../../code/basic/python/README.md) kasutab sama verifierit, kuid
nõuab `mcp:read`; see etapp näitab teistsugust autoriseerimispoliitikat.
See [JWT labor](../../code/jwt-lab/python/README.md) selgitab allkirju, mitte
OAuthi tokenite väljastamist. Kumbki etapp ei asenda päris autoriseerimisserverit.

Käivita [jagatud Pythoni testid](../../../tests/python/README.md) hoidla
juurkataloogist. Need kasutavad päris HTTP-kuulajat ja ainult testimiseks mõeldud JWKS-i
väljastajat, vigaseid Bearer-päiseid, kehtetuid allkirju, väljastaja/sihtrühma/aegumise
tõrkeid, täpse scope'i kontrolle, metaandmeid, UTC ajatempleid ning Host/ja Origin-kontrolle.
Need võrguühenduseta testid ei tõenda välise väljastajaga integreerimist ega interaktiivset
sisselogimist/ega PKCE-d; nende jaoks on vaja eraldi seadistatud autoriseerimisserverit.

Lähtekoodimuster: [ametliku SDK autoriseerimine](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kontrolli oma arusaamist

Kas see server väljastab tokeneid? Ei. See valideerib seadistatud
autoriseerimisserveri access-tokeneid.

## Tõrkeotsing

Kui klient ei saa ühendust luua, kontrolli, kas server töötab pordil 8000.
401 või 403 korral kontrolli tokeni väljastajat, sihtrühma, aegumist ja
`Admin.Write` seda, kas scope vastab seadetele. Ära jaga tokenit ega logisid, mis seda sisaldavad
tokenit.

## Kokkuvõte

Server valideerib väljastaja antud tokeneid ja jõustab nõutud scope'i.

## Järgmisena

Jätka teemaga [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->