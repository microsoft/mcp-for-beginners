# Linda sehemu ya mwisho ya MCP

Somo hili linalenga [vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Unganisha mteja wa ndani wa MCP kwenye seva inayolindwa na tokeni iliyotolewa na mtoaji.

## Utajifunza nini

Sanidi uthibitishaji wa tokeni na utofautishe uthibitishaji wa utambulisho na utoaji wa tokeni.

## Mahitaji ya awali

Tumia CPython **3.13.17**, **mcp==2.3.0**, na **PyJWT==2.15.1**.
Unahitaji mtoaji unayemwamini anayeweza kutoa tokeni ya ufikiaji kwa rasilimali hii ya ndani.
Kwa istilahi za JWT, RS256 na JWKS, angalia [maabara ya JWT](../../jwt-lab/python/README.md).

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Kwenye macOS au Linux, tumia `source .venv/bin/activate` na
`[ -e .env ] || cp .env.example .env`. Hatua ya kunakili huhifadhi iliyopo
`.env` faili.
Weka `OAUTH_ISSUER` na `OAUTH_JWKS_URL` ziwe za mtoaji wako unayemwamini na za
URL ya seti yake ya funguo za umma, na uweke
`MCP_RESOURCE=http://127.0.0.1:8000/mcp`.
Pata tokeni ya ufikiaji ya RS256 kutoka kwa mtoaji huyo yenye hadhira/rasilimali iliyo sawa
na `MCP_RESOURCE` wigo halisi `mcp:read`. Iweke ndani ya `MCP_ACCESS_TOKEN`.
Tumia HTTPS kwa mtoaji na JWKS nje ya mazingira ya uendelezaji wa ndani.

```powershell
python server.py
```

Endesha `python client.py` kwenye terminali ya pili ukitumia mazingira yale yale.
Mteja hugundua seva ya kisasa na kuita `get_time`, ambayo hurejesha
muhuri wa muda wa UTC wenye taarifa za ukanda wa saa. Usikabidhi kamwe `.env` au kutumia ufunguo wa API wa mtoa huduma kama
tokeni ya ufikiaji ya MCP.

## Unachojifunza

SDK rasmi `TokenVerifier` na `AuthSettings` hutekeleza uthibitishaji,
wigo halisi na uhusishaji wa rasilimali. Hatua hii hutumia
[`JWTVerifier`](../../../../../../../03-GettingStarted/11-simple-auth/solution/python/util.py), ambayo hukagua saini za RS256
dhidi ya JWKS, mtoaji, hadhira, madai ya utambulisho yanayohitajika na
muda wa kuisha. Hatua ya suluhisho inahitaji `Admin.Write` badala ya `mcp:read`.
Hakuna tokeni isiyobadilika au programu ya kati maalum ya kuchanganua vichwa iliyosalia.

SDK huchapisha `/.well-known/oauth-protected-resource/mcp` (RFC 9728).
Miito isiyothibitishwa hupokea 401 yenye `WWW-Authenticate` na kielekezi cha metadata
Tokeni halali zisizo na wigo unaohitajika hupokea 403.
Kuomba tokeni kwa rasilimali husika kunafuata RFC 8707.
Sampuli hii hutumia tokeni iliyopo; haionyeshi kuingia shirikishi
idhini, au PKCE.

Endesha [majaribio ya Python yanayoshirikiwa](../../../../tests/python/README.md) kutoka kwenye
mzizi wa hazina. Yanatumia mtoaji wa JWKS wa majaribio wa ndani pekee, wenye saini halisi za RSA, wala si kithibitishaji kinachoruka ukaguzi. Uunganishaji na mtoaji wa nje unahitaji
vitambulisho na mtoaji unayemwamini.
vitambulisho na mtoaji unayemwamini.

Muundo wa chanzo: [uidhinishaji wa SDK rasmi](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Jipime uelewa

Je, sampuli hii hutoa tokeni za ufikiaji? Hapana. Huthibitisha tokeni kutoka kwa mtoaji
anayeaminika.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuunganisha, hakikisha seva inaendesha kwenye port 8000.
Kwa 401 au 403, thibitisha kuwa mtoaji wa tokeni, hadhira, muda wa kuisha na `mcp:read`
wigo vinaendana na mipangilio. Usishiriki tokeni au kumbukumbu zilizo nayo.

## Muhtasari

Seva huthibitisha tokeni iliyotolewa na mtoaji kabla ya kushughulikia ombi.

## Hatua inayofuata

Endelea na [suluhisho la uthibitishaji](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->