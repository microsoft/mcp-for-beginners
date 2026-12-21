# Uthibitishaji wa Enterprise katika Python

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utekelezaji wa uwakilishi wa mtumiaji, kiendelezi cha vitambulisho vya mteja, na
Uidhinishaji unaosimamiwa na Enterprise dhidi ya IdP ya ndani, seva ya uidhinishaji ya MCP ya ndani, na seva mbili
za MCP za ndani. Soma [muhtasari wa somo](../../README.md) kwanza.

> [!CAUTION]
> Hivi ni vielelezo vya kufundishia, si msimbo wa uzalishaji. Husaini tokeni kwa kutumia
> funguo za ES256 za muda mfupi zinazozalishwa kwenye kumbukumbu, hutumia saa isiyobadilika, na huelekeza maombi ya
> "HTTP" kupitia miito ya vitendaji. Havichapishi JWKS, havibadilishi
> funguo, havihifadhi siri kwa usalama, wala kufungua soketi. Tumia mtoa huduma wako wa utambulisho na
> usaidizi wa OAuth wa MCP SDK katika utekelezaji halisi.

## Mahitaji ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa kwa kutumia `source .venv/bin/activate` badala yake.
Kifurushi pekee kilichofungwa kwa toleo maalum ni MCP SDK 2.3.0. Pia husakinisha PyJWT na `cryptography`, ambacho
vielelezo hutumia kusaini tokeni. Ili kuendesha majaribio kwa pytest, sakinisha pia
`"pytest>=9.2.0,<10"`Kitekelezaji cha maktaba ya kawaida cha `unittest` hufanya kazi pia.

## Endesha

```powershell
python -W error demo.py
```

Onyesho huendesha matukio manane na kuchapisha ripoti moja ya JSON. Ripoti hiyo kamwe
haina tokeni. Linganisha na
[matokeo yanayotarajiwa](../../README.md#expected-output).

Ili kuzalisha upya nakala za HTTP katika `../../transcripts`, endesha:

```powershell
python -W error demo.py --write-transcripts
```

Jaribio hulinganisha nakala zilizowasilishwa na matokeo mapya, kwa hiyo zizalishe upya
kila unapobadilisha kielelezo.

## Thibitisha

```powershell
python -W error -m pytest -q
```

Au, bila pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Tarajia majaribio 33 kufaulu. Hayahitaji mtandao: jaribio moja huzima soketi na
huendesha kila tukio. Kila jaribio huishia kwa ukaguzi unaothibitisha kila tokeni iliyotolewa au
iliyokubaliwa dhidi ya vikomo vilivyochukuliwa kutoka kwenye usanidi, kwa hiyo mtiririko unaopanua
ufikiaji husababisha jaribio lililouendesha lishindwe. Tazama
[Thibitisha tabia](../../README.md#verify-the-behavior) kwa majaribio yaliyohusishwa
na kila kigezo.

## Yaliyomo katika saraka hii

| Faili | Kazi yake |
| --- | --- |
| `idp.py` | IdP ya Enterprise. Huthibitisha watumiaji, kisha hubadilisha tokeni ya ID kuwa ID-JAG (RFC 8693) chini ya sera ya kikundi. |
| `authorization_server.py` | Seva ya uidhinishaji ya MCP yenye mtoaji aliye na njia. Husaidia `authorization_code` kwa PKCE, `refresh_token`, `client_credentials`, na utoaji wa JWT bearer kwa ID-JAG. Hukataa tokeni za kuhuisha isipokuwa zisanidiwe. |
| `resource_server.py` | Safu ya HTTP ya seva ya MCP. Hukagua `typ`, `iss`, `aud`, wigo, na `Mcp-Method` na `Mcp-Name` vichwa vya habari, na hutoa metadata ya rasilimali zinazolindwa. |
| `discovery.py` | Hujenga URL za metadata kwa mpangilio wa SEP-2351 na hukagua metadata `issuer`. |
| `client.py` | Wateja watatu: uwakilishi wa mtumiaji, huduma, na wakala wa EMA. Pia ukaguzi wa RFC 9207, mazungumzo ya kiendelezi, utaratibu mbadala, na vitambulisho vinavyofungamanishwa na mtoaji. |
| `world.py` | Huunganisha wahusika katika ulimwengu mmoja wa ndani ya kumbukumbu, huelekeza maombi kulingana na seva pangishi na njia, na hukataa seva pangishi yoyote isiyo chini ya udhibiti wake. |
| `tokens.py` | Vifaa saidizi vya kufundishia pekee vya kusaini na kuthibitisha JWT. |
| `wire.py` | Aina ndogo za maombi na majibu zinazofanana na HTTP. |
| `asgi.py` | Adapta ya ASGI inayowezesha watoa OAuth wa MCP SDK kuita vielelezo ndani ya mchakato. |
| `demo.py` | Huendesha matukio, huchapisha ripoti, na kutoa nakala za mawasiliano. |
| `test_enterprise_auth.py` | Majaribio. |

## Jaribu mipangilio tofauti ya kielelezo

`world.build_world()` hupokea hoja za maneno muhimu zinazobadilisha jambo moja kwa wakati mmoja.
Kwa mfano, zima wasifu wa ID-JAG katika metadata ya seva ya uidhinishaji
na umpe wakala wa EMA mteja wa utaratibu mbadala. Kutoka kwenye saraka hii:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Matokeo yanayotarajiwa:

```text
200 ['fallback:authorization_code']
```

Bila `fallback=`, wakala huibua `ExtensionUnavailable` kabla hajatuma
ombi lolote la tokeni. Soma `build_world` katika `world.py` kwa mipangilio mingine, kama vile
na `metadata_location`, `issue_refresh_tokens`, `include_iss`, na
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->