# Sampuli ya MCP ya kikokotoo cha Python

Somo hili linalenga [Vipimo vya MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Tumia CPython **3.13.17** na **mcp==2.3.0**.

Sampuli hii ya hiari inaambatana na [somo lako la kwanza la seva](../../01-first-server/README.md).
Inaweka wazi zana nne za hesabu kupitia muunganisho wa ndani wa stdio; hai
hitaji huduma ya AI au ufunguo wa API.

## Utakachojifunza

Endesha kikokotoo cha ndani na utambue jinsi kinavyoripoti mgawanyo batili.

## Mahitaji ya awali

Kagua somo la seva ya kwanza hapo juu na utumie CPython 3.13.17 pamoja na MCP
Python SDK.

## Sanidi na uendeshe

Kutoka kwenye saraka hii:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python mcp_calculator_server.py
```

Kwenye macOS au Linux, washa mazingira kwa kutumia `source .venv/bin/activate`.
Seva husubiri JSON-RPC kwenye stdin. Sanidi mwenyeji wa kisasa wa MCP kwa kutumia
kitekelezi cha Python cha mazingira haya na njia kamili ya hati.
Ni kawaida kwa mchakato kusubiri mteja badala ya kuonyesha ukurasa wa wavuti.
Bonyeza Ctrl+C ili kuisimamisha.

## Unachojifunza na kuthibitisha

SDK huzalisha skima za `add`, `subtract`, `multiply`, na `divide`.
Kila skima hufafanua ingizo zinazotarajiwa za zana. Stdio humaanisha kuwa mteja na
seva huwasiliana kupitia ingizo na matokeo ya kawaida.
Mgawanyo kwa sifuri hutoa `isError: true`; si mfuatano wa maandishi unaoonekana kama mafanikio.
Sampuli hii hutumia ugunduzi na metadata asilia za SDK, si vifungashio maalum vya mtiririko
vinavyoingiza matoleo au kubadilisha majibu ya hitilafu.

Kutoka kwenye mzizi wa hazina:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
python -m pytest -q 03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Tazama [matrix ya majaribio ya pamoja](../../tests/python/README.md) kwa ajili ya ushughulikiaji wa wire
na vikwazo. `test_calculator.py` pia huendeshwa kivyake kwa pytest.

## Utatuzi wa matatizo

Ikiwa Python haiwezi kuingiza `mcp`, washa mazingira pepe na usakinishe
`requirements.txt` kutoka kwenye saraka hii ya sampuli. Ikiwa `pytest` haipo, sakinisha
mahitaji ya majaribio yaliyoonyeshwa hapo juu. Mwenyeji anapaswa kuanzisha seva kama mchakato mdogo wa stdio
badala ya kuunganisha kwenye mlango wa HTTP.

Muundo wa chanzo: [zana rasmi za SDK](https://py.sdk.modelcontextprotocol.io/servers/tools/).

## Jipime

Nini hutokea kigawanyo kinapokuwa sifuri? Zana hurejesha matokeo ya hitilafu.

## Muhtasari

Seva ya ndani huweka wazi zana nne za hesabu na hukataa mgawanyo kwa sifuri.

## Hatua inayofuata

Endelea na [mteja wako wa kwanza](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->