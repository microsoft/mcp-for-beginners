# Usajili katika Python

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Sikiliza mabadiliko ya ubao, pata data upya kwa kila tukio, na urejeshe hali baada ya seva
kufunga mtiririko. Soma [muhtasari wa somo](../../README.md) kwanza.

## Mahitaji ya awali na usanidi

Tumia Python 3.13.17. Katika saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Kwenye macOS/Linux, washa kwa kutumia `source .venv/bin/activate` badala yake.
Kitu pekee kilichofungwa kwenye toleo ni MCP SDK 2.3.0.

## Endesha

```powershell
python -W error client.py
```

Mteja huanza `server.py` kupitia stdio, hupitia mzunguko mmoja wa usajili wa
maisha yake, na huchapisha ripoti ya JSON. Linganisha na
[matokeo yanayotarajiwa](../../README.md#run-the-lab).

## Thibitisha

```powershell
python -W error -m unittest -v test_subscriptions
```

Tarajia majaribio 14 yapite. Mengi huunganishwa moja kwa moja kwenye seva inayoendeshwa ndani ya mchakato.
Jaribio la kupotea kwa usafirishaji badala yake huendesha kisambaza JSON-RPC cha SDK kupitia mitiririko ya kumbukumbu,
hufunga matokeo ya seva bila matokeo ya kukamilika, na kufungua muunganisho
mpya. Hukagua `SubscriptionLost`, kusikiliza tena, picha mpya ya hali
baada ya mabadiliko yaliyokosekana, kutocheza tena matukio, na kuwasilisha matukio mapya.
Majaribio ya kujaribu tena hupitisha seva kupitia `recording_relay` kutoka
`wire_recorder.py`, hutupa ya kwanza `add_task` jibu, na hujaribu tena kwa kutumia au bila
kichwa cha `operation_key`. Jaribio la mteja lililoandikwa kwenye nyaraka huendesha mteja wa stdio kama
mchakato mdogo ukiwa na `--record`, kisha hukagua ufuatiliaji uliorekodiwa.

## Rekodi ufuatiliaji wa mawasiliano

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Ili kurekodi seva yoyote ya stdio, katika lugha yoyote, weka kinasa mbele ya
amri yake: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Tazama [Jinsi ya kutofautisha mtiririko wa kusikiliza na mtiririko wa kuita](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->