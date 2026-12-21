# Thibitisha tokeni za ufikiaji za OAuth zenye scope

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya MCP ya ndani inayokubali tokeni zenye scope kutoka kwa mtoaji anayeaminika.

## Utajifunza nini

Thibitisha sahihi na madai ya tokeni na utake scope mahususi.

## Mahitaji ya awali

Tumia CPython **3.13.17**, **mcp==2.3.0**, na **PyJWT==2.15.1**.
Unahitaji mtoaji anayeaminika anayeweza kutoa tokeni ya ufikiaji kwa rasilimali hii ya ndani.
Kwa istilahi za JWT, RS256 na JWKS, tazama
[maabara ya JWT](../../code/jwt-lab/python/README.md).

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
Weka `OAUTH_ISSUER`, `OAUTH_JWKS_URL`, na `MCP_RESOURCE` kwa seva yako ya uidhinishaji unayoamini na endpoint ya ndani. Rasilimali lazima iwe
kwa amri hii ya uzinduzi.
`http://127.0.0.1:8000/mcp` kwa amri hii ya uzinduzi.
Pata tokeni ya ufikiaji yenye audience hiyo ya rasilimali/na scope halisi
`Admin.Write`; weka `MCP_ACCESS_TOKEN`. Kithibitishaji kinahitaji `iss`, `aud`,
`exp`, `iat`, `sub`, `client_id`, na `scope` string.
Weka usanidi wa mtoaji ulingane na URL halisi ya mtoaji kwenye tokeni.
Tumia HTTPS kwa mtoaji na JWKS nje ya uendelezaji wa ndani.

```powershell
python server.py
```

Katika terminal nyingine yenye mazingira yale yale, endesha `python client.py`.
Matokeo yana muda wa sasa wenye `+00:00` offset ya UTC.
Usiweke kamwe kwenye hazina `.env`. `util.py` huthibitisha tokeni; haiundi tena
tokeni au kuandika vitambulisho kwenye `.env`.

## Unachojifunza na kuthibitisha

Seva huthibitisha sahihi za RS256 kupitia URL ya JWKS iliyosanidiwa,
mtoaji, audience, muda wa kuisha, madai ya utambulisho, na ulinganifu halisi wa scope.
SDK `AuthSettings(validate_token_resource=True)` huongeza uunganishaji wa rasilimali.
SDK hutoa metadata ya rasilimali iliyolindwa ya RFC 9728 na changamoto za 401;
RFC 8707 huunganisha tokeni zilizotolewa na rasilimali hii.
Seva haitumi tokeni za ufikiaji kwa huduma nyingine.

Ya [hatua ya msingi](../../code/basic/python/README.md) hutumia kithibitishaji hiki hicho lakini
hutaka `mcp:read`; hatua hii inaonyesha sera tofauti ya uidhinishaji.
Ya [maabara ya JWT](../../code/jwt-lab/python/README.md) hufafanua sahihi, si
utoaji wa OAuth. Hakuna hatua inayochukua nafasi ya seva halisi ya uidhinishaji.

Endesha [majaribio ya Python yaliyoshirikiwa](../../../tests/python/README.md) kutoka kwenye
mzizi wa hazina. Yanatumia msikilizaji halisi wa HTTP na JWKS za majaribio tu
mtoaji/audience/muda wa kuisha
hitilafu, ukaguzi wa scope halisi, metadata, mihuri ya muda ya UTC, na ukaguzi wa Host/na Origin.
Majaribio haya ya nje ya mtandao hayathibitishi muunganisho na mtoaji wa nje au
kuingia/PKCE; hayo yanahitaji seva tofauti ya uidhinishaji iliyosanidiwa.

Muundo wa chanzo: [uidhinishaji rasmi wa SDK](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Hakiki uelewa wako

Je, seva hii hutoa tokeni? Hapana. Huthibitisha tokeni za ufikiaji kutoka kwa seva ya
uidhinishaji.

## Utatuzi wa matatizo

Ikiwa mteja hawezi kuunganisha, hakikisha seva inaendesha kwenye port 8000.
Kwa 401 au 403, thibitisha mtoaji, audience, muda wa kuisha wa tokeni, na
`Admin.Write` scope vinaendana na mipangilio. Usishiriki tokeni au kumbukumbu zilizo na
tokeni hiyo.

## Muhtasari

Seva huthibitisha tokeni zilizotolewa na mtoaji na kutekeleza scope inayohitajika.

## Nini kinafuata

Endelea na [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->