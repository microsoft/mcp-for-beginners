# Referenčné poznámky k Go a Ruby

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ide o referenčné poznámky, nie o kurz. Kurz nemá riešenie pre Go ani Ruby
riešenie, takže tu nie je nič, čo by sa dalo porovnať so spoločným prepisom. Každá
poznámka odpovedá na jednu otázku, ktorú si migračný tím zvykne klásť, a obsahuje odkaz na
vydanie, ktoré na ňu odpovedá.

> [!NOTE]
> **NEOVERENÉ:** Pre toto laboratórne cvičenie nebolo nainštalované ani spustené Go ani Ruby. Každé
> nižšie uvedené tvrdenie je citované alebo parafrázované z označeného zdrojového kódu a poznámok k vydaniu,
> na ktoré odkazuje.

## Go 1.9.0: stavové HTTP potichu vyjedná nižšiu verziu

Go SDK 1.9.0 je vydanie zamerané na opravy a spevnenie. Jeho
[poznámky k vydaniu](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
uvádzajú, že „nepridáva novú revíziu protokolu: `2026-07-28` zostáva najnovšou verziou
ktorú SDK vyjednáva“. Podpora verzie 2026-07-28 prišla vo vydaní
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
a toto vydanie uvádza nastavenie, ktoré treba skontrolovať:

> Transport Streamable HTTP prijíma požiadavky s verziou protokolu
> `2026-07-28` iba vtedy, keď `StreamableHTTPOptions.Stateless = true`. Ak chcete
> sprístupniť nový protokol cez HTTP, nastavte `Stateless = true`; ak chcete
> zachovať stavové relácie, vaši klienti vyjednajú nižšiu verziu, až na `2025-11-25`.

Pole `Stateless bool` sa nachádza v `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 vo v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Jeho komentár ho spája s MCP bez relácie
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). V
bezstavovom režime obslužný program prijíma iba `POST`, a `GET` a `DELETE` získajú
`405 Method Not Allowed` (L157, L414-423).

**Prečo je to dôležité pre toto laboratórne cvičenie.** Stavový server Go nezlyhá pri modernom
klientovi. Odpovie a klient skončí pri 2025-11-25. Python SDK 2.3.0 má dokonca
komentár pre tento prípad: server, ktorý odpovie `server/discover` ale
neoznamuje žiadnu modernú verziu („predvolené stavové streamovanie v go-sdk robí
toto“) dostane `initialize` záložnú verziu (`mcp/client/_probe.py` L104-111). To je
tiché zníženie verzie, ktoré zachytáva kontrola `require_modern()` . Ak
migrujete HTTP server Go, nastavte `Stateless = true` a skontrolujte trasu, nielen
zostavenie.

## Ruby 1.13.0: zbernica odberov pre viac než jeden proces

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
pridáva rozšíriteľnú zbernicu odberov
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Problém,
ktorý rieši, sa týka škálovania: jeden `subscriptions/listen` stream sa nachádza v
procese, ktorý ho prijal, takže zmena publikovaná iným workerom alebo
replikou sa k nemu nikdy nedostala. PR to nazýva „poslednou zostávajúcou časťou
stavu medzi procesmi v modernom životnom cykle“.

- Odovzdajte zbernicu transportu Streamable HTTP pomocou `subscription_bus:`
  kľúčového argumentu
  ([`streamable_http_transport.rb` L262 vo v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Musí reagovať na `publish` a `subscribe`, inak transport vyvolá
  `ArgumentError` (L380-382).
- Predvolené nastavenie `MCP::Server::SubscriptionBus` je v rámci jedného procesu
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Sprievodca [odbermi](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  opisuje zbernicu využívajúcu Redis. Súčasťou SDK nie je žiadny adaptér sprostredkovateľa.

**Porovnajte to s Pythonom.** Lekcia o
[odberoch](../../19-subscriptions/README.md) používa v Pythone
`InMemorySubscriptionBus` a uvádza, že repliky za vyvažovačom záťaže potrebujú
zbernicu `SubscriptionBus` založenú na zdieľanej službe publikovania a odberu. PR Ruby
uvádza, že prenáša rovnaké rozhranie ako implementácia Pythonu `SubscriptionBus` a TypeScriptu
`ServerEventBus`. Návrhová otázka je vo všetkých troch rovnaká: ktorý
proces uchováva stream a ako sa k nemu dostane zmena vykonaná inde?

## Úrovne nie sú prísľubmi funkcií

Na [zozname SDK](https://modelcontextprotocol.io/docs/sdk)sú Go aj Ruby
oba v úrovni 1. Stránka s [úrovňami SDK](https://modelcontextprotocol.io/community/sdk-tiers)
uvádza, že rozšírenia protokolu, ako napríklad Tasks, „nie sú povinné pre žiadnu úroveň“. Skontrolujte
poznámky ku každému vydaniu, či obsahujú funkciu, ktorú potrebujete.

Vráťte sa na [prehľad lekcie](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->