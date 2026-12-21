# Autentifikácia v podnikových prostrediach v Pythone

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite delegovanie používateľa, rozšírenie poverení klienta a autorizáciu spravovanú podnikom
voči lokálnemu IdP, lokálnemu autorizačnému serveru MCP a dvom
lokálnym serverom MCP. Najprv si prečítajte [prehľad lekcie](../../README.md) ako prvé.

> [!CAUTION]
> Ide o ukážkové pomôcky, nie o produkčný kód. Podpisujú tokeny pomocou
> dočasných kľúčov ES256 generovaných v pamäti, používajú pevne nastavené hodiny a smerujú
> požiadavky „HTTP“ cez volania funkcií. Nezverejňujú JWKS, nerotujú
> kľúče, bezpečne neukladajú tajomstvá ani neotvárajú soket. V reálnych nasadeniach používajte svojho poskytovateľa identity a
> podporu OAuth v MCP SDK.

## Požiadavky a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS alebo/Linuxe aktivujte prostredie pomocou `source .venv/bin/activate` namiesto toho.
Jedinou pevne určenou závislosťou je MCP SDK 2.3.0. Nainštaluje aj PyJWT a `cryptography`, ktoré
pomôcky používajú na podpisovanie tokenov. Ak chcete testy spúšťať pomocou pytest, nainštalujte aj
`"pytest>=9.2.0,<10"`Spúšťač štandardnej knižnice `unittest` funguje tiež.

## Spustenie

```powershell
python -W error demo.py
```

Ukážka spustí osem scenárov a vypíše jednu správu JSON. Správa nikdy
neobsahuje token. Porovnajte ju s
[očakávaným výstupom](../../README.md#expected-output).

Ak chcete znova vygenerovať prepisy HTTP v `../../transcripts`, spustite:

```powershell
python -W error demo.py --write-transcripts
```

Test porovnáva uložené prepisy s čerstvým výstupom, preto ich znova vygenerujte
vždy, keď zmeníte ukážkovú pomôcku.

## Overenie

```powershell
python -W error -m pytest -q
```

Alebo bez pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Očakávajte 33 úspešných testov. Nepotrebujú sieť: jeden test zakáže sokety a
spustí každý scenár. Každý test sa končí auditom, ktorý kontroluje každý vydaný alebo
prijatý token podľa limitov načítaných z konfigurácie. Ak teda tok rozšíri
prístup, zlyhá test, ktorý ho spustil. Pozrite si
[Overenie správania](../../README.md#verify-the-behavior) k testom priradeným
ku každému kritériu.

## Čo sa nachádza v tomto adresári

| Súbor | Čo robí |
| --- | --- |
| `idp.py` | Podnikový IdP. Prihlasuje používateľov a potom vymieňa token ID za ID-JAG (RFC 8693) podľa skupinovej politiky. |
| `authorization_server.py` | Autorizačný server MCP s vydavateľom obsahujúcim cestu. Podporuje `authorization_code` s PKCE, `refresh_token`, `client_credentials`, ako aj grant JWT bearer pre ID-JAG. Pokiaľ to nie je nakonfigurované, odmieta obnovovacie tokeny. |
| `resource_server.py` | Vrstva HTTP servera MCP. Kontroluje `typ`, `iss`, `aud`, rozsah a `Mcp-Method` a `Mcp-Name` hlavičky a poskytuje metadáta chráneného zdroja. |
| `discovery.py` | Vytvára adresy URL metadát v poradí SEP-2351 a kontroluje metadáta `issuer`. |
| `client.py` | Traja klienti: delegovanie používateľa, služba a agent EMA. Zahŕňa tiež kontrolu RFC 9207, vyjednávanie rozšírení, záložný mechanizmus a poverenia viazané na vydavateľa. |
| `world.py` | Prepája jednotlivé strany do jedného sveta v pamäti, smeruje požiadavky podľa hostiteľa a cesty a odmieta každý hostiteľ, ktorý nevlastní. |
| `tokens.py` | Pomocné funkcie na podpisovanie a overovanie JWT určené iba na výučbu. |
| `wire.py` | Jednoduché typy požiadaviek a odpovedí v štýle HTTP. |
| `asgi.py` | Adaptér ASGI, ktorý umožňuje poskytovateľom OAuth v MCP SDK volať ukážkové pomôcky priamo v procese. |
| `demo.py` | Spúšťa scenáre, vypisuje správu a vytvára prepisy. |
| `test_enterprise_auth.py` | Testy. |

## Vyskúšajte iné nastavenie ukážkovej pomôcky

`world.build_world()` prijíma pomenované argumenty, ktoré menia vždy iba jednu vec.
Napríklad vypnite profil ID-JAG v metadátach autorizačného servera
a nastavte pre agenta EMA záložného klienta. V tomto adresári spustite:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Očakávaný výstup:

```text
200 ['fallback:authorization_code']
```

Bez `fallback=`agent vyvolá `ExtensionUnavailable` skôr, než odošle
akúkoľvek požiadavku na token. Ďalšie nastavenia nájdete `build_world` v `world.py` pri ostatných nastaveniach, ako
napríklad `metadata_location`, `issue_refresh_tokens`, `include_iss`, a
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->