# Autorizácia JWT na lokálnom serveri

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server, ktorý overuje podpísaný výukový token a jeho rozsah oprávnení.

## Čo sa naučíte

Vygenerujete token, zavoláte chránený nástroj a preskúmate odmietnutie nevyhovujúceho rozsahu oprávnení.

## Predpoklady

Použite Node.js 26.14.0 LTS. Toto lokálne cvičenie s HS256 učí overovanie tokenov a
kontrolu rozsahu oprávnení, nie produkčný OAuth. Nevystavujte ho verejne ani opätovne nepoužívajte jeho
výukové tokeny.
Najprv si prečítajte [lekciu o autentifikácii](../../README.md) .

## Nastavenie a spustenie

V tomto adresári nainštalujte závislosti a vytvorte zostavenie:

```sh
npm ci
npm run build
```

Vygenerujte podpisové tajomstvo v PowerShelli a potom krátkodobý token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generátor uloží token do ignorovaného `.env.token` súboru bez
toho, aby ho vypísal alebo zmenil `.env`. Vygenerovaním ďalšieho tokenu sa nahradí `.env.token`.
Token nezdieľajte ani súbor nezaraďujte do systému správy verzií. Prístup k súboru obmedzte pomocou
oprávnení svojho operačného systému. Platnosť tokenu vyprší po jednej hodine.
V systémoch POSIX generátor pred zápisom nastaví oprávnenia iba pre vlastníka,
a to aj pri nahrádzaní existujúceho súboru. V systéme Windows nakonfigurujte ACL súboru
sami; bity režimu POSIX neposkytujú ochranu pomocou ACL systému Windows.
V druhom termináli v tomto adresári spustite `npm run client`. Klient načíta
tento token a nastaví `2026-07-28`;
server pri každej požiadavke overuje HS256, čas vypršania platnosti, vydavateľa, príjemcu, používateľa a `User.Read` rozsah oprávnení
pri každej požiadavke. Pri reštartovaní servera nastavte rovnaký `JWT_SECRET` .

Server sa viaže na `127.0.0.1:8000/mcp`, odmieta nedôveryhodné hodnoty hlavičky Host/a hlavičky Origin
a neudržiava prenosy relácií. `process-files` dostáva svoj zoznam súborov
výslovne, namiesto toho, aby uchovával skrytý stav jednotlivých relácií. Klient
uvádza `Files processed: 3`: príklad počíta zadané názvy; tieto súbory
nečíta. V `src/server.ts`zmeňte požadovaný rozsah oprávnení z `User.Read`
na `User.Write`, znova vytvorte zostavenie a reštartujte, aby ste pozorovali `403`. Po dokončení obnovte pôvodný
rozsah oprávnení a znova vytvorte zostavenie.

## Pojmy

Webový token JSON (JWT) obsahuje tvrdenia, ako sú jeho vydavateľ a príjemca.
HS256 podpisuje token pomocou zdieľaného tajomstva; rozsah oprávnení označuje povolenie.
Toto lokálne cvičenie nie je autorizačný server OAuth.

## Riešenie problémov

Ak klient alebo skript na kontrolu tokenu zobrazí `Run npm run generate first`,
spustite `npm run generate` v tomto adresári, čím vytvoríte `.env.token`, a potom to skúste znova.

Ak klient dostane `401`, vygenerujte nový token s rovnakým `JWT_SECRET`
aký používa spustený server. Ak je pripojenie odmietnuté, skontrolujte, či server
beží.

## Spustenie regresných testov

Spustite `npm test` v tomto adresári; vykonajú sa regresné testy generovania tokenov a súboru s tokenom
. Zdieľaná testovacia sada JavaScriptu spúšťa aj tieto testy.
Test oprávnení POSIX sa v systéme Windows preskočí a neoveruje ACL systému Windows.

## Overte si, čo ste sa naučili

Poskytuje samotný platný podpis prístup? Nie. Tento server kontroluje aj
tvrdenia tokenu a požadovaný rozsah oprávnení.

## Zhrnutie

Server kontroluje podpis tokenu, jeho tvrdenia a požadovaný rozsah oprávnení.

## Čo ďalej

Pokračujte na [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->