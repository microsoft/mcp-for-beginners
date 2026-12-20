# Lokálna autentifikácia pomocou bearer tokenu

Táto lekcia je určená pre [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server chránený prístupovým tokenom typu bearer.

## Čo sa naučíte

Odošlite požiadavku s výukovým tokenom a sledujte, ako je neplatný token odmietnutý.

## Predpoklady

Použite Node.js 26.14.0 LTS. Toto je lokálne výukové poverenie, nie autorizačný server OAuth
ani návrh autentifikácie pre produkčné prostredie. Vzdialené nasadenia
vyžadujú HTTPS a autorizačný tok špecifikácie.
Prejdite si [lekciu o autentifikácii](../../../README.md) ako prvú.

## Nastavenie a spustenie

V tomto adresári nainštalujte závislosti a zostavte ukážku:

```sh
npm ci
npm run build
```

V prostredí PowerShell vygenerujte náhodný výukový token a spustite server:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Zobrazený token si skopírujte do súkromia; neukladajte ho do repozitára ani nezdieľajte výstup terminálu.
V druhom termináli PowerShell v tomto adresári nastavte
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` a spustite
`npm run client`.
Klient s pripnutou verziou nájde server a zavolá `get-current-time`.
Výstup obsahuje zoznam nástrojov a aktuálny čas UTC; čas sa mení.
Server počúva iba na `127.0.0.1:8000`, kontroluje hlavičky Host a Origin a overuje
bearer poverenie pri každej požiadavke. Nevytvára reláciu MCP.

Zmeňte hodnotu prostredia klienta a overte `401 Unauthorized`Chýbajúce
poverenia aj poverenia bez predpony `Bearer` sú tiež odmietnuté.

## Pojmy

Bearer token udeľuje prístup každému, kto ho predloží. Uchovávajte ho v súkromí.
Táto ukážka porovnáva lokálny token; nevydáva ani neoveruje tokeny OAuth.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server stále beží, či oba
terminály používajú rovnaký token a či port 8000 nepoužíva iný proces.

## Overte si, čo ste sa naučili

Je výukový token produkčnou implementáciou OAuth? Nie. Tento príklad
používa lokálne bearer poverenie a neimplementuje autorizačný server.

## Zhrnutie

Klient pri každej požiadavke odošle serveru lokálny výukový token.

## Čo ďalej

Pokračujte [riešením autentifikácie](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->