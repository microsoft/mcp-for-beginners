# Dokazi o migraciji modula 02

Opaženo dne **3. decembra 2026 (UTC)**. To poročilo zajema angleške
lekcije modula 02 in `samples/cimd-dcr-auth`, ne celotnega učnega načrta.
Migracija temelji na ločeni posodobitvi odvisnosti v
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Tega zahtevka za združitev ne združuje z drugimi, ga ne spreminja ali nadomešča.

## Cilj in izvor

- Protokol: [MCP `2026-07-28`][spec], najnovejša uradna stabilna revizija
  opažena na datum preverjanja.
- Okolje izvajanja: Node.js **26.14.0**, npm **11.21.3**.
- Uradni TypeScript SDK: server/client/core **2.4.0**, adapter Node
  **2.1.2**, adapter Express **2.0.2**.
- Inspector: **2.17.0**, zgrajen iz uradnega izvornega koda izdaje ob potrditvi
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  Zgrajeni CLI `--version` vrne `2.17.0`.

Vzorec sledi preverjenim deklaracijam SDK-ja in naslednjim virom iz zgornjega projekta:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([sodobna tovarna za strežbo][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registracija primitivov in izzivi obsega][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orkestracija OAuth in vezava izdajatelja][oauth]).

To so sklici na izvorno kodo, ne trditve, da je vzorec tečaja kopiran
iz vzorca iz zgornjega projekta. Testi tečaja so izvirna integracijska koda.

## Rezultati izvornih ukazov

Zaženite iz `02-Security/samples/cimd-dcr-auth` z zgornjim okoljem izvajanja:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Preverjanje | Opaženi rezultat |
| --- | --- |
| Namestitev iz čiste zaklepne datoteke | Uspešno |
| Stroga gradnja TypeScripta | Uspešno |
| Izvorni testi | 21 uspešnih, vključno z 12 izvirnimi testi |
| Integracija z dejanskim Inspector CLI | 1 uspešen: izpiše orodja, pokliče obe orodji |
| Prejšnji izvorni npm audit | Izhodna koda 0; vrnjenih ni bilo nobenih ugotovitev |
| Končna osvežitev revizije | NI PREVERJENO: HTTP 429; neposredna napaka TLS registra |

`test:inspector` zahteva, da `INSPECTOR_CLI` navede nameščeno ali
iz izvorne kode zgrajeno vstopno točko CLI različice 2.17.0. To datoteko zažene z isto izvršno datoteko Node
kot izvajalnik testov. Inspectorja ne namesti globalno in ne
uporablja shranjenih poverilnic OAuth posameznika.

Artefakt Inspector npm ni bil preverjen: konfigurirani register
med pripravo revizije ni ponudil artefakta različice 2.17.0. Uspešno
izvajanje tukaj je dokaz za uradno **gradnjo iz izvorne kode,**, ne pa dokaz,
da `npx` je to izdajo mogoče pridobiti iz vsakega registra.

Končna osvežitev varnostnih opozoril v konfiguriranem registru je vrnila HTTP
`429 Too Many Requests`. Ločena zahteva na `registry.npmjs.org` ni uspela
pri vzpostavitvi povezave TLS; preverjanje TLS ni bilo onemogočeno. Prejšnja uspešna
revizija je vrnila nič ugotovitev, vendar nobena od neuspelih osvežitev ne pomeni čiste revizije.

## Kaj preverjajo testi

Strežnik virov uporablja isto tovarno aplikacij in preverjevalnik JWT v
testih in pri običajnem zagonu. V produkciji ni obvoda preverjanja pristnosti.
Izolirani izdajatelj obstaja samo pod `test/` in za vsako pripravo ustvari nove podpisne
ključe.

- Dejanske zahteve HTTP `server/discover`, `tools/list`, pa tudi obe `tools/call`
  operaciji; sodobni metapodatki zahtev in zrcaljene glave.
- `resultType: "complete"`, zasebno odkrivanje/namigi za predpomnilnik seznama, nepodprta
  različica `-32022`, zavrnitev podedovane inicializacije in `405` za
  operacije GET v slogu seje/in DELETE.
