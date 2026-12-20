# Zadatak za aplikaciju kamen-škare-papir

Ova lekcija obrađuje [MCP specifikaciju 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovo je početni predložak za stdio, a ne skup datoteka koje treba kopirati u neki drugi projekt.

## Što ćete naučiti

Proširite prikaz rezultata alata u aplikaciji MCP App.

## Preduvjeti

Pregledajte [lekciju MCP Apps](../../README.md) i upotrijebite Node.js 26.14.0 LTS
uz potpuni klon repozitorija.

## Izgradnja i pokretanje

Iz ovog direktorija:

```sh
cd my-app
npm ci
npm run build
```

Iz `my-app`, konfigurirajte moderni host s podrškom za MCP Apps da biste pokrenuli poslužitelj
s `node --import tsx main.ts`, ili upotrijebite Inspector da biste ga pokrenuli i pozvali:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

Rezultat prikazuje pobjedu, poraz ili neriješen ishod; odabir poslužitelja nasumičan je.
Domaćin ili Inspector pokreće poslužitelj putem standardnog ulaza i izlaza
(stdio), stoga nemojte pokretati zaseban `npm start` za tu vezu.

## Proširite aplikaciju

Alat `play-rps` povezuje se s priloženim `ui://get-time/mcp-app.html` resursom.
Proširite prikaz rezultata u `src/mcp-app.ts`, a zatim ponovno izgradite.
[cjelovit HTTP primjer](../../code/typescript/README.md) za povezivanje s
uključenim hostom preglednika umjesto konfiguriranja desktopnog stdio hosta.

## Rješavanje problema

Ako se resurs korisničkog sučelja ne može učitati, ponovno ga izgradite iz `my-app` da biste generirali njegov HTML.
Ako se Inspector ne može instalirati iz vašeg registra, pogledajte
[alternativu izgradnje iz izvornog koda](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Provjerite svoje razumijevanje

Sadrži li ovaj početni predložak za stdio host za preglednik? Ne. Upotrijebite povezani HTTP
primjer i njegov host za testiranje u pregledniku.

## Sažetak

Domaćin prikazuje resurs aplikacije povezan s `play-rps` alatom.

## Što slijedi

Usporedite svoje promjene s [potpunim HTTP primjerom](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->