# Lokálna autentifikácia pomocou bearer tokenu

Táto lekcia sa zameriava na [špecifikáciu MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Spustite lokálny server chránený bearer poverením.

## Čo sa naučíte

Poslať výukový token s požiadavkou a zistiť, že neplatný token je odmietnutý.

## Predpoklady

Používajte Node.js 26.14.0 LTS. Ide o lokálne výukové poverenie, nie o server OAuth
autorizácie ani o návrh autentifikácie pre produkčné prostredie. Vzdialené nasadenia
vyžadujú HTTPS a autorizačný tok špecifikácie.
Pozrite si [lekciu o autentifikácii](../../../README.md) ako prvú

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

Skopírujte zobrazený token na bezpečné miesto; nezaraďujte ho do commitu ani nezdieľajte výstup terminálu.
V druhom termináli PowerShell v tomto adresári nastavte
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` a spustite
`npm run client`.
Pripnutý klient vyhľadá server a zavolá `get-current-time`.
Výstup uvádza tento nástroj a obsahuje aktuálny čas UTC; čas sa mení.
Server počúva iba na `127.0.0.1:8000`, kontroluje Host a Origin a overuje
bearer poverenie pri každej požiadavke. Nevytvára reláciu MCP.

Zmeňte hodnotu premennej prostredia klienta a overte `401 Unauthorized`. Chýbajúce
poverenia a poverenia bez `Bearer` predpony sú tiež odmietnuté.

## Pojmy

Bearer poverenie udeľuje prístup každému, kto ho predloží. Uchovávajte ho v tajnosti.
Táto ukážka porovnáva lokálny token; nevydáva ani neoveruje tokeny OAuth.

## Riešenie problémov

Ak sa klient nedokáže pripojiť, skontrolujte, či server stále beží, či oba
terminály používajú rovnaký token a či port 8000 nepoužíva iný proces.

## Overte si porozumenie

Je výukový token produkčnou implementáciou OAuth? Nie. Tento príklad
používa lokálne bearer poverenie a neimplementuje autorizačný server.

## Zhrnutie

Klient pri každej požiadavke posiela serveru lokálny výukový token.

## Čo ďalej

Pokračujte [riešením autentifikácie](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->