- Preverjanje JWT, manjkajoča in nepravilno oblikovana avtorizacija, potek veljavnosti, izdajatelj,
  ciljna skupina, identiteta odjemalca, obsegi ter vedenje Host in Origin.
- `403 insufficient_scope` z izzivom za odkrivanje obsega, preden se
  `greet` izvede; `registration-info` ostane na voljo preverjenim klicateljem.
- Uradna izmenjava avtorizacijske kode S256 SDK-ja z označevalniki virov.
  Testni izdajatelj veže kodo na njen izziv, odjemalca, URI za preusmeritev
  in vir, nato pa izda pravi JWT, ki ga sprejme strežnik virov.
- Preverjanja izdajatelja po RFC 9207 pred izmenjavo, natančna primerjava izdajatelja in
  registracija, vezana na izdajatelja, pri izbiri drugega avtorizacijskega strežnika.
- Združljivost zahteve DCR/in odgovora, identifikator CIMD/ter oblika dokumenta in
  ohranitev napak storitve kot napak, namesto da bi jih obravnavali kot uspešno
  preverjanje pristnosti ali uporabili nadomestno možnost za neveljaven uporabniški žeton.

Ta vzorec ne oglašuje virov, pozivov, naročnin, ročic stanja aplikacije ali interakcij MRTR.
Njihove varnostne zahteve
so pojasnjene v lekcijah in niso predstavljene kot izvedena testna pokritost.

## Dokumentacija in omejitve pokritosti

Vseh šest angleških varnostnih lekcij in vzorčni README določajo ciljno
revizijo ter aktualne vire za avtorizacijo/in varnost. Vključeni so popravki navedenih
povezav. Prevodi in prevedene slike so nespremenjeni;
potek dela za prevajanje jih mora znova ustvariti iz teh angleških virov.

Viri za prevajanje glede na `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

Običajno omejeno preverjanje Markdowna še vedno **ne uspeva** zaradi obstoječega oblikovanja:
659 ugotovitev v primerjavi s 666 v nespremenjeni varnostni osnovi, v
izvirnih sedmih dokumentih. Ločena primerjava brez omejitve dolžine vrstic
pokaže 272 v primerjavi z 278 ugotovitvami. Migracija ne trdi, da je rezultat preverjanja
čist, in ne izključuje pravil za preverjanje v celotnem skladišču kode.

Omejeno preverjanje povezav Markdowna je razrešilo vseh 37 lokalnih povezav do datotek in preverilo
nova sidra modela zahtev. Od 77 različnih zunanjih URL-jev se jih je 75 uspešno odzvalo.
Stran ISO 27001 je vrnila HTTP 403, povezani članek Microsoft
Tech Community API Management pa je vrnil HTTP 400; oboje je
**nepreverjeno**, , ne pa potrjeno kot nedelujoče ali tiho šteto kot uspešno.
Surove povezave HTML, URL-ji znotraj blokov kode in nepovezana sidra niso bili
del tega preverjanja.

Preizkusi OAuth simulirajo soglasje in preusmeritve z izdajateljem na povratni zanki.
Ne gre za pravi preizkus brskalnika ponudnika identitete. Javno gostovanje HTTPS CIMD/in pridobivanje, resnično soglasje uporabnika, nastavitve nadzorne plošče ponudnika,
pravilnik o žetonih za osvežitev, uvedba v oblak ter
uveljavljanje pravil za produkcijski SSRF/izhodni promet
ostajajo nepreverjeni. **nepreverjeno**. Uporabite vzdrževanega ponudnika avtorizacije
in pred uvedbo uporabite [aktualne smernice za avtorizacijo][auth] ter [varnostne smernice][security]
pred uvedbo.

Revizija odvisnosti je rezultat upravitelja paketov v določenem trenutku, ne
varnostno zagotovilo, rešitev opozoril GitHub ali revizija vedenja vsakega
orodja. Surovi zapisi opozoril in zasebni podatki revizije niso vključeni
v to javno poročilo.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->