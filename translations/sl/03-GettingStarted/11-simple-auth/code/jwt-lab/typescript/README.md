# Spoznajte podpisane zahtevke JWT v TypeScriptu

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ta lokalna vaja podpiše in preveri žeton JSON Web Token (JWT) z uporabo vnaprej določene
učne skrivnosti. Ne zažene strežnika MCP in ne implementira OAuth. Ne uporabljajte
skrivnosti ali ustvarjenih žetonov za resnično preverjanje pristnosti.

## Kaj se boste naučili

Podpisati žeton JWT in pregledati zahtevke, ki jih vrne preverjanje.

## Predpogoji

Uporabite Node.js 26.14.0 LTS in najprej preglejte
[lekcijo o preverjanju pristnosti](../../../README.md) najprej. V tem imeniku
namestite zaklenjene odvisnosti:

```sh
npm ci
```

## Zaženite kodo

```sh
npm run build
```

```sh
npm start
```

Izhodni podatki vsebujejo ustvarjeni žeton in dekodirane trditve. Časa izdaje in poteka veljavnosti se
razlikujeta. Če preverjanje ne uspe, preverite napako, ki jo izpiše program; ne
delite resničnih poverilnic ali žetonov, ko prosite za pomoč.

## Pojmi

Žeton JWT vsebuje trditve, kot sta zadeva in datum poteka. Njegov podpis pomaga zaznati
spremembe teh trditev; podpis žetona ne omogoča prijave OAuth.

## Preverite svoje razumevanje

Ali bi morali za resnično preverjanje pristnosti uporabiti vnaprej določeno skrivnost iz te vaje? Ne. To je
samo učna vrednost.

## Povzetek

Primer podpiše in preveri učni žeton z uporabo skupne skrivnosti.

## Kaj sledi

Raziščite [lokalno rešitev za avtorizacijo JWT](../../../solution/typescript/README.md),
ki uporablja ustvarjeno skrivnost in preverja obseg pooblastil.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->