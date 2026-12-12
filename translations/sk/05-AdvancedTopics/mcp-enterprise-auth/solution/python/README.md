# Podniková autentifikácia v Pythone

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite delegovanie používateľa, rozšírenie poverení klienta a autorizáciu spravovanú podnikom
voči lokálnemu IdP, lokálnemu autorizačnému serveru MCP a dvom
lokálnym serverom MCP. Najprv si prečítajte [prehľad lekcie](../../README.md) lekcie.

> [!CAUTION]
> Ide o výukové pomôcky, nie produkčný kód. Podpisujú tokeny pomocou
> dočasných kľúčov ES256 generovaných v pamäti, používajú pevne nastavený čas a smerujú
> požiadavky „HTTP“ prostredníctvom volaní funkcií. Nezverejňujú JWKS, nemenia
> kľúče, bezpečne neukladajú tajomstvá ani neotvárajú soket. V reálnych nasadeniach používajte svojho poskytovateľa identity a
> podporu OAuth v súprave SDK MCP.

## Predpoklady a nastavenie

Použite Python 3.13.17. V tomto adresári:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

V systéme macOS/Linuxe aktivujte pomocou `source .venv/bin/activate` namiesto toho.
Jedinou pripnutou závislosťou je MCP SDK 2.3.0. Nainštaluje sa s ním aj PyJWT a `cryptography`, ktoré
pomáhajú podpísať tokeny vo výukových pomôckach. Ak chcete testy spúšťať pomocou pytest, nainštalujte aj
`"pytest>=9.2.0,<10"`. Funguje aj spúšťač `unittest` zo štandardnej knižnice.

## Spustenie

```powershell
python -W error demo.py
```

Ukážka spustí osem scenárov a vypíše jednu správu JSON. Správa nikdy
neobsahuje token. Porovnajte ju s
[očakávaným výstupom](../../README.md#expected-output).

Ak chcete znova vygenerovať prepisy HTTP v súbore `../../transcripts`, spustite:

```powershell
python -W error demo.py --write-transcripts
```

Test porovnáva uložené prepisy s čerstvým výstupom, preto ich znova vygenerujte
vždy, keď zmeníte výukovú pomôcku.

## Overenie

```powershell
python -W error -m pytest -q
```

Alebo bez pytest:

```powershell
python -W error -m unittest -v test_enterprise_auth
```

Očakáva sa 33 úspešných testov. Nepotrebujú sieť: jeden test vypne sokety a
spustí každý scenár. Každý test sa končí auditom, ktorý kontroluje každý vydaný alebo
prijatý token podľa limitov z konfigurácie, takže každý tok, ktorý rozšíri
prístup, spôsobí zlyhanie testu, ktorý ho spustil. Pozrite si
[Overenie správania](../../README.md#verify-the-behavior) a zistite, ktoré testy zodpovedajú
jednotlivým kritériám.

## Obsah tohto adresára

| Súbor | Popis |
| --- | --- |
| `idp.py` | Podnikový IdP. Prihlasuje používateľov a potom vymieňa token ID za ID-JAG (podľa RFC 8693) v rámci skupinovej politiky. |
| `authorization_server.py` | Autorizačný server MCP s vydavateľom obsahujúcim cestu. Podporuje `authorization_code` s PKCE, `refresh_token`, `client_credentials`a grant JWT bearer pre ID-JAG. Obnovovacie tokeny odmieta, pokiaľ nie sú nakonfigurované. |
| `resource_server.py` | Vrstva HTTP servera MCP. Kontroluje `typ`, `iss`, `aud`, rozsah a `Mcp-Method` hlavičky `Mcp-Name` a poskytuje metadáta chránených zdrojov. |
| `discovery.py` | Vytvára adresy URL metadát v poradí podľa SEP-2351 a kontroluje metadáta `issuer`. |
| `client.py` | Traja klienti: delegovanie používateľa, služba a agent EMA. Zahŕňa aj kontrolu RFC 9207, dohodnutie rozšírenia, záložný postup a poverenia viazané na vydavateľa. |
| `world.py` | Zapája jednotlivé strany do jedného sveta v pamäti, smeruje požiadavky podľa hostiteľa a cesty a odmieta každý hostiteľ, ktorý mu nepatrí. |
| `tokens.py` | Pomocné funkcie na podpisovanie a overovanie JWT určené len na výučbu. |
| `wire.py` | Jednoduché typy požiadaviek a odpovedí v štýle HTTP. |
| `asgi.py` | Adaptér ASGI, ktorý umožňuje poskytovateľom OAuth súpravy SDK MCP volať výukové pomôcky priamo v procese. |
| `demo.py` | Spúšťa scenáre, vypíše správu a vykreslí prepisy. |
| `test_enterprise_auth.py` | Testy. |

## Vyskúšajte iné nastavenie výukovej pomôcky

`world.build_world()` prijíma pomenované argumenty, ktoré vždy menia iba jednu vec.
Napríklad vypnite profil ID-JAG v metadátach autorizačného servera
a nastavte agentovi EMA záložného klienta. V tomto adresári spustite:

```powershell
python -W error -c "import demo, world; w = world.build_world(advertise_id_jag=False); agent = demo.ema_agent(w, fallback=demo.desktop(w)); print(agent.call('https://mcp.example.com/notes', 'list_my_notes').status, agent.steps)"
```

Očakávaný výstup:

```text
200 ['fallback:authorization_code']
```

Bez `fallback=`agent vyvolá `ExtensionUnavailable` skôr, než odošle
akúkoľvek požiadavku na token. Ďalšie nastavenia nájdete `build_world` v `world.py` , napríklad
ako `metadata_location`, `issue_refresh_tokens`, `include_iss`a
`support_client_credentials`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->