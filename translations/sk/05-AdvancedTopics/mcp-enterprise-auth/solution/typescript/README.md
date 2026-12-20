# Laboratórium podnikového overovania identity: riešenie v TypeScripte

> Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento port spúšťa základný kontrakt laboratória v rámci jedného procesu, s rovnakými lokálnymi vydavateľmi,
publikami a ID klientov ako v [riešení v Pythone](../python/README.md). Nepotrebuje
MCP SDK, pretože pokrýva vydávanie a kontrolu tokenov, nie prenos MCP. Každé
spustenie generuje vlastné podpisové kľúče, takže repozitár neobsahuje žiadne
kľúče.

## Predpoklady

- Node.js 26.14.0
- Žiadne cloudové zdroje, účty ani prístup k sieti

## Spustenie

V tomto priečinku spustite:

```powershell
npm ci
npm run build
npm test
```

Očakávajte `tests 13`, `pass 13`, a `fail 0`. Ak chcete vypísať súhrn jednotlivých scenárov
bez tokenov, spustite `npm start`.

## Čo testy dokazujú

Každý test sa končí auditom v `src/audit.ts`ktorom sa overuje každý token
vydaný alebo prijatý a ktorý zlyhá, ak ktorýkoľvek tok rozšíril prístup. Tok, ktorý sa musí
zastaviť, tiež nevracia odpoveď s tokenom ani výsledok nástroja.

| Kritérium | Test |
| --- | --- |
| Tri odlišné publiká vo výmene ID-JAG a server MCP odmietne token ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token client credentials nemá predmet používateľa a nemôže volať nástroj delegovaný používateľom | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token s nesprávnym publikom sa odmietne, pričom je k dispozícii kontrolný token so správnym publikom | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Návrat k delegovaniu používateľa, keď sa EMA neoznamuje | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Čisté zlyhanie, keď je EMA povinné alebo neexistuje náhradná možnosť | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Nesúlad podľa RFC 9207 `iss` zastaví klienta pred každou žiadosťou o token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Zamietnutý obnovovací token vedie k opätovnej autorizácii s rovnakými rozsahmi | `handles a declined refresh token by re-authorizing with the same scopes` |
| Žiadna `offline_access` požiadavka, keď ju AS neuvádza | `doesn't ask for offline_access when the AS doesn't list it` |
| Obnovenie nikdy nepridáva rozsahy | `never lets a refresh add scopes` |
| URL metadát s cestou v poradí SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Prihlasovacie údaje sú priradené k vydavateľovi | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegovanie používateľa s PKCE, `resource`a zvýšeným overením | `user delegation steps up to notes:write and acts for Alice` |

Ak odstránite `iss` porovnanie z `checkAuthorizationResponse` v
`src/client.ts`, dva testy RFC 9207 zlyhajú.

## Čo tento port nepokrýva

Laboratórium v Pythone pokrýva aj nasledujúce veci, ktoré tento port nepokrýva:

- Poskytovateľov autentifikácie MCP Python SDK voči testovacím prípravkom
- Registráciu CIMD a DCR po presunutí servera a DCR `application_type`
- Tabuľky porušení deklarácií ID-JAG a pravidiel skupín IdP
- Test, ktorý odosiela nezhodné `Mcp-Method` alebo `Mcp-Name` hlavičky. Server
  zdrojov ich kontroluje, ale žiadny test v tomto porte neodosiela nezhodu.
- Kontroly konzistentnosti prepisu a README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->