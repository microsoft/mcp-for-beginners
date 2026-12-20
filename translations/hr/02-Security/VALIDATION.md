# Dokazi o migraciji modula 02

Zabilježeno **3. prosinca 2026. (UTC)**. Ovo izvješće obuhvaća lekcije na engleskom jeziku iz
modula 02 i `samples/cimd-dcr-auth`, a ne cijeli kurikulum.
Migracija se nadovezuje na zasebno ažuriranje ovisnosti u
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Ne spaja, ne mijenja niti zamjenjuje taj zahtjev za povlačenje promjena.

## Cilj i izvori podataka

- Protokol: [MCP `2026-07-28`][spec], najnovija službena stabilna revizija
  zabilježena na datum provjere.
- Okruženje izvođenja: Node.js **26.14.0**, npm **11.21.3**.
- Službeni TypeScript SDK: server/klijent/jezgra **2.4.0**, adapter za Node
  **2.1.2**, adapter za Express **2.0.2**.
- Inspector: **2.17.0**, izgrađen iz izvornog koda službenog izdanja na commitu
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Ugrađeni CLI-jev `--version` vraća `2.17.0`.

Primjer prati provjerene deklaracije SDK-a i ove uzvodne izvore:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([moderna tvornica za posluživanje][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registracija primitiva i izazovi opsega][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orkestracija OAuth-a i povezivanje izdavatelja][oauth]).

Ovo su reference na izvorni kod, a ne tvrdnje da je primjer tečaja kopiran
iz uzvodnog primjera. Testovi tečaja izvorni su integracijski kod.

## Rezultati izvornih naredbi

Pokrenuto iz `02-Security/samples/cimd-dcr-auth` s gore navedenim okruženjem izvođenja:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Provjera | Zabilježeni rezultat |
| --- | --- |
| Čista instalacija iz datoteke lock | Prolaz |
| Stroga izgradnja TypeScripta | Prolaz |
| Izvorni testovi | 21 uspješan, uključujući 12 izvornih testova |
| Integracija sa stvarnim CLI-jem Inspectora | 1 uspješan: popis alata, poziv oba alata |
| Ranija izvorna npm revizija | Izlazni kod 0; nisu pronađeni problemi |
| Završno osvježavanje revizije | NIJE PROVJERENO: HTTP 429; izravna TLS veza s registrom nije uspjela |

`test:inspector` zahtijeva `INSPECTOR_CLI` kako bi se naveo instalirani ili
iz izvora izgrađeni ulazni CLI program verzije 2.17.0. Pokreće tu datoteku istom izvršnom datotekom Nodea
kao i pokretač testova. Ne instalira Inspector globalno niti
upotrebljava nečije spremljene OAuth vjerodajnice.

npm artefakt Inspectora nije provjeren: konfigurirani registar
nije ponudio artefakt verzije 2.17.0 tijekom pripreme revizije. Uspješno
izvršavanje ovdje dokaz je za službenu **izgradnju iz izvornog koda,**, a ne dokaz
da `npx` to izdanje bude dostupno u svakom registru.

Završno osvježavanje sigurnosnih obavijesti u konfiguriranom registru vratilo je HTTP
`429 Too Many Requests`. Zaseban zahtjev prema `registry.npmjs.org` nije uspio
u TLS rukovanju; provjera TLS-a nije bila onemogućena. Ranija uspješna
revizija nije pronašla probleme, no nijedno od neuspjelih osvježavanja nije čista revizija.

## Što testovi obuhvaćaju

Poslužitelj resursa upotrebljava istu tvornicu aplikacije i JWT provjeru u
testovima i uobičajenom pokretanju. U produkciji nema zaobilaženja autentifikacije.
Izolirani izdavatelj postoji samo u `test/` i generira svježe ključeve za potpisivanje
za svaku testnu strukturu.

- Stvarni HTTP `server/discover`, `tools/list`, i obje `tools/call`
  operacije; suvremeni metapodaci zahtjeva i zrcaljena zaglavlja.
- `resultType: "complete"`, privatno otkrivanje/savjeti o predmemoriranju popisa, nepodržane
  verzije `-32022`, odbijanje naslijeđene inicijalizacije i `405` za
  GET operacije u stilu sesije/i DELETE operacije.
