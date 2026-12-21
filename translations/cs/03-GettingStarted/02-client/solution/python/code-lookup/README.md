# Volitelné cvičení: lokální vyhledávání kódu přes stdio

Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Použijte CPython **3.13.17** a **mcp==2.3.0**, stejně jako v
[nastavení klienta Python](../README.md). Budete také potřebovat Git.

Vytvořte dočasný repozitář Git, výslovně jej vyberte a použijte klienta MCP
k vyhledání a zavolání lokálního vyhledávacího nástroje. Cloudový účet není potřeba.
Po instalaci připnuté závislosti cvičení nevyžaduje přístup k síti.

## Připravte dočasný repozitář

V tomto adresáři vyberte **novou, prázdnou** složku. Tyto příklady vytvoří
složku s názvem `lookup-fixture` v dočasném adresáři systému a zkopírují do ní
pouze přiloženou ukázku. Pokud tato cesta už existuje, zvolte jinou.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS nebo Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Klient spustí `server.py` s vybraným adresářem, odešle skutečný
`server/discover`, vypíše `find_symbol`a zavolá jej pro `parse_config`.
Výsledek ukazuje jeho definici na řádku 1 a volání na řádku 6 uvnitř
`load_config`Zkuste upravit dočasný `example.py` a znovu spustit klienta.
Až skončíte, odstraňte pouze dočasnou složku, kterou jste vytvořili.

## Pochopte hranice

- Výběr složky neznamená sandbox. Proces serveru má oprávnění operačního
  systému uživatele, který jej spustil. Použijte dočasnou složku,
  před spuštěním zkontrolujte každý server a v případě potřeby použijte izolaci na úrovni operačního systému.
- Tato ukázka čte pouze `example.py` a nevytváří index ani mezipaměť.
  Jiné lokální servery pro vyhledávání kódu mohou vytvářet indexy nebo mezipaměti. `git init`
  sám vytváří `.git` adresář.
- Tento klient se nepřipojuje k žádnému modelu. Klient připojený k modelu může odesílat
  vrácené řádky zdrojového kódu svému poskytovateli. Před povolením takové integrace zkontrolujte data a oprávnění;
  neodesílejte tajné údaje.
- Nástroj analyzuje syntaxi Pythonu, aniž by soubor spouštěl. Uvádí přímá volání
  pojmenovaných funkcí, nikoli úplný ani ověřený graf volání: aliasy, metody,
  dynamická volání, importy a chování za běhu vyžadují samostatnou analýzu.
  Volání v dekorátorech a výchozích hodnotách funkcí se přiřazují nadřazené
  funkci, nebo rozsahu modulu, pokud žádná taková funkce neexistuje. Nástroj přečte nejvýše 64 KiB
  a odmítá symbolicky odkazovaný `example.py`.

Spusťte [společné testy Pythonu pro modul 03](../../../../tests/python/README.md)
a otestujte tak vyhledání nástrojů, volání a zpracování chyb. Jako komunitní příklad lze uvést
[Sem](https://github.com/Ataraxy-Labs/sem) je open-source server pro vyhledávání kódu
který používá související principy ve skutečných repozitářích. Tato lekce jej nevyžaduje ani
nedoporučuje.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->