# Laboratoř podnikového ověřování: řešení v TypeScriptu

> Tato lekce cílí na [specifikaci MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Tento port spouští hlavní kontrakt laboratoře v rámci jednoho procesu se stejnými lokálními vystaviteli,
audience a ID klientů jako [řešení v Pythonu](../python/README.md). Nepotřebuje
MCP SDK, protože se zabývá vydáváním a kontrolou tokenů, nikoli transportem MCP. Každé spuštění vygeneruje vlastní podpisové klíče, takže repozitář neobsahuje žádné
klíče.
klíče.

## Předpoklady

- Node.js 26.14.0
- Žádné cloudové prostředky, účty ani přístup k síti

## Spuštění

V této složce spusťte:

```powershell
npm ci
npm run build
npm test
```

Očekávejte `tests 13`, `pass 13`, a `fail 0`. Souhrn každého scénáře bez tokenů vypíšete spuštěním
příkazu `npm start`.

## Co testy dokazují

Každý test končí auditem v `src/audit.ts`, který ověřuje každý token
vydaný nebo přijatý a vyvolá chybu, pokud některý tok rozšířil přístup. Tok, který se musí
zastavit, také nevrátí žádnou odpověď s tokenem ani výsledek nástroje.

| Kritérium | Test |
| --- | --- |
| Tři odlišné audience při výměně ID-JAG a odmítnutí ID-JAG serverem MCP | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Token s přihlašovacími údaji klienta nemá předmět uživatele a nemůže volat nástroj delegovaný uživatelem | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Token s nesprávnou audience je odmítnut, zatímco kontrolní případ se správnou audience projde | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Přechod na delegování uživatelem, když není inzerováno EMA | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Čisté selhání, když je EMA povinné nebo není k dispozici náhradní možnost | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Nesoulad `iss` podle RFC 9207 zastaví klienta ještě před odesláním jakéhokoli požadavku na token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Odmítnutí obnovovacího tokenu vede k opětovné autorizaci se stejnými rozsahy | `handles a declined refresh token by re-authorizing with the same scopes` |
| Žádný `offline_access` požadavek, pokud jej AS neuvádí | `doesn't ask for offline_access when the AS doesn't list it` |
| Obnovení nikdy nepřidá rozsahy | `never lets a refresh add scopes` |
| URL metadat s cestou v pořadí SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Přihlašovací údaje jsou indexovány podle vystavitele | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegování uživatelem s PKCE, `resource`a dodatečným ověřením | `user delegation steps up to notes:write and acts for Alice` |

Pokud odstraníte `iss` z `checkAuthorizationResponse` v
`src/client.ts`, dva testy RFC 9207 selžou.

## Co tento port nezahrnuje

Laboratoř v Pythonu zahrnuje také následující, které tento port nepokrývá:

- Poskytovatele ověřování MCP Python SDK vůči testovacím přípravkům
- Registraci CIMD a DCR po přesunu serveru a DCR `application_type`
- Tabulky porušení nároků ID-JAG a zásady skupin IdP
- Test, který odešle nesouhlasné `Mcp-Method` nebo `Mcp-Name` záhlaví. Server
  prostředků je kontroluje, ale žádný test v tomto portu neodesílá nesoulad.
- Kontroly konzistence přepisu a souboru README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->