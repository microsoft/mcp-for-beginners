# Referenčné poznámky pre Go a Ruby

> Táto lekcia sa zameriava na [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Toto sú referenčné poznámky, nie študijná cesta. Kurz nemá riešenie v Go ani Ruby,
takže tu nie je nič, čo by sa dalo spustiť oproti spoločnému prepisu. Každá
poznámka odpovedá na jednu otázku, ktorú si migračný tím zvykne klásť, a odkazuje na
vydanie, ktoré na ňu odpovedá.

> [!NOTE]
> **NEOVERENÉ:** V tomto laboratórnom cvičení nebolo nainštalované ani spustené Go či Ruby. Každé
> nižšie uvedené tvrdenie je citované alebo parafrázované z označeného zdrojového kódu a poznámok k vydaniu,
> na ktoré odkazuje.

## Go 1.9.0: stavové HTTP potichu vyjednáva nižšiu verziu

Go SDK 1.9.0 je vydanie zamerané na opravy a spevnenie. Jeho
[poznámky k vydaniu](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
hovoria, že „nepridáva žiadnu novú revíziu protokolu: `2026-07-28` zostáva najnovšou verziou
ktorú SDK vyjednáva“. Podpora verzie 2026-07-28 prišla vo vydaní
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
a toto vydanie uvádza nastavenie, ktoré treba skontrolovať:

> Transport Streamable HTTP prijíma požiadavky s verziou protokolu
> `2026-07-28` iba vtedy, keď `StreamableHTTPOptions.Stateless = true`. Ak chcete
> sprístupniť nový protokol cez HTTP, nastavte `Stateless = true`; ak chcete
> zachovať stavové relácie, vaši klienti vyjednajú nižšiu verziu až po `2025-11-25`.

Pole je `Stateless bool` v `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 vo v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Jeho komentár ho spája s MCP bez relácie
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). V
bezstavovom režime handler prijíma iba `POST`a `GET` a `DELETE` dostanú
`405 Method Not Allowed` (L157, L414-423).

**Prečo je to dôležité pre toto laboratórne cvičenie.** Stavový server Go nesklame moderného
klienta. Odpovie a klient skončí pri verzii 2025-11-25. Python SDK 2.3.0 má dokonca
komentár k tomuto prípadu: server, ktorý odpovie `server/discover` ale
neinzeruje žiadnu novšiu verziu („predvolená stavová implementácia streamovania v go-sdk robí
to“) prejde na `initialize` náhradnú verziu (`mcp/client/_probe.py` L104-111). Práve to je
tiché zníženie verzie, ktoré zachytí kontrola v tomto laboratórnom cvičení. `require_modern()` Ak
migrujete server Go HTTP, nastavte `Stateless = true` a skontrolujte trasovanie, nielen
zostavenie.

## Ruby 1.13.0: zbernica odberov pre viac než jeden proces

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
pridáva zásuvnú zbernicu odberov
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Problém
ktorý rieši, sa týka škálovania: jeden `subscriptions/listen` prúd žije v
procese, ktorý ho prijal, takže zmena publikovaná iným workerom alebo
replikou sa k nemu nikdy nedostala. PR to označuje ako „jediný zostávajúci prvok
stavu medzi procesmi v modernom životnom cykle“.

- Odovzdajte zbernicu transportu Streamable HTTP pomocou `subscription_bus:`
  kľúčového argumentu
  ([`streamable_http_transport.rb` L262 vo v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Musí podporovať `publish` a `subscribe`, inak transport vyhodí výnimku
  `ArgumentError` (L380-382).
- Predvolená možnosť `MCP::Server::SubscriptionBus` funguje v rámci procesu
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Sprievodca [odbermi](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  načrtáva zbernicu postavenú na Redis. So SDK sa nedodáva žiadny adaptér sprostredkovateľa.

**Porovnajte to s Pythonom.** Lekcia o
[odberoch](../../19-subscriptions/README.md) používa v Pythone
`InMemorySubscriptionBus` a uvádza, že repliky za nástrojom na vyvažovanie záťaže potrebujú
zbernicu `SubscriptionBus` založenú na zdieľanej službe publish-subscribe. Ruby PR
hovorí, že prenáša rovnaký bod rozšírenia ako v Pythone `SubscriptionBus` a TypeScripte
`ServerEventBus`. Návrhová otázka je vo všetkých troch rovnaká: ktorý
proces drží prúd a ako sa k nemu dostane zmena vykonaná inde?

## Úrovne nie sú prísľubmi funkcií

Na [zozname SDK](https://modelcontextprotocol.io/docs/sdk), Go a Ruby sú
obe v úrovni 1. Stránka o [úrovniach SDK](https://modelcontextprotocol.io/community/sdk-tiers)
uvádza, že rozšírenia protokolu, ako napríklad Tasks, „nie sú povinné pre žiadnu úroveň“. Skontrolujte
poznámky ku každému vydaniu, či obsahujú požadovanú funkciu.

Späť na [prehľad lekcie](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->