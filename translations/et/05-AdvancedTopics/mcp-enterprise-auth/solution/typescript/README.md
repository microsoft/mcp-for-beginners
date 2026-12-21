# Ettevõtte autentimise labor: TypeScripti lahendus

> See õppetund käsitleb [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See port käitab labori põhilepingut protsessi sees, kasutades samu kohalikke väljastajaid,
audientsse ja kliendi ID-sid nagu [Pythoni lahendus](../python/README.md). See
ei vaja MCP SDK-d, sest käsitleb tokenite väljastamist ja kontrollimist, mitte
MCP transporti. Iga käituskord loob allkirjastamisvõtmed, seega hoidlas pole
võtmeid.

## Eeltingimused

- Node.js 26.14.0
- Pilveressursse, kontosid ega võrguühendust pole vaja

## Käivitamine

Käivita selles kaustas:

```powershell
npm ci
npm run build
npm test
```

Eeldatavad väljundid on `tests 13`, `pass 13`ja `fail 0`. Iga stsenaariumi
tokenivaba kokkuvõtte kuvamiseks käivita `npm start`.

## Mida testid tõestavad

Iga test lõpeb auditiga asukohas `src/audit.ts`, mis kontrollib iga väljastatud või aktsepteeritud tokenit
ja viskab vea, kui mõni voog laiendas juurdepääsu. Voog, mis peab
peatuma, ei anna samuti tokenivastust ega tööriista tulemust.

| Kriteerium | Test |
| --- | --- |
| ID-JAG-vahetuses kasutatakse kolme erinevat audientsi ja MCP-server lükkab ID-JAG-i tagasi | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Kliendi mandaatidega väljastatud tokenil pole kasutaja subjekti ning sellega ei saa kutsuda kasutajale delegeeritud tööriista | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Vale audientsiga token lükatakse tagasi, samas kui õigesti audientsitud kontrolltoken aktsepteeritakse | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Varuvariandina minnakse üle kasutajale delegeerimisele, kui EMA-d pole reklaamitud | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Tegemist on puhta veaga, kui EMA on nõutav või varuvarianti pole | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| RFC 9207 `iss` mittevastavus peatab kliendi enne mis tahes tokenipäringut | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Keeldutud värskendustokeni korral toimub sama ulatusega uuesti autoriseerimine | `handles a declined refresh token by re-authorizing with the same scopes` |
| Ühtegi `offline_access` päringut ei tehta, kui AS seda ei loetle | `doesn't ask for offline_access when the AS doesn't list it` |
| Värskendamine ei lisa kunagi ulatusi | `never lets a refresh add scopes` |
| Teega metaandmete URL-id SEP-2351 järjekorras | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Mandaadid seotakse väljastajaga | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Kasutajale delegeerimine PKCE-ga, `resource`, ja astmeline autentimine | `user delegation steps up to notes:write and acts for Alice` |

Kui eemaldad `iss` võrdluse `checkAuthorizationResponse` asukohast
`src/client.ts`, siis kaks RFC 9207 testi nurjuvad.

## Mida see port ei korda

Pythoni labor katab ka järgmised teemad, mida see port ei käsitle:

- MCP Pythoni SDK autentimise pakkujad fikstuuride vastu
- CIMD ja DCR registreerimine pärast serveri teisaldamist ning DCR `application_type`
- ID-JAG-i väidete rikkumiste ja IdP grupipoliitika tabelid
- Test, mis saadab mittevastavad `Mcp-Method` või `Mcp-Name` päised. Ressursiserver kontrollib neid, kuid ükski selle pordi test ei saada mittevastavust.
  Ressursiserver kontrollib neid, kuid ükski selle pordi test ei saada mittevastavust.
- Vestluse transkripti ja README kooskõlakontrollid

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->