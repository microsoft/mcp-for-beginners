# Sajili zana za Python kwa kutumia skima

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Endesha seva ya Python ya kiwango cha chini inayoeleza na kuthibitisha hoja za zana.
Skima hufafanua majina na aina za hoja zinazotarajiwa.

## Utakayojifunza

Sajili zana kwa kutumia skima na uiite kutoka kwa mteja wa MCP.

## Mahitaji ya awali

Tumia CPython **3.13.17** na **mcp==2.3.0**.

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Kwenye macOS au Linux, iwashe kwa kutumia `source .venv/bin/activate`.
Mteja huwasha seva ya kiwango cha chini ya stdio na kuita `add(5, 3)`.
Matokeo yanaorodhesha `add` zana na maudhui ya matokeo yana `8.0`.

## Unachojifunza

`tools/schema.py` hufafanua modeli ya ingizo kwa kutumia Pydantic, maktaba ya Python ya data
ya uthibitishaji;
`tools/add.py` huoanisha skima na kidhibiti chake. Seva hutangaza
kamili `model_json_schema()` badala ya kuunda upya skima inayopoteza taarifa kwa mkono.
Husajili `on_*` vidhibiti vya SDK na kurejesha makosa ya zana kwa ingizo batili.

Endesha [majaribio ya Python yanayotumiwa kwa pamoja](../../../tests/python/README.md) kutoka kwenye
mzizi wa hazina. Yanathibitisha ugunduzi, miito sahihi na batili, uthabiti wa orodha
na utekelezaji wa mteja nje ya saraka hii.

Muundo wa chanzo: [mwongozo rasmi wa seva ya kiwango cha chini](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Utatuzi wa matatizo

Ikiwa Python haiwezi kuleta `mcp` au `pydantic`, washa mazingira pepe na
endesha tena `python -m pip install -r requirements.txt` kutoka kwenye saraka hii.

## Pima uelewa wako

Kwa nini utoe skima kamili ya ingizo? Huwafahamisha wateja hoja ambazo zana
inakubali na huwezesha uthibitishaji.

## Muhtasari

Seva huthibitisha hoja za zana dhidi ya skima na kushughulikia kila mwito.

## Kinachofuata

Rudi kwenye [somo la seva ya kina](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->