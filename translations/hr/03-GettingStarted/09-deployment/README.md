# Postavljanje MCP poslužitelja

Ova lekcija odnosi se na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja. **Procijenjeno trajanje:** 60–120 minuta, ne uključujući postavljanje
i dodjelu resursa. **Preduvjet:** [Testiranje](../08-testing/README.md) i
sigurnosna faza opisana u [putu učenja](../README.md#your-learning-path).

**Putovanje:** [Prethodno: Testiranje](../08-testing/README.md) |
[Sljedeće: Praktična implementacija](../../04-PracticalImplementation/README.md).

Zapakirajte aktualni MCP poslužitelj prije odabira platforme za hosting. Sam paket
nadogradnja nije dovoljna: implementirani klijenti moraju koristiti suvremeno otkrivanje i
slati metapodatke zahtjeva i HTTP zaglavlja za usmjeravanje pri svakom pozivu.

## Ciljevi učenja

- Odaberite između lokalnog podprocesa i mrežne usluge.
- Zapakirajte aktualni poslužitelj pohranjen u repozitoriju u spremnik.
- Utvrdite koje su kontrole autorizacije i mreže potrebne prije implementacije u oblaku.

## Lokalni podprocesi

stdio domaćin sam pokreće poslužitelj. Izradite
[poslužitelj najprije u TypeScriptu](../01-first-server/solution/typescript/README.md)
pomoću Node.js 26.14.0 LTS:
Pokrenite ove naredbe iz `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Konfigurirajte host da pokrene `node` s apsolutnom putanjom do `build/index.js`.
Upotrijebite host koji podržava `2026-07-28`; prilagođeni klijenti moraju se vezati uz tu reviziju.
Nemojte ispisivati dijagnostičke poruke pri pokretanju na stdout.

## Lokalni HTTP spremnici

Upotrijebite u repozitorij pohranjeni [Java kalkulator](../samples/java/calculator/README.md),
koji implementira moderni MCP, a ne nepovezani naslijeđeni poslužitelj za vremenske uvjete.
Njegov Dockerfile temelji se na Javi 25 i Mavenu 3.9.16.

Iz `03-GettingStarted/samples/java/calculator`, pokrenite:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Nadjačavanje adrese omogućuje usluzi primanje prometa **unutar spremnika**.
Priključak hosta ostaje dostupan samo preko loopbacka. Nemojte promijeniti vezivanje priključka hosta u
`0.0.0.0` niti ga izložiti internetu: ovaj lokalni kalkulator nije
autentificirana udaljena usluga.

Connect Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Moderni Streamable HTTP koristi samostalne POST zahtjeve, a ne `/sse`,
`initialize`, ID-jeve sesije ili zaseban GET tok obavijesti. SDK
postavlja `MCP-Protocol-Version`, `Mcp-Method`, a za imenovane operacije,
`Mcp-Name`, u skladu s tijelom JSON-RPC-a.

## Implementacija u oblaku

Usluge kontejnera, Kubernetes i prikladne platforme bez poslužitelja mogu pokretati
isti protokol. Prije izlaganja ovog lokalnog primjera implementirajte i provjerite:

1. HTTPS i autorizacija u skladu s
   [trenutačnim zahtjevima za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Točna pravila za pouzdane vrijednosti Host i Origin za krajnju točku u produkciji.
1. Pohrana tajni, provjera publike tokena i autorizacija pri svakoj operaciji.
1. Ograničenja zahtjeva, otkazivanje, vremenska ograničenja, provjere ispravnosti te zapisivanje u stderr ili telemetriju.
1. Zajednička trajna pohrana za izričite ručke aplikacije kada je to potrebno, uz
   vezivanje uz pozivatelja, rok valjanosti i autorizaciju za svaku operaciju.

Nemojte koristiti sesije protokola kao identitet ili za autorizaciju. Konfigurirajte
klijenta za implementirani `/mcp` krajnju točku i provjerite otkrivanje, svaki izloženi
alat, odbijanje zaglavlja za usmjeravanje i pogrešku za nepodržanu verziju `-32022`.

**Ograničenja provjere:** lokalni testovi Java protokola izvode se bez resursa u oblaku.
Izrada Docker slike, uspostava platforme, javni ulazni promet i aktivna autorizacija u oblaku
i dalje se moraju provjeriti u vašem okruženju.
Ova vježba ne uključuje implementaciju u oblak ni stvaranje resursa koji se naplaćuju.

## Rješavanje problema

Ako se lokalni kontejner ne može pokrenuti, provjerite Dockerov izlaz i je li port
8080 već zauzet. Ako se Inspector ne može povezati, provjerite je li kontejner
pokrenut i je li port glavnog računala vezan uz loopback sučelje.

## Provjerite svoje razumijevanje

1. Zašto primjer kontejnera povezuje port glavnog računala s `127.0.0.1`?
2. Je li sesija protokola MCP mehanizam za autentifikaciju?

Vezivanje na loopback sučelje ograničava pristup s drugih hostova. Protokolne sesije nisu
mehanizam za autentifikaciju; umjesto toga primijenite autorizaciju na svaku operaciju.

## Sažetak

Pokrenite lokalne poslužitelje uz ograničenu izloženost i provjerite transportne i autorizacijske
kontrole prije postavljanja poslužitelja za udaljeni pristup.

## Dodatni resursi

- [Pregled Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Zahtjevi za MCP transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Najbolje sigurnosne prakse za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Što slijedi

Prijeđite na [praktičnu implementaciju](../../04-PracticalImplementation/README.md).
Za dodatno produbljivanje znanja istražite [napredne teme o poslužiteljima](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->