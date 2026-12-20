# Rust: prvi poslužitelj

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ovaj primjer koristi službeni Rust SDK `rmcp` 3.12.1.

Pokrenite lokalni Rust poslužitelj koji izlaže alat za zbrajanje.

## Što ćete naučiti

Pokrenite poslužitelj putem stdio i pregledajte njegov alat.

## Preduvjeti

Koristite Rust 1.100.1 (izdanje 2024.); pogledajte [rustup](https://rustup.rs/). Inspector
naredbe također zahtijevaju [Node.js](https://nodejs.org/).
Pokrenite naredbe u nastavku iz ovog direktorija.
Pregledajte [lekciju o prvom poslužitelju](../../README.md).

## -1- Instalirajte ovisnosti i izgradite projekt

```bash
cargo build --locked
```

## -2- Pokrenite primjer

```bash
cargo run --locked
```

Poslužitelj koristi prijenos stdio i čeka klijenta na stdin. Cargo može
ispisati informacije o izgradnji. Pritisnite `Ctrl+C` za zaustavljanje.

## -3- Testirajte primjer

Pokrenite testove za aritmetiku, službeni SDK klijent i sirovi protokol:

```bash
cargo test --locked
```

Klijent koristi `server/discover`, zatim šalje verziju i mogućnosti u sklopu svakog
zahtjeva `_meta`. Nije potreban inicijalizacijski handshake. Testovi također provjeravaju
`resultType`, savjete za predmemoriranje popisa i odbijanje nepodržane verzije protokola.

### Pripremite MCP Inspector 2.18.0

Naredbe u nastavku koriste CLI izgrađen iz
[službenog izvornog koda Inspectora 2.18.0](https://github.com/modelcontextprotocol/inspector/tree/2.18.0).
Ako odgovarajući npm paket nije dostupan u vašem registru, izgradite ga iz izvornog koda.
U zasebnom direktoriju za alate pokrenite:

```bash
set -e
git clone --branch 2.18.0 --depth 1 https://github.com/modelcontextprotocol/inspector.git
cd inspector
test "$(git rev-parse HEAD)" = "20660ba5501e9a2637f46301782fdb4c595cad7e"
cross_spawn="https://codeload.github.com/moxystudio/node-cross-spawn/tar.gz/f408280b07671b1c24d22c7282259016da80403a"
npm pkg set "overrides.cross-spawn=$cross_spawn" \
  overrides.shell-quote=1.8.4 overrides.minimatch=11.0.10
npm install --package-lock-only --ignore-scripts
npm ci --ignore-scripts
npm audit --audit-level=low
npm --prefix clients/cli ci --ignore-scripts
npm --prefix clients/cli run build
export INSPECTOR_CLI="$PWD/clients/cli/build/index.js"
```

U PowerShellu upotrijebite [vodič za izgradnju iz izvornog koda](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli),
zatim postavite `$env:INSPECTOR_CLI = $inspector`. Upotrijebite `$env:INSPECTOR_CLI` umjesto
u nastavku, a svaku završnu `"$INSPECTOR_CLI"` zamijenite `\` obrnutim apostrofom.
Vratite se u direktorij Rust primjera prije pokretanja naredbi Inspectora.
Inspector filtrira okruženje poslužitelja. Za lokalnu instalaciju Rust-a za sesiju, proslijedite
proslijedite `RUSTUP_HOME`, `CARGO_HOME`, `RUSTUP_TOOLCHAIN`, i
`CARGO_TARGET_DIR` izričito pomoću ponovljenih `-e KEY=VALUE` opcija prije `--`.

Inspector pokreće vlastitu kopiju poslužitelja, pa ne morate ostaviti onu
iz 2. koraka pokrenutom.

Za popis alata pokrenite:

```bash
node "$INSPECTOR_CLI" --method tools/list --protocol-era modern \
  -- cargo run --quiet --locked
```

Trebali biste vidjeti alat `add` s njegovim `a` i `b` brojčanim parametrima.

Za pozivanje alata pokrenite:

```bash
node "$INSPECTOR_CLI" --method tools/call --tool-name add --tool-arg a=1 b=2 \
  --protocol-era modern -- cargo run --quiet --locked
```

Vraćeni sadržaj alata trebao bi sadržavati `3` i pokazivati da nema pogreške alata.

Inspector prikazuje sadržaj alata, a ne cijeli sirovi omot protokola. Sirovi
testovi protokola zasebno provjeravaju `resultType: "complete"`. Opcija
`--protocol-era modern` odabire protokol temeljen na otkrivanju.

## Što ste naučili

Izložite tipizirani alat kalkulatora putem stdio i otkrijte ga pomoću
samostalnog MCP zahtjeva.

## Rješavanje problema

Ako Inspector ne može pokrenuti poslužitelj, provjerite jesu li Rust i Cargo instalirani
i je li `cargo build --locked` uspješno izvršena u ovom direktoriju.

## Provjerite jeste li razumjeli

Mora li poslužitelj iz 2. koraka i dalje raditi da bi Inspector mogao funkcionirati? Ne. Prikazane
naredbe Inspectora pokreću vlastiti poslužitelj.

## Sažetak

Inspector pokreće poslužitelj i poziva njegov alat za zbrajanje putem stdio.

## Što slijedi

Nastavite s [svojim prvim klijentom](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->