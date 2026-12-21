# Õpi tundma allkirjastatud JWT claime TypeScriptis

See õppetund järgib [MCP spetsifikatsiooni 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

See kohalik harjutus allkirjastab ja verifitseerib JSON Web Tokeni (JWT) kasutades fikseeritud
õppeotstarbelist saladust. See ei käivita MCP-serverit ega rakenda OAuthi. Ära kasuta
saladust ega genereeritud tokeneid päris autentimiseks.

## Mida õpid

Allkirjasta JWT ja uuri verifitseerimisel tagastatavaid claime.

## Eeltingimused

Kasuta Node.js-i versiooni 26.14.0 LTS ja vaata esmalt läbi
[autentimise õppetund](../../../README.md) esmalt. Installi sellest kataloogist
lukustatud sõltuvused:

```sh
npm ci
```

## Käivita kood

```sh
npm run build
```

```sh
npm start
```

Väljund sisaldab genereeritud tokenit ja dekodeeritud claime. Väljastamise ja aegumise
ajad varieeruvad. Kui verifitseerimine ebaõnnestub, vaata programmi väljastatud veateadet; ära
jaga abi küsides päris sisselogimisandmeid ega tokeneid.

## Mõisted

JWT sisaldab claime, näiteks subjekti ja aegumisaega. Selle allkiri aitab tuvastada
nende claimide muutmist; tokeni allkirjastamine ei rakenda OAuthi kaudu sisselogimist.

## Kontrolli oma arusaamist

Kas peaksid kasutama selle harjutuse fikseeritud saladust päris autentimiseks? Ei. See on
ainult õppeotstarbeline väärtus.

## Kokkuvõte

Näide allkirjastab ja verifitseerib õppeotstarbelise tokeni jagatud saladusega.

## Mis järgmiseks

Tutvu [kohaliku JWT autoriseerimislahendusega](../../../solution/typescript/README.md),
mis kasutab genereeritud saladust ja kontrollib autoriseerimisulatust.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->