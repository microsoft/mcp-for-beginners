# Rust skaičiuotuvo klientas

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Šiame pavyzdyje naudojamas oficialus Rust SDK `rmcp` 3.12.1.

Paleiskite klientą, kuris paleidžia vietinį Rust skaičiuotuvo serverį.

## Ko išmoksite

Aptikti serverį ir iškviesti jo sudėties įrankį per stdio.

## Būtinosios sąlygos

Naudokite Rust 1.100.1 (2024 m. laidą). Šis klientas paleidžia
[pirmąjį Rust serverį](../../../01-first-server/solution/rust/README.md) naudodamas
`cargo run --quiet --locked`; .NET diegti nereikia.
Naudokite visą saugyklos kloną ir vykdykite komandas šiame kataloge.
Peržiūrėkite [pirmojo kliento pamoką](../../README.md).

## -1- Įdiekite priklausomybes ir sukurkite projektą

```bash
cargo build --locked
```

## -2- Paleiskite pavyzdį

```bash
cargo run --locked
```

Pačiam serverio paleisti nereikia. Klientas išvardija `add` įrankį
ir praneša `Result: 5`; serverio žurnalai taip pat rodomi stderr. Kitos aptikimo
detalės priklauso nuo serverio.

Klientas aiškiai pasirenka aptikimo režimą, o ne SDK senąjį
inicijavimo režimą. Kiekviena užklausa turi savo versiją ir kliento galimybes;
serveris atmeta nepalaikomas versijas.

## -3- Išbandykite pavyzdį

```bash
cargo test --locked
```

Greitasis patikrinimas paleidžia šį klientą, kuris aptinka tikrąjį Rust serverį, išvardija
jo įrankius ir iškviečia `add`.

## Ką išmokote

Paleisti serverį kaip antrinį procesą ir naudoti aptikimą, įrankių sąrašą bei įrankių iškvietimus
per stdio.

## Trikčių šalinimas

Jei klientas negali paleisti serverio, patikrinkite, ar Rust ir Cargo pasiekiami
ir ar susietas pirmojo serverio sprendimas yra jūsų saugyklos klone.

## Pasitikrinkite žinias

Ar serverį paleidžiate atskirai? Ne. Klientas paleidžia jį kaip antrinį
procesą.

## Santrauka

Klientas paleidžia Rust serverį ir iškviečia jo sudėties įrankį.

## Kas toliau

Tęskite [LLM kliento pamoką](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->