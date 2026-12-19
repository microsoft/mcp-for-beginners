# Kugundua si sawa na kuamini katika Python

> Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Thibitisha orodha ya ndani ya usajili, funga ufafanuzi wa zana ambazo mtu ameidhinisha,
na uhifadhi matokeo ya zana kama data iliyonukuliwa. Soma [muhtasari wa maabara](../../README.md)
kwanza.

## Mahitaji ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS//Linux, washa kwa kutumia `source .venv/bin/activate` badala yake. Kitu pekee
kilichofungwa ni MCP SDK 2.3.0. Ukaguzi wa schema hutumia `jsonschema`, ambayo SDK
tayari husakinisha.

## Endesha

```powershell
python -W error client.py
```

Mteja huthibitisha orodha tatu zilizo katika `fixtures`huanzisha `server.py` kupitia
stdio mara tatu, na kuchapisha ripoti ya JSON. Linganisha na
[matokeo yanayotarajiwa](../../README.md#run-the-lab).

Chaguo la hiari ni Beta. Kila uendeshaji huanzisha fixture kwenye
`127.0.0.1` mlango usiotumika, kisha huisimamisha:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Faili

| Faili | Madhumuni |
| --- | --- |
| `trust_gate.py` | Uthibitishaji wa orodha, upatanishaji wa vifurushi, orodha ya ruhusa inayotegemea chanzo, ukokotoaji wa heshi za ufafanuzi, lango la zana, na matokeo yaliyonukuliwa |
| `server.py` | Hii ni `MCPServer` fixture. Iendeshe kwa `--variant trusted` au `--variant changed` kupitia stdio. Kwa chaguo la hiari, `loopback_http` huiwasilisha kwenye `127.0.0.1` pamoja na AI Catalog na Server Card. |
| `client.py` | Maelezo ya hatua tatu za uendeshaji |
| `server_card.py` | Upatikanaji wa kadi, uthibitishaji wake, na ulinganisho na wa chaguo la hiari la Beta `server/discover` |
| `server_card_elective.py` | Huendesha chaguo la hiari kwa lahaja moja ya kadi |
| `skill_gate.py` | Lango la upande wa mwenyeji la chaguo la hiari la Skills: ukaguzi wa manifesti, idhini zinazofungamanishwa na chanzo, usomaji wa uvivu uliothibitishwa, na `allowed-tools` ruhusa |
| `fixtures/skills.json` | Picha tatu `skills/list` zilizorekodiwa: zinazoaminika, faili iliyoongezwa, na maelezo yaliyobadilishwa |
| `test_discover_vs_trust.py` | Majaribio 37 ya nje ya mtandao |
| `fixtures/` | Orodha halali, isiyo halali, yenye namespace isiyo sahihi, na metadata ya kifurushi cha ndani pamoja na `mcp-name` alama yake |
| `schema/` | Schema za usajili na Server Card zilizofungwa, leseni zake, na [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) zenye URL, commit, na heshi za SHA-256 |

## Thibitisha

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Tarajia majaribio 37 yapite. Unaweza pia kuyaendesha kwa
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Majaribio hayatumii mtandao isipokuwa kwa `127.0.0.1` na hayahitaji vitambulisho vya kuingia; fixture
haiandiki popote. Mengi huunganisha kwenye seva iliyo ndani ya mchakato. Majaribio ya chaguo la hiari
huanzisha fixture ya HTTP kwenye mlango wa loopback usiotumika, na majaribio ya hati zilizoandikwa
huendesha `client.py` na `server_card_elective.py` kama michakato midogo huku
maonyo yakichukuliwa kuwa makosa.

| Darasa la jaribio | Linachothibitisha |
| --- | --- |
| `ListingTests` | Orodha halali hupita. Orodha isiyo halali hushindwa kuthibitisha schema iliyofungwa, na orodha yenye namespace isiyo sahihi hushindwa kwenye namespace na umiliki. Namespace zinazofanana kwa sura, kutolingana kwa vifurushi, alama zisizo sahihi za npm au OCI, safu za matoleo, na baiti za schema zilizobadilishwa hukataliwa. |
| `DiscoveryIsNotPermissionTests` | Zana iliyogunduliwa haiwezi kuitwa hadi iwe kwenye orodha ya ruhusa. `readOnlyHint` haitoi idhini. Idhini hufuata chanzo kilichosanidiwa, si `serverInfo`. |
| `ToolPoisoningTests` | Ufafanuzi usiobadilika hupita. Maelezo yaliyobadilishwa, zana mpya, au mabadiliko ya maelezo ya ziada pekee huzuia matumizi hadi mtu aidhinishe. Matokeo yaliyobadilishwa na maandishi yaliyodungwa hubaki kuwa data iliyonukuliwa pamoja na chanzo chake. |
| `ServerCardElectiveTests` | Chaguo la hiari la Beta: kadi sahihi inalingana na `server/discover` na haitoi ruhusa yoyote; kadi iliyopotoka hushindwa ikilinganishwa na `server/discover`, kadi isiyo halali hushindwa kuthibitisha schema, HTTP ya kawaida nje ya loopback hukataliwa, na ingizo la katalogi linahitaji moja tu kati ya `url` au `data`. |
| `DocumentedScriptsTests` | Hati zote mbili huendeshwa kwa `-W error`, haziandiki chochote kwenye stderr, na huchapisha matokeo muhimu. |

Rudi kwenye [muhtasari wa maabara](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->