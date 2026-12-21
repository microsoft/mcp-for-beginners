# Laboratorij za avtentikacijo Enterprise: rešitev v TypeScriptu

> Ta lekcija temelji na [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta prenos izvede osnovno pogodbo laboratorija znotraj procesa, z istimi lokalnimi izdajatelji,
ciljnimi občinstvi in ID-ji odjemalcev kot [rešitev v Pythonu](../python/README.md). Ne
potrebuje MCP SDK, saj obravnava izdajanje in preverjanje žetonov, ne pa prenosa MCP.
Ob vsakem zagonu ustvari ključe za podpisovanje, zato v repozitoriju ni
ključev.

## Predpogoji

- Node.js 26.14.0
- Brez virov v oblaku, računov ali dostopa do omrežja

## Zagon

V tej mapi zaženite:

```powershell
npm ci
npm run build
npm test
```

Pričakujte `tests 13`, `pass 13`, in `fail 0`. Če želite izpisati povzetek posameznega scenarija
brez žetonov, zaženite `npm start`.

## Kaj dokazujejo testi

Vsak test se konča z revizijo v `src/audit.ts`, ki preveri vsak žeton
ki je bil izdan ali sprejet, in se prekine, če je kateri koli potek razširil dostop. Potek, ki se mora
ustaviti, prav tako ne vrne odgovora z žetonom ali rezultata orodja.

| Merilo | Test |
| --- | --- |
| Tri različna ciljna občinstva v izmenjavi ID-JAG; strežnik MCP zavrne ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Žeton s poverilnicami odjemalca nima uporabniškega subjekta in ne more klicati orodja, pooblaščenega za uporabnika | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Žeton z napačnim ciljnim občinstvom je zavrnjen, medtem ko je kontrolni žeton s pravilnim ciljnim občinstvom sprejet | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Prehod na delegiranje uporabnika, kadar EMA ni oglaševan | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Čista napaka, kadar je EMA obvezen ali ni na voljo nadomestne možnosti | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Napaka po RFC 9207 `iss` neujemanje ustavi odjemalca, še preden zahteva kateri koli žeton | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Zavrnitev žetona za osvežitev sproži ponovno avtorizacijo z enakimi obsegi | `handles a declined refresh token by re-authorizing with the same scopes` |
| Brez `offline_access` zahteve, kadar ga AS ne navede | `doesn't ask for offline_access when the AS doesn't list it` |
| Osvežitev nikoli ne doda obsegov | `never lets a refresh add scopes` |
| URL-ji metapodatkov s potjo v vrstnem redu SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| Poverilnice so vezane na izdajatelja | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegiranje uporabnika s PKCE, `resource`, in postopno zvišanje ravni dostopa | `user delegation steps up to notes:write and acts for Alice` |

Če odstranite `iss` primerjavo iz `checkAuthorizationResponse` v
`src/client.ts`, testa RFC 9207 ne bosta uspešna.

## Česa ta prenos ne ponavlja

Laboratorij v Pythonu obravnava tudi naslednje, ta prenos pa ne:

- Ponudniki avtentikacije MCP Python SDK glede na testne primere
- Registracijo CIMD in DCR po premiku strežnika ter DCR `application_type`
- Tabele kršitev zahtevkov ID-JAG in pravilnika skupin IdP
- Test, ki pošlje neujemajoče se `Mcp-Method` ali `Mcp-Name` glave. Strežnik virov jih preveri, vendar noben test v tem prenosu ne pošlje neujemajočih se vrednosti.
  V tem prenosu strežnik virov preverja glave, vendar noben test ne pošlje neujemajočih se vrednosti.
- Preverjanja skladnosti prepisa in datoteke README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->