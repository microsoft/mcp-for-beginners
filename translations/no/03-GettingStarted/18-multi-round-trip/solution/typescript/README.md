# Inndata over flere runder i TypeScript

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær hjelpere for typet elicitering, signert tilstand, eksplisitte brukerdata og et nytt forsøk
med en ny ID. Les [grensene for identitet og replay](../../README.md#protect-continuation-state).

## Forutsetninger og oppsett

Bruk Node.js 26.14.0 og Python 3.13.17 for testkjøreren som bruker standardbiblioteket.
I denne katalogen:

```powershell
npm ci
npm run build
```

Modulære klient/server/kjernepakkene er låst til 2.4.0, Node-adapteren til
2.1.2, Zod til 4.6.7 og TypeScript til 6.0.3. Den modulære SDK-ens laveste støttede versjon
er 2.0.0; dette eksemplet bruker det nyere målet for repositoriet.

Feltet `cross-spawn` låser den oppstrøms committen for 7.1.1-utgivelsen
`f408280b07671b1c24d22c7282259016da80403a`, i tråd med konvensjonen i repositoriet
for den korrigerte Windows-avhengigheten for oppstart av prosesser. npm verifiserer
arkivintegriteten til låsefilen; det er ikke nødvendig å omgå TLS.

## Kjør

```powershell
npm run client
```

Forvent `input_required: original request has ended`. Skriv `brief` når
du blir bedt om det. Matrisen `complete:` content inneholder `brief note about MCP`.
Gjenta med `decline` eller `cancel`; forvent et feilresultat uten note.

For HTTP lar du denne serveren kjøre:

```powershell
npm start -- --http
```

I en annen terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Samhandlingen er den samme. Stopp serveren med Ctrl+C.

## Kontroller

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Forvent fem beståtte tester og `preview_note` verktøyet. Testene starter og stopper
sine egne servere. Inspector kontrollerer oppdagelse; SDK-klienttestene dekker
hele rundturen. Se [API-kilder og dokumentasjon](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->