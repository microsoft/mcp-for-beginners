# Miestna autorizácia JWT

Táto lekcia vychádza z [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server, ktorý overuje podpísaný výukový token a jeho rozsah.

## Čo sa naučíte

Vygenerujte token, zavolajte chránený nástroj a preskúmajte odmietnutý rozsah.

## Predpoklady

Používajte Node.js 26.14.0 LTS. Toto miestne cvičenie s HS256 učí overovanie tokenov a
kontrolu rozsahu, nie produkčné OAuth. Nevystavujte ho verejne ani opakovane nepoužívajte jeho
výukové tokeny.
Preštudujte si [lekciu o autentifikácii](../../README.md) najprv.

## Nastavenie a spustenie

Z tohto adresára nainštalujte závislosti a zostavte projekt:

```sh
npm ci
npm run build
```

Vygenerujte podpisový tajný kľúč v PowerShelli a potom krátkodobý token:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

Generátor ukladá token do ignorovaného `.env.token` súboru bez
jeho vypísania alebo zmeny `.env`. Vygenerovaním ďalšieho tokenu sa nahradí `.env.token`.
Nezdieľajte token ani nezaraďujte súbor do systému správy verzií. Obmedzte prístup k súboru pomocou
oprávnení vášho operačného systému. Platnosť tokenu uplynie po jednej hodine.
V systémoch POSIX generátor pred zápisom nastaví oprávnenia iba pre vlastníka,
a to aj pri nahrádzaní existujúceho súboru. V systéme Windows nakonfigurujte zoznam riadenia prístupu (ACL) súboru
sami; bitové masky režimu POSIX neposkytujú ochranu pomocou ACL systému Windows.
V druhom termináli v tomto adresári spustite `npm run client`. Klient číta
tento token a pripne `2026-07-28`;
server overuje HS256, expiráciu, vydavateľa, cieľovú skupinu, používateľa a `User.Read` rozsah
pri každej požiadavke. Pri reštartovaní servera nastavte rovnaký `JWT_SECRET` .

Server sa naviaže na `127.0.0.1:8000/mcp`a odmieta nedôveryhodné hodnoty hlavičky Host/a hodnoty Origin,
a neudržiava prenosy relácií. `process-files` dostáva svoj súbor
explicitne, namiesto uchovávania skrytého stavu jednotlivých relácií. Klient
uvádza `Files processed: 3`: príklad počíta dodané názvy; tieto súbory
nečíta. V `src/server.ts`zmeňte požadovaný rozsah z `User.Read`
na `User.Write`, znovu zostavte a reštartujte, aby ste to pozorovali `403`. Obnovte pôvodný
rozsah a po dokončení znovu zostavte projekt.

## Pojmy

Webový token JSON (JWT) obsahuje deklarácie, ako sú vydavateľ a cieľová skupina.
HS256 podpisuje token pomocou zdieľaného tajného kľúča; rozsah označuje oprávnenie.
Toto miestne cvičenie nie je autorizačný server OAuth.

## Riešenie problémov

Ak klient alebo skript na kontrolu tokenu vypíše `Run npm run generate first`,
, spustite `npm run generate` z tohto adresára, aby ste vytvorili `.env.token`, a skúste to znova.

Ak klient dostane `401`, vygenerujte nový token s rovnakým `JWT_SECRET`
používaným spusteným serverom. Ak je spojenie
odmietnuté, skontrolujte, či server beží.

## Spustenie regresných testov

Spustite `npm test` z tohto adresára na vykonanie regresných testov generovania tokenov a súborov tokenov
. Zdieľaná validačná sada JavaScriptu spúšťa aj tieto testy.
Test oprávnení POSIX sa v systéme Windows preskočí a neoveruje ACL systému Windows.

## Overte si, či ste porozumeli

Stačí na udelenie prístupu platný podpis? Nie. Tento server kontroluje aj
deklarácie tokenu a požadovaný rozsah.

## Zhrnutie

Server kontroluje podpis tokenu, jeho deklarácie a požadovaný rozsah.

## Čo ďalej

Pokračujte na [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->