# Naučite o potpisanim JWT tvrdnjama u TypeScriptu

Ova je lekcija namijenjena specifikaciji [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ova lokalna vježba potpisuje i provjerava JSON Web Token (JWT) pomoću fiksne
tajne za učenje. Ne pokreće MCP poslužitelj niti implementira OAuth. Nemojte upotrebljavati
tajnu ni generirane tokene za stvarnu autentifikaciju.

## Što ćete naučiti

Potpisati JWT i pregledati tvrdnje vraćene provjerom.

## Preduvjeti

Upotrijebite Node.js 26.14.0 LTS i prvo proučite lekciju o
[autentifikaciji](../../../README.md) . Iz ovog direktorija
instalirajte zaključane ovisnosti:

```sh
npm ci
```

## Pokretanje koda

```sh
npm run build
```

```sh
npm start
```

Izlaz sadrži generirani token i dekodirane tvrdnje. Vremena izdavanja i isteka
razlikuju se. Ako provjera ne uspije, pogledajte pogrešku koju program ispisuje; nemojte
dijeliti stvarne vjerodajnice ni tokene kad tražite pomoć.

## Pojmovi

JWT prenosi tvrdnje, kao što su subjekt i vrijeme isteka. Njegov potpis pomaže otkriti
promjene tih tvrdnji; potpisivanje tokena ne implementira prijavu putem OAuth-a.

## Provjerite svoje razumijevanje

Trebate li upotrijebiti fiksnu tajnu iz ove vježbe za stvarnu autentifikaciju? Ne. Ona je
samo vrijednost za učenje.

## Sažetak

Primjer potpisuje i provjerava token za učenje pomoću zajedničke tajne.

## Što dalje

Istražite [lokalno rješenje za autorizaciju JWT-om](../../../solution/typescript/README.md),
koje upotrebljava generiranu tajnu i provjerava opseg autorizacije.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->