- Provjera JWT-a, nedostajuće i neispravno oblikovano zaglavlje autorizacije, istek valjanosti, izdavatelj,
  publika, identitet klijenta, opsezi te ponašanje za Host i Origin.
- `403 insufficient_scope` s izazovom za otkrivanje opsega prije nego što se
  `greet` pokrene; `registration-info` ostaje dostupno provjerenim pozivateljima.
- Razmjena autorizacijskog koda S256 službenog SDK-a s indikatorima resursa.
  Testni izdavatelj povezuje kod s izazovom, klijentom, URI-jem za preusmjeravanje
  i resursom, a zatim izdaje pravi JWT koji prihvaća poslužitelj resursa.
- Provjere izdavatelja prema RFC-u 9207 prije razmjene, točna usporedba izdavatelja i
  registracija vezana uz izdavatelja pri odabiru drugog autorizacijskog poslužitelja.
- Zahtjev za DCR/kompatibilnost odgovora, identifikator CIMD-a/oblik dokumenta i
  očuvanje kvarova usluge kao pogrešaka, umjesto da se smatraju uspješnom autentifikacijom
  ili da se koristi rezervna mogućnost za nevaljani korisnički token.

Ovaj primjer ne oglašava resurse, upite, pretplate, ručice stanja aplikacije ni interakcije
s MRTR-om. Njihovi sigurnosni zahtjevi
objašnjeni su u lekcijama, ali se ne prikazuju kao implementirana testna pokrivenost.

## Ograničenja dokumentacije i pokrivenosti

Svih šest lekcija o sigurnosti na engleskom jeziku i README primjera navode ciljnu
reviziju i aktualne izvore o autorizaciji/i sigurnosti. Uključeni su ispravci dostavljenih referentnih
poveznica. Prijevodi i prevedene slike nisu mijenjani;
tijek prevođenja mora ih ponovno generirati iz ovih engleskih izvora.

Izvori prijevoda, relativno prema `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Standardni ograničeni lint za Markdown i dalje **ne prolazi** zbog postojećeg oblikovanja:
659 nalaza u odnosu na 666 u neizmijenjenoj sigurnosnoj osnovi, kroz
sedam izvornih dokumenata. U zasebnoj usporedbi bez ograničenja duljine redaka
ima 272 prema 278 nalaza. Migracija ne tvrdi da je rezultat linta čist
niti potiskuje pravila linta na razini cijelog repozitorija.

Ograničena provjera poveznica u Markdownu razriješila je svih 37 lokalnih poveznica na datoteke i provjerila
nove sidrene oznake modela zahtjeva. Od 77 jedinstvenih vanjskih URL-ova, 75 je odgovorilo
uspješno. Stranica ISO 27001 vratila je HTTP 403, a poveznica na članak Microsofta
Tech Community o API Managementu vratila je HTTP 400; obje su
**neprovjerene,**, nisu potvrđene kao neispravne niti su prešutno ubrojene kao uspješne.
Sirove HTML poveznice, URL-ovi unutar blokova koda i nepovezana sidra nisu
bili dio ove provjere.

OAuth testovi simuliraju pristanak i preusmjeravanja pomoću izdavatelja na loopback sučelju.
To nije stvarni test preglednika s davateljem identiteta./Javno HTTPS
ugošćivanje i dohvaćanje CIMD-a, stvarni pristanak korisnika, postavke nadzorne ploče davatelja,
pravila za tokene za osvježavanje, implementacija u oblaku i izlazni/promet za SSRF
i dalje nisu **provjereni**. Upotrijebite održavanog davatelja autorizacije
i primijenite [aktualne smjernice za autorizaciju][auth] i [sigurnosne smjernice][security]
prije implementacije.

Revizija ovisnosti rezultat je upravitelja paketa u određenom trenutku, a ne
sigurnosna potvrda, rješenje GitHub upozorenja ni revizija ponašanja svakog
alata. Sirovi zapisi upozorenja i privatni podaci revizije nisu uključeni
u ovo javno izvješće.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->