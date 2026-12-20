# Rust Streamable HTTP serveris

Ši pamoka skirta [MCP specifikacijai 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Paleiskite vietinį Rust skaičiuotuvo serverį per Streamable HTTP.

## Ko išmoksite

Pateikti ir išbandyti sudėties įrankį per HTTP.

## Būtinosios sąlygos

Naudokite oficialų Rust SDK `rmcp` ir Node.js, skirtą Inspector.
Naudokite Rust 1.100.1 (leidimą 2024).
Toliau pateiktas komandas vykdykite šiame kataloge.
Peržiūrėkite [Streamable HTTP pamoką](../../../README.md).

## -1- Įdiekite priklausomybes ir sukurkite projektą

```bash
cargo build --locked
```

## -2- Paleiskite pavyzdį

```bash
cargo run --locked
```

Serveris klausosi `http://127.0.0.1:8000` ir teikia MCP per Streamable HTTP
adresu `/mcp`. Paruoškite iš pradinio kodo sukurtą Inspector 2.18.0 CLI, kaip aprašyta
[pirmojo serverio instrukcijose](../../../../01-first-server/solution/rust/README.md#prepare-mcp-inspector-2180),
tada išbandykite jį šiuolaikinio protokolo režimu:

```bash
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/list --protocol-era modern
node "$INSPECTOR_CLI" http://127.0.0.1:8000/mcp \
  --transport http --method tools/call --tool-name add \
  --tool-arg a=2 b=4 --protocol-era modern
```

Įrankio iškvietimas grąžina tekstą `6` su `isError: false`. PowerShell aplinkoje naudokite
`$env:INSPECTOR_CLI` vietoj `"$INSPECTOR_CLI"` ir kiekvieną pabaigoje esantį
`\` pakeiskite varnele.

Tai vietinis mokomasis pavyzdys be autentifikavimo, o ne gamybinis diegimas.
Jis susieja serverį tik su grįžtamojo ryšio sąsaja ir tikrina `Host` antraštę. Naršyklės užklausos su
`Origin` antrašte atmetamos; komandinės eilutės klientai be `Origin` leidžiami.

Kiekviena užklausa turi savo protokolo kontekstą `_meta` ir standartinę
`Mcp-Method` antraštę (`Mcp-Name` įrankių iškvietimams). Serveris naudoja būsenos neturinčius
atsakymus, o ne inicijavimo užmezgimą, seansų ID ar GET įvykių srautą.

## -3- Išbandykite pavyzdį

```bash
cargo test --locked
```

Testai susieja serverį su nenaudojamu grįžtamojo ryšio prievadu ir tikrina aptikimą, sąrašų gavimą bei sudėtį
naudodami oficialų Rust klientą ir neapdorotas HTTP užklausas. Jie tikrina rezultatų tipus,
sąrašų talpyklos užuominas, nepalaikomas versijas, atmetamus naršyklių šaltinius ir pagrindinius kompiuterius
bei tai, kad nėra seanso ID ir GET galinio punkto.

## Ko išmokote

Pateikti skaičiuotuvo įrankį per būsenos neturintį Streamable HTTP su kiekvienos užklausos kontekstu.

## Trikčių šalinimas

Jei Inspector nepavyksta prisijungti, patikrinkite, ar serveris veikia 8000 prievade ir
ar prievado nenaudoja kitas procesas.

## Pasitikrinkite, ar supratote

Ar serveris, susietas su grįžtamojo ryšio sąsaja, yra gamybinis diegimas? Ne. Jis neautentifikuoja
iškvietimų siuntėjų ir yra skirtas mokymuisi vietinėje aplinkoje.

## Santrauka

Serveris per HTTP pateikia vietinį sudėties įrankį be autentifikavimo.

## Kas toliau

Tęskite su [MCP Inspector](../../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->