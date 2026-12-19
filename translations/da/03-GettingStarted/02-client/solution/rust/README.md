# Rust-klient til lommeregner

Denne lektion er baseret på [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Dette eksempel bruger det officielle Rust-SDK `rmcp` 3.12.1.

Kør en klient, der starter en lokal Rust-server til lommeregneren.

## Det lærer du

Find serveren, og kald dens additionsværktøj via stdio.

## Forudsætninger

Brug Rust 1.100.1 (edition 2024). Denne klient starter den
[første Rust-server](../../../01-first-server/solution/rust/README.md) med
`cargo run --quiet --locked`; .NET behøver ikke at være installeret.
Brug en komplet klon af repository'et, og kør kommandoerne fra denne mappe.
Gennemgå [den første klientlektion](../../README.md).

## -1- Installér afhængighederne, og byg projektet

```bash
cargo build --locked
```

## -2- Kør eksemplet

```bash
cargo run --locked
```

Du behøver ikke selv at starte serveren. Klienten viser `add` værktøjet
og rapporterer `Result: 5`; serverlogge vises også på stderr. Andre oplysninger om registrering
afhænger af serveren.

Klienten vælger udtrykkeligt registreringstilstanden i stedet for SDK'ets ældre
initialiseringstilstand. Hver anmodning indeholder sin version og klientfunktioner;
serveren afviser versioner, der ikke understøttes.

## -3- Test eksemplet

```bash
cargo test --locked
```

Smoke-testen starter denne klient, som finder den rigtige Rust-server og viser
dens værktøjer og kalder `add`.

## Det har du lært

Start en server som underproces, og brug registrering, værktøjsvisning og værktøjskald
via stdio.

## Fejlfinding

Hvis klienten ikke kan starte serveren, skal du kontrollere, at Rust og Cargo er tilgængelige
og at løsningen til den linkede første server findes i din klon af repository'et.

## Test din forståelse

Starter du serveren separat? Nej. Klienten starter den som en underordnet
proces.

## Opsummering

Klienten starter en Rust-server og kalder dens additionsværktøj.

## Hvad er det næste?

Fortsæt med [lektionen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->