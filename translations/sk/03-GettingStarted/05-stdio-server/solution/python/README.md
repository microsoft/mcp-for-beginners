# Nízkoúrovňový server Pythonu so štandardným vstupom a výstupom

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Preskúmajte server, ktorý spracúva požiadavky na nástroje MCP cez štandardný vstup a výstup.
Hostiteľ spustí server ako podproces a vymieňa si s ním správy JSON-RPC
(štruktúrované požiadavky a odpovede) prostredníctvom týchto streamov.

## Čo sa naučíte

Používať nízkoúrovňové obslužné rutiny na vypísanie nástrojov a overovanie volaní.

## Predpoklady

Použite CPython **3.13.17** a **mcp==2.3.0**.

## Nastavenie a spustenie

V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

V systéme macOS alebo Linux aktivujte prostredie pomocou `source .venv/bin/activate`.
Server čaká na stdin. Pripojte moderného hostiteľa MCP pomocou
spustiteľného súboru Pythonu z tohto prostredia a absolútnej cesty k `server.py`.
Diagnostický výstup zapisujte na stderr: stdout obsahuje iba JSON-RPC.
Server zapisuje poskytnuté názvy a čísla do stderr. Používajte necitlivé
ukážkové hodnoty a pred zdieľaním skontrolujte protokoly.

## Čo sa naučíte

Nízkoúrovňový `Server` prijíma `on_list_tools` a `on_call_tool` obslužné rutiny,
nie zastarané dekorátory. Poskytuje `add`, `multiply`, `get_greeting`, ako aj
`get_server_info`. Na rozdiel od `MCPServer`, nízkoúrovňová obslužná rutina musí overiť
argumenty; tento príklad overuje každé volanie podľa inzerovanej schémy JSON.
Schéma opisuje očakávané názvy a typy argumentov.
Neplatné argumenty a neznáme nástroje vedú k explicitným výsledkom s chybou.
Napríklad volanie `add` s `{"a": 5, "b": 3}` vráti text `8`.

Spustite [zdieľané testy Pythonu](../../../tests/python/README.md) z
koreňového adresára repozitára. Testy vyhľadajú skutočný podproces, zavolajú každý nástroj a
overia metadáta moderných výsledkov a chyby pri nepodporovanej verzii.

Vzor zdrojového kódu: [oficiálna príručka k nízkoúrovňovým serverom](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Vyskúšajte server

Po nainštalovaní zdieľaných požiadaviek testov spustite tento príkaz z koreňového
adresára repozitára v rovnakom prostredí Pythonu:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Vybrané testy by mali prejsť. Spúšťajú vlastný podproces servera, takže
keď skončíte, zastavte server v prvom termináli.

## Riešenie problémov

Ak importy zlyhajú, aktivujte prostredie obsahujúce ukážku a zdieľané
požiadavky testov. Ak vyhľadávanie v systéme Windows vyprší, skúste nastaviť
`PYTHONUNBUFFERED=1` v testovacom termináli pred opätovným spustením príkazu.
V PowerShelli ho nastavte pomocou `$env:PYTHONUNBUFFERED = "1"`.

## Overte si, čo ste sa naučili

Čo musí táto nízkoúrovňová obslužná rutina urobiť s argumentmi nástroja? Overiť ich podľa
inzerovanej schémy pred spustením nástroja.

## Zhrnutie

Server overuje vstupy nástrojov a vymieňa si správy MCP cez stdio.

## Čo ďalej

Pokračujte témou [Streamable HTTP](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->