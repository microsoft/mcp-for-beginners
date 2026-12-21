# Provjere protokola za JavaScript i TypeScript

Ova je lekcija namijenjena [Specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## Što ćete naučiti

Koristite ovaj neobavezni priručnik za srednju razinu uz lekciju
[Testiranje i otklanjanje pogrešaka](../../08-testing/README.md).
Uključeno je u procjenu trajanja te lekcije od 45 do 90 minuta, bez vremena za postavljanje.
Pokrenut ćete ogledne testove, a zatim provjeriti odgovaraju li poslužitelji ispravno
stvarnom MCP klijentu.

## Preduvjeti

Dovršite lekciju [Prvi TypeScript poslužitelj](../../01-first-server/solution/typescript/README.md).
Za ponavljanje gradiva o alatima, resursima i upitima pogledajte
[Osnovni koncepti](../../../01-CoreConcepts/README.md).
Koristite Node.js 26.14.0 LTS i npm. Naredbe u nastavku koriste Bash ((Git Bash u
Windowsu) iz korijena repozitorija. Prije rada s primjerima autentifikacije pročitajte [Modul 02](../../../02-Security/README.md)
. Za testove nisu potrebni stvarni vjerodajni podaci.

## Kako provjere funkcioniraju

Svaki primjer ima vlastite ovisnosti. Zajednički pokretač uvozi SDK 2.4.0
iz primjera first-server umjesto da instalira još jednu kopiju. Node
prilagodnik je verzije 2.1.2; u primjerima koji upotrebljavaju proširenje MCP Apps fiksirana je verzija 2.0.4.

## 1. korak: instalirajte i izgradite

Prije izgradnje instalirajte točne pakete navedene u svakoj datoteci zaključavanja. Nadređeni
[MCP Apps](../../15-mcp-apps/README.md) pokretač izgrađuje `my-app` također, pa oba
najprije trebaju svoje pakete. Pokrenite ovaj blok u Bashu:

```bash
(
set -e
cd 03-GettingStarted
projects=(
01-first-server/solution/typescript
02-client/solution/typescript
03-llm-client/solution/typescript
05-stdio-server/solution/typescript
10-advanced/code/typescript
11-simple-auth/code/basic/typescript
11-simple-auth/code/jwt-lab/typescript
11-simple-auth/solution/typescript
15-mcp-apps/assignment/typescript/my-app
15-mcp-apps/code/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" ci
done
for project in "${projects[@]}"; do
  if [ "$project" = samples/javascript ]; then
    node --check "$project/index.js"
  else
    npm --prefix "$project" run build
  fi
done
)
```

## 2. korak: testirajte pojedinačne primjere

Pokrenite vlastite testove primjera iz korijena repozitorija:

```bash
(
set -e
cd 03-GettingStarted
projects=(
03-llm-client/solution/typescript
10-advanced/code/typescript
11-simple-auth/solution/typescript
15-mcp-apps/code/typescript/my-app
15-mcp-apps/ext-apps/examples/basic-host
samples/javascript
samples/typescript
)
for project in "${projects[@]}"; do
  npm --prefix "$project" test
done
)
```

## 3. korak: zajedno testirajte poslužitelje

Pokrenite zajednički skup testova protokola jednom, iz korijena repozitorija:

```sh
node --test 03-GettingStarted/tests/javascript/protocol.test.mjs
```

U završnom sažetku Nodeovih testova provjerite da nema neuspjelih testova. Ako pokretač prijavi
da nedostaje paket SDK-a ili `build/index.js`, provjerite koji se primjer navodi u poruci
. Prije ponovnog pokretanja 3. koraka dovršite obje petlje iz 1. koraka.

Pokretač pokreće devet poslužitelja koji koriste standardni ulaz i izlaz (stdio),
tri HTTP odredišta i testno računalo za MCP Apps. Njihovi klijenti koriste
`2026-07-28` reviziju bez povratka na stariju verziju. Otkrivaju
značajke, ispisuju i pozivaju alate te čitaju resurse, predloške i upite
kad su dostupni. Druge provjere izravno pregledavaju poruke: primjerice,
nepodržana verzija vraća `-32022` a nedostajući resurs vraća `-32602`.

Isti skup testova transpilira i izvršava stvarni samostalni
`02-client/client_example_typescript.ts`, a pokreće i izgrađeni osnovni
klijent.

HTTP provjere obuhvaćaju usmjeravanje zaglavlja, provjere lokalnih vrijednosti Host i Origin,
neuspjehe autentifikacije te provjere tokena iz lekcije
[Jednostavna autentifikacija](../../11-simple-auth/README.md):
opseg, korisnika, izdavatelja, publiku i istek valjanosti. Provjeravaju i
izostanak zaglavlja sesije protokola te potvrđuju da nema samostalnog
GET toka.
Vježba s JWT-om koristi izričito navedena imena datoteka, a ne stanje veze.
Samostalna vježba s JWT-om bavi se potpisivanjem tokena, a ne MCP poslužiteljem.

Testovi klijenta za modele simuliraju pružatelja usluge dok pokreću stvarni MCP
poslužitelj. Nisu potrebni vjerodajni podaci za oblak, implementacija ni usluge koje se naplaćuju.
Prikazivanje u pregledniku, pozivi pružatelju usluge uživo, integracije s vanjskim uređivačima i
kontejnerizacija/implementacija u oblaku zahtijevaju zasebnu provjeru.

## Inspector

Koristite Inspector 2.18.0 s `--protocol-era modern`. Ako registar vrati pogrešku 404
za ovu verziju, izgradite
[službeno izdanje](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0)
umjesto da zamijenite starijim paketom. Testovi SDK-a nisu pokretanja Inspectora.

Inspector pojednostavljuje prikazani izlaz. Zajednički testovi provjeravaju i
polja u izvornim porukama protokola.

## Provjerite razumijevanje

Znači li uspješan test klijenta za modele da je vaš pružatelj usluge uživo konfiguriran?
Ne. Odgovor modela simulira se; klijent i dalje poziva stvarni lokalni
MCP poslužitelj.

## Sažetak i sljedeći korak

Ciljani testovi provjeravaju pojedinačne primjere. Zajednički skup testova provjerava
poruke koje razmjenjuju klijenti i poslužitelji. Vratite se na lekciju
[Testiranje i otklanjanje pogrešaka](../../08-testing/README.md) kako biste isplanirali vlastiti test.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->