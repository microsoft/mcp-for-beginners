# Študija primera: objavljanje v družbenih omrežjih z agentom in oddaljenim strežnikom MCP

> **Izjava o omejitvi odgovornosti:** Obstaja več storitev in odprtokodnih projektov za objavljanje v družbenih omrežjih, ekipa pa bi lahko tudi neposredno povezala API vsakega omrežja. Spodnji scenarij je konkreten primer, kako je mogoče zasnovati in uporabljati **oddaljeni strežnik MCP z možnostjo pisanja** . Publora je komercialna storitev z brezplačno ravnjo; tukaj opisani vzorci veljajo za kateri koli strežnik MCP, ki v imenu uporabnika izvaja nepovratna dejanja.

## Pregled

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Raven:** Srednja. **Čas:** 20–40 minut, brez časa za nastavitev računa.
Izpolnite [dokumentacijski primer](./docs-mcp/README.md) in preglejte
[varnost](../02-Security/README.md). To je vaja na papirju;
ne potrebujete računa Publora ali dostopa do družbenega omrežja.

Orodje z možnostjo *pisanja* spremeni podatke ali izvede zunanje dejanje. Osnutek
ni enako odobritveni zapori, ki jo uveljavlja strežnik. *Idempotentnost* pomeni, da se pri ponovitvi
iste zahteve njen predvideni učinek v skladu z dokumentiranim dogovorom uveljavi samo enkrat.
OAuth uporabniku omogoča, da aplikaciji podeli omejen dostop, ne da bi
delil geslo. PKCE (Proof Key for Code Exchange) (Proof Key for Code Exchange) pomaga zaščititi kodo za
avtorizacijo OAuth pred prestrezanjem.

## Cilji učenja

- Razlikovati med osnutkom in mejo odobritve, ki jo uveljavlja strežnik.
- Prepoznati varno ravnanje, kadar je izid zahteve za objavo negotov.

