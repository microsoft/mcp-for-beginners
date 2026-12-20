# Varnost in večnajemništvo

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Preberite aktualne [zahteve glede avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in [dobre varnostne prakse](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
skupaj z [izvedljivo aplikacijo](../solution/README.md).
Vzemite si 45–90 minut, brez časa za namestitev in prenose. Najprej preberite
[laboratorijsko vajo o arhitekturi](../01-Architecture/README.md) ; za preverjanje izolacije v živo je potrebna tudi namenska podatkovna baza iz
laboratorijske vaje 04 [Preverjanje](../04-Database/README.md).

## Cilji učenja

- Implementirajte in preverite RLS za izolacijo podatkov več najemnikov.
- Načrtujte preverjanje pristnosti in avtorizacijo z Microsoft Entra ID.
- Konfigurirajte beleženje revizijskih dogodkov z ustrezno zaščito podatkov.
- Uveljavite večplastno obrambo v aplikaciji in podatkovni bazi.
- Preverite kontrolnike s sistematičnimi testi.
- Spremljajte varnostne dogodke in določite postopek odzivanja.

## Določite mejo zaupanja

Dobavljena aplikacija deluje samo prek **stdio**. Njen zaupanja vreden lokalni operater zagotavlja
`DATABASE_URL` in `ALLOWED_STORES`. Argumenti orodij, odgovori na pozive za pridobivanje podatkov,
metapodatki odjemalca in pridobljeno besedilo izdelka niso zaupanja vredni. Z njimi ni mogoče dodati trgovine
na seznam dovoljenih za subjekt. Za vsako lokalno varnostno mejo uporabite ločen proces in omejene poverilnice
podatkovne baze.

`Principal.authorize` se izvede pred dostopom do/ponudnika
pri vsaki operaciji orodja. MRTR pridobi samo manjkajočo izbiro trgovine; dostopa ne odobri.
Klicatelj lahko pošlje poljuben odgovor na poziv za pridobivanje podatkov, zato se avtorizacija znova izvede
po izbiri. Noben prejšnji klic orodja, odgovor pri odkrivanju, povezava
ali neprosojno stanje nadaljevanja ni dokaz identitete.

## Uveljavite kontrolnike na ravni podatkovne baze

Preglejte [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) in
[`PostgresRepository`](../../../../11-MCPServerHandsOnLabs/solution/retail.py).

1. Uporabite izvajalno prijavo brez lastništva in brez privilegijev superuporabnika, ki podeduje `mcp_reader`,
   nima privilegija `BYPASSRLS`in nima pravic za pisanje ali ustvarjanje sheme.
1. Omogočite in uveljavite RLS za vsako tabelo v lasti najemnika, vključno z vektorskimi vložitvami
   in postavkami. Sestavljeni tuji ključi vključujejo ključ najemnika.
1. Uporabite pravilnike SELECT, ki ob manjkajoči/ali prazni nastavitvi trgovine zavrnejo dostop.
1. Pred nastavitvijo konteksta odprite transakcijo samo za branje z uporabo
   `set_config('app.store_id', $1, true)`.
1. Vsako vrednost poizvedbe vežite kot parameter. Izpostavite poimenovane operacije, ne poizvedb SQL, ki jih pošlje klicatelj, ali poljubnih
   identifikatorjev tabel/in stolpcev.
1. Omejite časovni razpon, število rezultatov, velikost nabora povezav in čas izvajanja.

Prilagojena nastavitev PostgreSQL **ni mehanizem za preverjanje pristnosti**. Vsak imetnik
prijave v podatkovno bazo jo lahko nastavi. Aplikacija mora varovati svoje
poverilnice za podatkovno bazo, zavrniti nepooblaščene trgovine in ne izpostavljati poljubne
poti SQL. Za močnejšo zaščito pred ogroženo aplikacijo uporabite
ločene poverilnice najemnikov,/podatkovne baze ali preslikavo identitete, ki jo uveljavlja podatkovna baza.

`FORCE ROW LEVEL SECURITY` ne omejuje superuporabnikov ali `BYPASSRLS` vlog.
Za zagotavljanje virov in vnos podatkov se uporabljajo ločena operaterska pooblastila. Teh
poverilnic nikoli ne vključite v konfiguracijo gostitelja MCP. Vzorec bere samo sintetična imena strank; dodajanje osebnih podatkov zahteva pregled razvrstitve in hrambe podatkov.
Varnostna meja za oddaljeno avtorizacijo

## Načrtujte varnostno mejo za oddaljeno avtorizacijo

Lokalni subjekt ne zadostuje za Azure Container Apps ali strežnik v skupni rabi prek HTTP.
OAuth delegira dostop z žetoni; **izdajatelj** ustvari žeton, njegov
pa **ciljna publika** določa predvidenega prejemnika. Proof Key for Code
Exchange (PKCE) poveže avtorizacijsko kodo z odjemalcem, ki jo je zahteval.
Ponarejanje zahtev med spletnimi mesti (CSRF) zavede brskalnik, da pošlje neželeno zahtevo;
ponarejanje zahtev na strani strežnika (SSRF) zavede strežnik, da pridobi neželeno
ciljno mesto. Ponovno vezovanje DNS spremeni rezultate razreševanja imen in preusmeri
zahtevo na nenamerni naslov. Varnost transportne plasti (TLS) ščiti
omrežni promet. Preden izpostavite končno točko, izvedite naslednje kontrolnike:

| Področje | Zahtevana zasnova |
| --- | --- |
| Odkrivanje zaščitenega vira | Objavite metapodatke RFC 9728 in uporabno `WWW-Authenticate` zahtevo; odjemalci odkrijejo zaupanja vredne metapodatke avtorizacijskega strežnika prek RFC 8414 ali odkrivanja OpenID Connect. |
| Potek avtorizacijske kode | Uporabite OAuth 2.1, PKCE s S256, natančno ujemanje URI-ja za preusmeritev, zaščito CSRF in kratkotrajno stanje za enkratno uporabo. |
| Indikatorji vira | Vključite `resource` RFC 8707 v zahteve za avtorizacijo in žeton ter določite kanonični URI strežnika MCP. |
| Preverjanje žetona | Ob vsaki zahtevi preverite podpis,/algoritem, zaupanja vrednega izdajatelja, ciljno publiko strežnika MCP, potek veljavnosti,/čas začetka veljavnosti in obsege, specifične za operacijo; preverjeno identiteto preslikajte v trgovine na strani strežnika. |
| Preverjanje odziva izdajatelja | Pri zahtevi PKCE zabeležite pričakovanega, preverjenega izdajatelja. Vsako prisotno vrednost `iss` primerjajte natančno, tudi pri odgovorih z napako, preden kodo pošljete končni točki žetona. Če metapodatki oglašujejo `iss` in manjka, zavrnite; `authorization_response_iss_parameter_supported=true`če je ne oglašujejo in je ni, specifikacija dovoljuje nadaljevanje. Niza izdajatelja ne normalizirajte. |
| Registracija odjemalca | Dajte prednost dokumentom metapodatkov ID-ja odjemalca (CIMD) ali predhodni registraciji, če sta podprti. Dinamična registracija odjemalcev je zastarela in ni privzeta možnost novega vzorca. Pridobljene metapodatke obravnavajte kot nezaupanja vredne ter se zaščitite pred SSRF in ponovnim vezanjem DNS. |
| Poverilnice za nadaljnje storitve | Žetona MCP za dostop odjemalca nikoli ne posredujte v PostgreSQL ali Foundry. Pridobite ločen žeton za nadaljnjo storitev z ustrezno omejenim obsegom ali/poverilnice. |
| Omrežna meja | Uporabite TLS, preverjajte Host in Origin glede na izrecne sezname dovoljenih vrednosti, zavrnite neveljavne izvore, zaščitite razreševanje DNS in lokalne poslušalnike omejite na povratno zanko. Manjkajoči Origin ni preverjanje pristnosti. |
| Soglasje in obseg | Zahtevajte najmanjše potrebne pravice in jih povečajte samo za trenutno operacijo. Posredniški strežnik pred avtorizacijo tretje osebe potrebuje soglasje posameznega uporabnika za vsakega odjemalca. |

Uporabite trenutno podporo SDK-ja za brezstanjskega Streamable HTTP in odjemalce
trenutnega protokola. Zahteve HTTP, poslane neposredno, morajo vsebovati ujemajoče se glave za usmerjanje (`Mcp-Method`,
ter `Mcp-Name` za poimenovane operacije), metapodatke različice in glavo Authorization pri
vsaki zahtevi. Ne uvajajte znova rokovanja, ID-ja seje, zastarele končne točke SSE
ali trajne `logging/setLevel` nastavitve.

Ta lekcija opisuje oddaljeno varnostno mejo; aplikacija ne vključuje preverjevalnika žetonov
ali končne točke v oblaku. V dejanski uvedbi preverite interoperabilnost avtorizacijskega strežnika, prehoda in Entra
ter izvedite tudi negativne teste.

## Revidirajte in preverite

Ohranite operaterske revizijske dogodke za zavrnitve avtorizacije, izid orodja, trajanje
in nekritičen identifikator za korelacijo. Omejite dostop in obdobje hrambe.
Ne beležite žetonov nosilca, povezovalnih nizov, celotnih argumentov, vektorskih vložitev izdelkov
ali podatkov strank. Zapis v dnevniku je dokaz za preiskavo,
ne pa dokaz, da je dostop zavrnila podatkovna baza PostgreSQL.

Zaženite [teste brez povezave](../solution/README.md#run-without-external-services)
za zavrnjene trgovine in preklic MRTR. Zaženite
[test podatkovne baze v živo](../solution/README.md#verify-real-postgresql-isolation)
za preverjanje dejanskega RLS, ponovne uporabe nabora povezav, povrnitve in privilegijev samo za branje. Navidezni objekti preverjajo samo pogodbo aplikacije; testi razčlenjevanja SQL preverjajo samo sintakso.
Vaja

## Preizkusite

Ustvarite tabelo groženj, v kateri so nezaupanja vreden klicatelj orodja, ogrožen gostitelj, zlonameren
opis izdelka, razkrite poverilnice podatkovne baze in napačna vloga operaterja.
Za vsako določite preprečevanje, zaznavanje, preostalo tveganje in odgovorno osebo.

Za oddaljeno avtorizacijo dodajte načrte negativnih testov za napačno ciljno publiko, potekli
žeton, napačnega izdajatelja, prisotno, a neujemajočo se vrednost `iss`, manjkajočo oglaševano vrednost `iss`,
nezaščiten Origin, preklican dostop do trgovine in ponovno uporabo ročice med najemniki. Zabeležite
pričakovano napako protokola/HTTP in potrdite, da ni prišlo do klica nadaljnje storitve.

Preverite tabelo groženj: razkrite izvajalne poverilnice podatkovne baze so preostalo
tveganje, saj nastavitev podatkovne baze sama ne preveri pristnosti trgovine. Zavrnjeni
klic orodja ne sme doseči repozitorija ali ponudnika.

V primeru incidenta omejite dostop, ohranite očiščene dokaze, prekličite zadevne
poverilnice/in ročice po odobrenem postopku ter preverite meje med najemniki;
upoštevajte tudi pravilnik [o varnosti](../../SECURITY.md). Ne objavite
podrobnosti nerazkrite ranljivosti javno.

## Kaj ste se naučili

Preverjanje pristnosti ugotavlja, kdo kliče; avtorizacija omejuje operacije;
RLS zagotavlja dodaten kontrolnik na ravni podatkovne baze.
[Prejšnje: arhitektura](../01-Architecture/README.md) |
[Naslednje: nastavitev okolja](../03-Setup/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->