# Voliteľné cvičenie: lokálne vyhľadávanie v kóde cez stdio

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použite CPython **3.13.17** a **mcp==2.3.0**, ako v
[nastavení klienta Python](../README.md). Budete tiež potrebovať Git.

Vytvorte dočasný repozitár Git, výslovne ho vyberte a pomocou klienta MCP
vyhľadajte a zavolajte lokálny nástroj na vyhľadávanie. Nepotrebujete cloudové konto.
Po nainštalovaní pripnutej závislosti cvičenie nevyžaduje prístup k sieti.

## Pripravte dočasný repozitár

V tomto adresári vyberte **nový, prázdny** priečinok. Tieto príklady vytvoria priečinok
s názvom `lookup-fixture` v dočasnom adresári systému a skopírujú doň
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

Klient spustí `server.py` vo vybranom adresári, odošle skutočný
`server/discover`, vypíše `find_symbol`a zavolá ho pre `parse_config`. Nástroj
výsledok uvádza jeho definíciu na riadku 1 a volanie na riadku 6 v rámci
`load_config`Skúste upraviť dočasný `example.py` a znova spustiť klienta.
Po dokončení odstráňte iba dočasný priečinok, ktorý ste vytvorili.

## Pochopte hranice

- Výber priečinka neznamená izoláciu v sandboxe. Proces servera má oprávnenia operačného
  systému používateľa, ktorý ho spustil. Použite dočasný priečinok,
  pred spustením skontrolujte každý server a v prípade potreby použite izoláciu na úrovni operačného systému.
- Tento príklad číta iba `example.py` a nevytvára index ani vyrovnávaciu pamäť.
  Iné lokálne servery na vyhľadávanie kódu môžu zapisovať indexy alebo vyrovnávacie pamäte. `git init`
  sám vytvára adresár s názvom `.git` .
- Tento klient sa nepripája k modelu. Klient pripojený k modelu môže odosielať
  vrátené riadky zdrojového kódu svojmu poskytovateľovi. Pred
  povolením takejto integrácie skontrolujte údaje a oprávnenia; neposielajte tajné údaje.
- Nástroj analyzuje syntax Pythonu bez spustenia súboru. Uvádza priame volania
  mien, nie úplný ani overený graf volaní: aliasy, metódy,
  dynamické volania, importy a správanie za behu vyžadujú samostatnú analýzu.
  Volania v dekorátoroch a predvolených hodnotách funkcií sa priraďujú k nadradenej
  funkcii, alebo k rozsahu modulu, ak taká funkcia neexistuje. Číta najviac 64 KiB
  a odmieta aj symbolicky odkazovanú cestu `example.py`.

Spustite [zdieľané testy Pythonu pre modul 03](../../../../tests/python/README.md)
na overenie vyhľadávania, volaní a spracovania chýb. Ako komunitný príklad
[Sem](https://github.com/Ataraxy-Labs/sem) je open source server na vyhľadávanie kódu
ktorý uplatňuje podobné princípy v skutočných repozitároch. Toto cvičenie ho nevyžaduje ani
neodporúča.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->