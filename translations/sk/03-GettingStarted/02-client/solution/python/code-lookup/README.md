# Voliteľné cvičenie: lokálne vyhľadávanie v kóde cez stdio

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17** a **mcp==2.3.0**, ako v
[nastavení klienta Python](../README.md). Budete potrebovať aj Git.

Vytvorte dočasný repozitár Git, výslovne ho vyberte a použite klienta MCP
na vyhľadanie a zavolanie lokálneho vyhľadávacieho nástroja. Cloudový účet nie je potrebný.
Po nainštalovaní pripnutej závislosti cvičenie nevyžaduje prístup k sieti.

## Pripravte dočasný repozitár

V tomto adresári vyberte **nový, prázdny** priečinok. Tieto príklady vytvoria
priečinok s názvom `lookup-fixture` v systémovom dočasnom adresári a skopírujú doň
iba pribalený príklad. Ak táto cesta už existuje, vyberte inú.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS alebo Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klient spustí `server.py` so zvoleným adresárom, odošle skutočnú požiadavku
`server/discover`, vypíše `find_symbol`a zavolá ho pre `parse_config`.
Výsledok uvádza jeho definíciu na riadku 1 a volanie na riadku 6 v
`load_config`Skúste upraviť dočasný súbor `example.py` a znova spustite klienta.
Po dokončení odstráňte iba dočasný priečinok, ktorý ste vytvorili.

## Pochopte hranice

- Výber priečinka neznamená izoláciu v prostredí sandbox. Proces servera má oprávnenia operačného
  systému používateľa, ktorý ho spustil. Použite dočasný priečinok,
  pred spustením skontrolujte každý server a v prípade potreby použite izoláciu na úrovni OS.
- Táto testovacia vzorka číta iba `example.py` a nevytvára index ani vyrovnávaciu pamäť.
  Iné lokálne servery na vyhľadávanie v kóde môžu zapisovať indexy alebo vyrovnávacie pamäte. `git init`
  sám vytvára `.git` adresár.
- Tento klient sa nepripája k modelu. Klient pripojený k modelu môže odosielať
  vrátené riadky zdrojového kódu svojmu poskytovateľovi. Pred
  povolením takejto integrácie skontrolujte údaje a oprávnenia; neposielajte tajomstvá.
- Nástroj analyzuje syntax Pythonu bez spustenia súboru. Uvádza priame volania
  mien, nie úplný ani overený graf volaní: aliasy, metódy,
  dynamické volania, importy a správanie za behu vyžadujú samostatnú analýzu.
  Volania vo dekorátoroch funkcií a predvolených hodnotách sa priraďujú k obklopujúcej
  funkcii, alebo k rozsahu modulu, ak taká funkcia neexistuje. Nástroj prečíta najviac 64 KiB
  a odmietne prípad, keď je `example.py`.

Spustite [spoločné testy Pythonu pre modul 03](../../../../tests/python/README.md)
na otestovanie vyhľadávania, volaní a spracovania chýb. Ako komunitný príklad
[Sem](https://github.com/Ataraxy-Labs/sem) je open-source server na vyhľadávanie v kóde
nie je potrebný ani
odporúčaný týmto cvičením.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->