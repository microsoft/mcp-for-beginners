# Laboratórium podnikovej autentifikácie: riešenie v TypeScripte

> Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Táto implementácia spúšťa základný kontrakt laboratória v rámci jedného procesu s rovnakými lokálnymi vydavateľmi,
publikami a ID klientov ako [riešenie v Pythone](../python/README.md). Nepotrebuje
MCP SDK, pretože sa zaoberá vydávaním a kontrolou tokenov, nie prenosom MCP
Každé spustenie vygeneruje vlastné podpisové kľúče, takže sa v repozitári nenachádzajú žiadne
kľúče.

## Predpoklady

- Node.js 26.14.0
- Žiadne cloudové zdroje, účty ani sieťové pripojenie

## Spustenie

V tomto priečinku spustite:

```powershell
npm ci
npm run build
npm test
```

Očakávajte `tests 13`, `pass 13`, a `fail 0`. Ak chcete vypísať súhrn jednotlivých scenárov bez tokenov, spustite
Ak chcete vypísať súhrn bez tokenov, spustite `npm start`.

## Čo testy dokazujú

Každý test sa končí auditom v `src/audit.ts`ktorom sa overuje každý token
vydaný alebo prijatý, a pri rozšírení prístupu v ktoromkoľvek toku vyvolá chybu. Tok, ktorý sa musí
zastaviť, neposkytne ani odpoveď s tokenom, ani výsledok nástroja.

| Kritérium | Test |
| --- | --- |
| Tri rôzne publiká vo výmene ID-JAG a odmietnutie tokenu ID-JAG serverom MCP | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token s povereniami klienta nemá predmet používateľa a nemožno ho použiť na volanie nástroja delegovaného používateľovi | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token s nesprávnym publikom sa odmietne, zatiaľ čo kontrolný token so správnym publikom sa prijme | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Návrat k delegovaniu používateľovi, keď nie je inzerované EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Čisté zlyhanie, keď je EMA povinné alebo neexistuje záložná možnosť | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Nesúlad podľa RFC 9207 `iss` zastaví klienta ešte pred akoukoľvek požiadavkou na token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Odmietnutie obnovovacieho tokenu vedie k opätovnej autorizácii s rovnakými rozsahmi | `handles a declined refresh token by re-authorizing with the same scopes` |
| Žiadna `offline_access` požiadavka, ak ju AS neuvádza | `doesn't ask for offline_access when the AS doesn't list it` |
| Obnovenie nikdy nepridá rozsahy | `never lets a refresh add scopes` |
| URL metadát s cestou v poradí SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Poverenia sa priraďujú podľa vydavateľa | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegovanie používateľovi s PKCE, `resource`, a zvýšenie úrovne oprávnení | `user delegation steps up to notes:write and acts for Alice` |

Ak odstránite `iss` porovnanie z `checkAuthorizationResponse` v
`src/client.ts`, oba testy RFC 9207 zlyhajú.

## Čo táto implementácia nepokrýva

Laboratórium v Pythone pokrýva aj nasledujúce prípady, ktoré táto implementácia nepokrýva:

- Poskytovatelia autentifikácie MCP SDK pre Python voči testovacím prípravkom
- Registrácia CIMD a DCR po presunutí servera a DCR `application_type`
- Tabuľky porušení nárokov ID-JAG a pravidlá skupín IdP
- Test, ktorý odošle nezhodné `Mcp-Method` alebo `Mcp-Name` hlavičky. Server zdrojov
  ich kontroluje, ale žiadny test v tejto implementácii neodosiela nezhodu.
- Kontroly konzistentnosti prepisu a súboru README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->