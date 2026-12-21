# MCP lõpp-punkti kaitsmine

Selle õppetunni sihtversioon on [MCP spetsifikatsioon 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ühenda kohalik MCP klient serveriga, mida kaitseb väljastaja antud token.

## Mida õpid

Seadista tokenite kontrollimine ja erista autentimist tokenite väljastamisest.

## Eeltingimused

Kasuta CPython-i **3.13.17**, **mcp==2.3.0**, ja **PyJWT==2.15.1**.
Vajad usaldatud väljastajat, kes saab sellele kohalikule ressursile juurdepääsutokeni väljastada.
JWT, RS256 ja JWKS-i terminoloogia kohta vaata [JWT laborit](../../jwt-lab/python/README.md).

## Seadistamine ja käivitamine

Selles kataloogis:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

macOS-is või Linuxis kasuta `source .venv/bin/activate` ja
`[ -e .env ] || cp .env.example .env`. Kopeerimistoiming säilitab olemasoleva
`.env` faili.
Määra `OAUTH_ISSUER` ja `OAUTH_JWKS_URL` väärtuseks oma usaldatud väljastaja ja selle avalik
võtmekomplekti URL ning määra
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Hangi sellelt väljastajalt RS256 juurdepääsutoken, mille audience/resource on võrdne
väärtusega `MCP_RESOURCE` ja täpse scope'iga `mcp:read`. Salvesta see faili `MCP_ACCESS_TOKEN`.
Kasuta väljastaja ja JWKS-i jaoks HTTPS-i väljaspool kohalikku arenduskeskkonda.

```powershell
python server.py
```

Käivita `python client.py` teises terminalis, kasutades sama keskkonda.
Klient avastab nüüdisaegse serveri ja kutsub `get_time`, mis tagastab
ajavöönditeadliku UTC ajatembli. Ära kunagi salvesta `.env` ega kasuta teenusepakkuja API-võtit
MCP juurdepääsutokenina.

## Mida õpid

Ametliku SDK `TokenVerifier` ja `AuthSettings` jõustavad autentimise,
täpsed scope'id ja ressursiga sidumise. Selles etapis kasutatakse ühist
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), mis kontrollib RS256
allkirju JWKS-i, väljastaja, audience'i, nõutavate identiteediväidete ja
aegumise alusel. Lahenduse etapis nõutakse `Admin.Write` mitte `mcp:read`.
Püsitokenit ega kohandatud päiste parsimise vahevara ei jää alles.

SDK avaldab `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Autentimata päringud saavad vastuseks 401 koos `WWW-Authenticate` ja metaandmete
viitega. Kehtivad tokenid, millel puudub nõutav scope, saavad vastuseks 403.
Tokeni küsimine täpselt määratud ressursi jaoks järgib RFC 8707.
See näidis kasutab olemasolevat tokenit; see ei näita interaktiivset
sisselogimist, nõusoleku küsimist ega PKCE-d.

Käivita [ühised Pythoni testid](../../../../tests/python/README.md) hoidla juurkataloogist. Need kasutavad kohalikku, ainult testimiseks mõeldud JWKS-väljastajat, mis kasutab päris RSA
allkirju, mitte kontrolli vahelejätvat kontrollijat. Välise väljastajaga integreerimiseks on vaja
mandaate ja usaldatud väljastajat.
Allikakoodimuster:

ametliku SDK autoriseerimine [Kontrolli, kas said aru](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Kas see näidis väljastab juurdepääsutokeneid? Ei. See valideerib usaldatud

väljastaja väljastatud tokeneid.
Tõrkeotsing

## Kui klient ei saa ühendust, kontrolli, kas server töötab pordis 8000.

401 või 403 korral kontrolli, et tokeni väljastaja, audience, aegumisaeg ja
scope vastavad seadistustele. Ära jaga tokenit ega seda sisaldavaid logisid. `mcp:read`
Kokkuvõte

## Server valideerib väljastaja antud tokeni enne päringu teenindamist.

Järgmiseks

## Jätka

autentimise lahendusega [autentimise lahendusega](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->