Spodaj opisane zmožnosti izdelka so povzete po ponudnikovem
[README-ju pri reviziji baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
Izvorni posnetek in gostovana storitev se razlikujeta. Tukaj nismo preverili vedenja gostovanega protokola, objavljanja,
ponovnih poskusov in testiranja; prav tako ni potrjeno, da je katera koli
različica implementacija MCP 2026-07-28.

Agent bi lahko pripravil objavo za več omrežij, pri čemer ima vsako svoj API in
pravila za medije. Orodje za objavljanje lahko izvede naslednji korak, vendar lahko napačen klic
objavi vsebino. Ta primer se osredotoča na zaščitne ukrepe za takšno pisanje.

## Scenarij

Majhna ekipa za odnose z razvijalci pripravlja objave v agentu (Claude, VS Code, Cursor — odjemalec ni pomemben). Želi, da agent:

- prikaže, katere račune družbenih omrežij je ekipa povezala,
- pripravi objavo in jo shrani kot osnutek, da jo lahko odobri človek,
- doda sliko,
- jo načrtuje za več omrežij ob izbranem času
- ter pozneje poroča o njeni uspešnosti.

Ključno je, da želijo, da agent *ne more* po nesreči objaviti vsebine, dokler še eksperimentirajo.

## Uporabljena orodja

- [Strežnik MCP Publora](https://github.com/publora/mcp-server) — ponudnik
  dokumentira gostovano storitev Streamable HTTP z orodji za objavljanje, načrtovanje,
  medije in račune. V trenutnem README-ju navaja, da je analitika LinkedIn
  na voljo prek njegovega REST API-ja, **ne pa** prek gostovanega MCP. Seznami v registru in
  imena orodij niso dokaz skladnosti s protokolom ali varnosti avtorizacije.

## Konceptualni potek dela

Spodnje zaporedje opisuje predvideni potek dela, ne preverjene izvedbe v gostovani storitvi.
Preden se zanesete na katero koli operacijo, preverite trenutne sheme orodij in dovoljenja.
V tej lekciji ne povežite računa in ne objavite objave.

1. **Povežite strežnik.** Ponudnik dokumentira prijavo v brskalniku za podprte odjemalce
   OAuth ter ključe API za druga okolja. Izvajanje brez grafičnega vmesnika samo po sebi ne pomeni,
   da OAuth ni podprt. Preverite dejanske zmožnosti odjemalca in
   strežnika; poverilnice hranite zunaj konfiguracije, ki je vključena v repozitorij.
2. **Prikažite povezave.** Agent pokliče `list_connections` in prejme seznam povezanih računov z njihovimi identifikatorji.
3. **Pripravite osnutek.** Agent pokliče `create_post` *brez* načrtovanega časa. Objava se shrani kot osnutek — nič se ne objavi.
4. **Dodajte medije.** V istem klicu se posredujejo javni URL-ji slik; strežnik jih prenese in preveri.
5. **Načrtujte.** Po odobritvi človeka `update_post` nastavi stanje na »scheduled« in določi čas v obliki ISO 8601.
6. **Izmerite.** Odkrijte razpoložljiva orodja za statistiko v svojem omrežju.
   Ponudnik dokumentira `post_stats` za podprte račune Mastodon in Bluesky;
   za analitiko LinkedIn uporabite njegovo dokumentacijo za REST API, namesto da bi predpostavljali,
   da starejše `linkedin_post_stats` orodje MCP še vedno obstaja v gostovani storitvi.

## Primer poziva

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Diagram poteka Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Tehnična izvedba

Spodnje lekcije so zahteve glede zasnove, ki jih je treba ovrednotiti v integraciji z možnostjo pisanja,
ne pa trditve, da je bilo neizvedeno vedenje ponudnika preverjeno.

### Odprto odkrivanje, avtenticirano izvajanje

Implementacija lahko javno objavi sheme orodij, za izvajanje pa zahteva avtorizacijo,
ali pa zaščiti oboje. Ne predpostavljajte, da Publora omogoča
anonimno `tools/list`: objavljeni izvorni posnetek pred obravnavo
zahtev MCP
([vir](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Za implementacijo trenutnega protokola uporabite metapodatke za vsako zahtevo in
`server/discover`, ne pa `initialize` rokovanja. Za operacije, zaščitene z OAuth,
upoštevajte zahteve trenutne specifikacije glede `401` izziva, metapodatkov zaščitenega vira
in odkrivanja avtorizacijskega strežnika. Odprto odkrivanje je izbira pri uvedbi,
ne pa dovoljenje za priklic orodja.

### Registracija: dinamična registracija odjemalcev in njena zamenjava

Ponudnik dokumentira prijavo OAuth v brskalniku, vendar gostovani metapodatki, PKCE,
vedenje žetonov za osvežitev in načini registracije tukaj niso bili preverjeni.
Pred izbiro poteka registracije preglejte dejanske metapodatke zaščitenega vira in povezani
avtorizacijski strežnik.

Dinamična registracija odjemalcev (DCR) odjemalcu omogoča registracijo pri avtorizacijskem
strežniku. V MCP 2026-07-28 jo obravnavajte kot zastarelo združljivostno funkcionalnost.
Priporočena alternativa je dokument metapodatkov ID-ja odjemalca (CIMD): odjemalec
gosti svoje metapodatke na URL-ju HTTPS, ki se uporablja kot njegov `client_id`. Podprta je tudi predhodna registracija.
Odjemalci preverijo izdajatelja v odgovoru na avtorizacijsko zahtevo, uporabijo PKCE
in zahtevajo žetone za predvideni vir. Preden predpostavite,
da strežnik podpira CIMD, to preverite.

### Opombe orodij niso zgolj okras

V svoji implementaciji orodjem določite uporabne naslove in ustrezne namige:
`readOnlyHint`, `destructiveHint`, `idempotentHint`, in `openWorldHint`.

Odjemalci lahko te namige uporabijo pri prikazu možnosti potrditve. Gre za
nezaupanja vredne namige, ne za uveljavljanje avtorizacije ali odobritve; strežnik mora uveljavljati
svoja pravila. Preverite trenutne zahteve za pregled v imeniku posameznega povezovalnika,
namesto da predpostavljate, da velja splošno pravilo.

### Poskrbite, da si identifikatorjev ni mogoče izmisliti

Platformne identifikatorje kopirajte iz `list_connections` , namesto da jih ugibate.
Na svojem strežniku te identifikatorje in njihovo lastništvo preverite, preden spremenite
ali objavite objavo. Način zavračanja na strani ponudnika tukaj ni bil preverjen.

Neznane ali nepooblaščene identifikatorje zavrnite, namesto da bi ukrepali na podlagi ugibane vrednosti.

### Pred objavo odpovejte z jasnim sporočilom

Nekatera omrežja zahtevajo medije. Pred načrtovanjem preverite zahteve za posamezno platformo
in vrnite napako, ki navede, kaj manjka.

Sporočilo »Instagram zahteva medij — dodajte sliko ali videoposnetek« je bolj
uporabno kot splošna `400` napaka.

### Poskrbite za varne ponovne poskuse

Ne predpostavljajte, da `create_post` ali `update_post` sprejema oziroma uveljavlja ključ
za idempotentnost: njuno vedenje v gostovani storitvi ni bilo preverjeno. Odkrijte trenutne
sheme in preberite ponudnikova pravila za ponovne poskuse. Če zaradi časovne omejitve ni jasno, ali je bila objava izvedena,
pred ponovnim poskusom preverite obstoječo objavo, namesto da ustvarite
še eno.

Pri strežniku, ki ga upravljate sami, sprejmite ključ za idempotentnost, ga povežite s klicateljem in
zahtevo, zavrnite njegovo nasprotujočo si ponovno uporabo ter pri enakih ponovitvah vrnite zabeleženi
izid. Preden se zanesete na to zagotovilo, s posredovanim ponudnikom objavljanja preizkusite podvojene in sočasne
zahteve.

### Omogočite testiranje, pri katerem se nič ne objavi

Pri testiranju poti za pisanje uporabite peskovnik, ki ga dokumentira ponudnik, ali vbrizganega ponudnika objavljanja.
Izmišljeni ciljni niz ni varnostna meja; ne predpostavljajte, da
preprečuje objavo.

Pri strežniku, ki ga upravljate sami, ločite testne poverilnice in cilje od
produkcijskih, preizkusite odobritve in obravnavo podvojenih zahtev ter preverite, ali
je ponudnik objavljanja prejel kakršno koli zahtevo za pravi račun. Ne izvajajte sprememb zgolj zato,
da bi ugotovili, ali obstaja nedokumentirano dejanje brez učinka.

## Vaja in preverjanje

Na podlagi zgornjega scenarija napišite predlog v treh korakih: človeku pokažite osnutek in
cilj, zabeležite odobritev, nato pa načrtujte odobreno vsebino.
Zdaj predpostavite, da se klic za načrtovanje časovno izteče. Ne pošljite na slepo še enega zapisa:
najprej preverite obstoječo objavo in ponudnikova pravila za ponovne poskuse. Sam poziv
ne uveljavlja odobritve; to mora zagotoviti pravilnik ali ločene poverilnice.
To mora uveljavljati pravilnik ali ločene poverilnice.

Če zahteva za odkrivanje, ki samo bere podatke, ne uspe, preverite ponudnikovo dokumentacijo za avtentikacijo in
protokol. Dovoljenj ne preizkušajte z objavo v resničnem
računu. Če ni dokumentiranega peskovnika, vajo rešite na papirju.

## Povzetek

- Korak objavljanja se je iz brskalnika preselil v isti pogovor, v katerem nastaja vsebina, navada priprave osnutka pa ohranja človeka v procesu. Pomembno je natančno opredeliti, kaj to pomeni: osnutek je dogovor, ne varnostna meja. Iste poverilnice lahko načrtujejo ali objavljajo, zato mora vsak, ki potrebuje pravo odobritveno zaporo, to uveljaviti zunaj nabora orodij — z ločenimi poverilnicami ali s pravilnikom pred strežnikom.
- Razlike med omrežji — zahteve za medije, niti pogovorov in nadzor odgovorov — se obravnavajo enkrat na strežniku, namesto v vsakem agentu, ki komunicira z njim.
- Ponudnik dokumentira več integracij odjemalcev. Ali določena
  integracija podpira odkrivanje po trenutnem protokolu ali CIMD, je treba preveriti
  ločeno; nič od tega tukaj ni bilo preverjeno.

## Viri

- [Strežnik MCP Publora (izvorna koda)](https://github.com/publora/mcp-server)
- [Dokumentacija za API in MCP Publora](https://docs.publora.com)
- [Vnos v registru MCP: `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Specifikacija MCP — avtorizacija](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Specifikacija MCP — orodja in opombe](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Kaj sledi

- Prejšnji izbirni primer: [Upravljanje API-jev](./apimsample.md)
- Nazaj na: [Pregled študij primerov](./README.md)
- Po primerih: [Napredne teme](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->