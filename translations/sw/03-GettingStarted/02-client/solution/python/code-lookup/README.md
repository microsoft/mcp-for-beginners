# Zoezi la hiari: utafutaji wa msimbo wa ndani kupitia stdio

Somo hili linalenga [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia CPython **3.13.17** na **mcp==2.3.0**, kama ilivyo kwenye
[usanidi wa mteja wa Python](../README.md). Utahitaji pia Git.

Unda hazina ya Git ya muda, ichague waziwazi, na utumie mteja wa MCP
kugundua na kuita zana ya utafutaji ya ndani. Akaunti ya huduma ya wingu haihitajiki.
Baada ya kusakinisha utegemezi uliobainishwa, zoezi hili halihitaji ufikiaji wa mtandao.

## Andaa hazina ya muda

Kutoka kwenye saraka hii, chagua **folda mpya isiyo na kitu** . Mifano hii huunda
folda inayoitwa `lookup-fixture` ndani ya saraka ya muda ya mfumo wako na kunakili
mfano uliounganishwa pekee ndani yake. Ikiwa njia hiyo tayari ipo, chagua nyingine.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS au Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Mteja huwasha `server.py` ukiwa na saraka iliyochaguliwa, hutuma
`server/discover`, huorodhesha `find_symbol`, na kuiita kwa ajili ya `parse_config`.
Matokeo yanaonyesha ufafanuzi wake kwenye mstari wa 1 na mwito kwenye mstari wa 6 ndani ya
`load_config`. Jaribu kuhariri hazina ya muda `example.py` na uendeshe tena mteja.
Ukimaliza, ondoa tu folda ya muda uliyounda.

## Elewa mipaka

- Kuchagua folda si sawa na kuweka mazingira yaliyotengwa. Mchakato wa seva una ruhusa za mfumo wa uendeshaji
  za mtumiaji aliyeuanzisha. Tumia folda ya muda,
  kagua seva yoyote kabla ya kuiendesha, na utumie utengaji wa kiwango cha mfumo wa uendeshaji ikihitajika.
- Kifaa hiki cha majaribio husoma tu `example.py` na hakitengenezi faharasa wala akiba.
  Seva nyingine za ndani za utafutaji wa msimbo zinaweza kuandika faharasa au akiba. `git init`
  yenyewe huandika saraka ya `.git` .
- Mteja huyu hauunganishi na modeli. Mteja uliounganishwa na modeli unaweza kutuma
  mistari ya msimbo chanzo iliyorudishwa kwa mtoa huduma wake. Kagua data na ruhusa kabla ya
  kuwezesha muunganisho huo; usitume siri.
- Zana hii huchanganua sintaksia ya Python bila kutekeleza faili. Huripoti miito ya moja kwa moja ya majina,
  si grafu kamili au iliyothibitishwa ya miito: majina mbadala, mbinu, miito
  inayobadilika, uingizaji wa moduli, na tabia wakati wa utekelezaji vinahitaji uchanganuzi tofauti.
  Miito katika mapambo ya vitendaji na thamani chaguo-msingi huhusishwa na kitendaji
  kinachovizunguka, au na upeo wa moduli ikiwa hakuna kitendaji. Husoma hadi KiB 64
  na hukataa `example.py`.

Endesha [majaribio ya Python ya Moduli 03 yaliyoshirikiwa](../../../../tests/python/README.md)
ili kujaribu ugunduzi, miito, na ushughulikiaji wa hitilafu. Kama mfano wa jumuiya,
[Sem](https://github.com/Ataraxy-Labs/sem) ni seva huria ya utafutaji wa msimbo
inayotumia mawazo yanayohusiana kwenye hazina halisi. Haihitajiki wala
haijaidhinishwa na zoezi hili.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->