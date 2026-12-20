# Osnovni pojmi MCP: gostitelji, odjemalci in strežniki

**Prejšnje:** [Uvod v MCP](../00-Introduction/README.md) ·
**Naslednje:** [Revizija 2026-07-28](./mcp-2026-07-28.md)

Ta lekcija se osredotoča na [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Osnovni koncepti MCP](../../../translated_images/sl/02.8203e26c6fb5a797.webp)](https://youtu.be/earDzWGtE84)

Izberite zgornjo sliko, da si ogledate neobvezni učni videoposnetek. Morda prikazuje
starejšo različico protokola; za trenutni model zahtevka uporabite to lekcijo.

Ta [Model Context Protocol (MCP)](https://github.com/modelcontextprotocol)
zagotavlja standardni način, kako se aplikacije povezujejo z zunanjimi orodji in
podatki. Velik jezikovni model (LLM) lahko predlaga uporabo orodja, vendar se
aplikacija odloči, ali bo poslala zahtevo in kaj bo delila.

**Predpogoj:** Preberite [uvod](../00-Introduction/README.md). Ne
potrebujete programskega okolja, računa ali predhodnih izkušenj z MCP za
konceptualno vajo.

**Ocenjeni čas:** 20–40 minut, brez časa za nastavitev in prenose. Preberite
arhitekturo, strežniške gradnike, pretok informacij in ključne ugotovitve, nato
opravite vajo. Podrobnosti protokola in koda za posamezne jezike so
neobvezno referenčno gradivo; vrnite se k njim po prvi lekciji o strežnikih.

## Pogoji, ki jih morate poznati

- **Protokol:** dogovorjena pravila za izmenjavo sporočil.
- **Gostitelj:** aplikacija, ki jo uporabljate. Njen **odjemalec** pošilja sporočila MCP
  **strežniku**, programu, ki zagotavlja zmogljivosti.
- **Prenos:** standardni vhod/izhod (stdio) povezuje
  lokalne procese; Streamable HTTP pošilja sporočila prek HTTP-ja.
- **JSON-RPC:** oblika za zahteve in odgovore, zapisane v JSON-u. Podatkovna
  **shema** opisuje zgradbo in omejitve podatkov, kot so vhodi orodij.
- **Zmožnost:** podprta funkcija. **Odkrivanje** odjemalcu omogoča, da izve, kaj podpira
  strežnik; **URI** je identifikator vira.
- **Zahteva z več izmenjalnimi krogi (MRTR):** zahteva, pri kateri strežnik vrne rezultat, ki zahteva
  vnos, odjemalec pa lahko poskusi znova z zahtevanim vnosom.

## Ključni učni cilji

Do konca te lekcije boste:

- Razumeti arhitekturo MCP odjemalec–strežnik.
- Določiti vloge in odgovornosti gostiteljev, odjemalcev in strežnikov.
- Analizirati ključne funkcije, zaradi katerih je MCP prilagodljiva integracijska plast.
- Naučiti se, kako potekajo informacije znotraj ekosistema MCP.
- Opisati varen zahtevek za orodje in preveriti svoje razumevanje s primerom.

## Arhitektura MCP: podrobnejši pregled

Ekosistem MCP je zgrajen na modelu odjemalec-strežnik. Ta modularna struktura omogoča AI aplikacijam učinkovito interakcijo z orodji, podatkovnimi bazami, API-ji in kontekstualnimi viri. Razdelimo to arhitekturo na njene osnovne komponente.

V osnovi MCP sledi arhitekturi odjemalec-strežnik, kjer se gostiteljska aplikacija lahko poveže z več strežniki:

```mermaid
flowchart LR
    Model["Language model (local or remote)"]
    subgraph "Host application"
        Host["Orchestration, policy, and consent"]
        C1["MCP client A"]
        C2["MCP client B"]
        C3["MCP client C"]
        Host <--> C1
        Host <--> C2
        Host <--> C3
    end
    Host <-->|"Model provider API"| Model
    C1 <-->|"MCP"| S1["Local MCP server A"]
    C2 <-->|"MCP"| S2["Local MCP server B"]
    C3 <-->|"MCP"| S3["Remote MCP server C"]
    S1 <--> D1[("Local data source A")]
    S2 <--> D2[("Local data source B")]
    S3 <-->|"Web API"| D3[("Remote service")]
```

- **Gostitelji MCP**: Programi, kot so VSCode, Claude Desktop, IDE-ji ali AI orodja, ki želijo dostopati do podatkov prek MCP
- **Odjemalci MCP**: Protokolarne komponente, ki vzdržujejo eno logično razmerje
  s strežnikom; zahteve MCP `2026-07-28` niso odvisne od ene stalne
  povezave ali seje
- **Strežniki MCP**: Lahki programi, ki vsak ponujajo določene zmogljivosti preko standardiziranega protokola Model Context
- **Lokalni viri podatkov**: Datoteke, baze podatkov in storitve na vašem računalniku, do katerih lahko strežniki MCP varno dostopajo
- **Oddaljene storitve**: Zunanji sistemi, dostopni preko interneta, do katerih se strežniki MCP lahko povežejo prek API-jev.

Specifikacija MCP je razvijajoči se standard, ki uporablja različice na podlagi datumov
(oblika YYYY-MM-DD). Trenutna stabilna različica protokola je **2026-07-28**
(preverjeno 3. decembra 2026). Glejte
[specifikacijo protokola z dne 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/).

> **Trenutna izdaja:** MCP `2026-07-28` poskrbi, da protokol nima stanja na
> transportni plasti z odstranitvijo `initialize` rokovanja in identifikatorjev sej na ravni protokola
> Formalizira tudi ogrodje razširitev in opušča
> Roots, Sampling in Logging v korist novejših vzorcev. Glejte
> [Kaj se je spremenilo v MCP: specifikacija z dne 2026-07-28](./mcp-2026-07-28.md)
> za pojasnilo in navodila za prehod. Spodnji izbirni primeri kode
> so namenjeni `2026-07-28`; lekcija o izdaji jih označuje kot zgodovinsko primerjavo.

### 1. Gostitelji

V protokolu Model Context Protocol (MCP), **Gostitelji** so aplikacije umetne inteligence, ki služijo kot primarni vmesnik, prek katerega uporabniki komunicirajo s protokolom. Gostitelji usklajujejo več strežnikov MCP prek namenskih odjemalcev, pri čemer je za vsak strežnik vzpostavljena ena logična povezava z odjemalcem. Primeri gostiteljev vključujejo:

- **AI aplikacije**: Claude Desktop, Visual Studio Code, Claude Code
- **Razvojna okolja**: IDE-ji in urejevalniki kode z integracijo MCP  
- **Prilagojene aplikacije**: namensko izdelani AI agenti in orodja

**Gostitelji** so aplikacije, ki usklajujejo interakcije z AI modeli. Oni:

- **Orkestrirajo AI modele**: izvajajo ali sodelujejo z LLM-ji za ustvarjanje odgovorov in usklajevanje AI potekov dela
- **Upravljajo odnose odjemalcev**: ustvarijo in upravljajo enega MCP odjemalca za vsak MCP
  strežnik, ki ga gostitelj uporablja
- **Nadzorujejo uporabniški vmesnik**: upravljajo potek pogovora, interakcije z uporabniki in prikaz odgovorov  
- **Uveljavljajo varnost**: nadzorujejo dovoljenja, varnostne omejitve in avtentikacijo
- **Urejajo uporabniško soglasje**: upravljajo odobritve uporabnikov za deljenje podatkov in izvajanje orodij

### 2. Odjemalci

**Odjemalci** so protokolarne komponente, ki jih gostitelj ustvari za določene MCP
strežnike. To je logično razmerje ena-na-ena, ni pa zahteva za
trajno omrežno povezavo. V MCP `2026-07-28` je vsak zahtevek
samostojen in ga lahko obdela kateri koli strežniški primer.

**Odjemalci** so povezovalne komponente znotraj gostiteljske aplikacije. Oni:

- **Komunikacija protokola**: Pošiljajte zahteve JSON-RPC 2.0, kot so `tools/call`, `resources/read`, in `prompts/get`; uporabnikovo sporočilo v klepetu samo po sebi ni zahteva MCP
- **Odkrivanje zmogljivosti**: Uporabite `server/discover` za ugotavljanje, katere
  različice protokola, zmogljivosti in razširitve strežnik podpira
- **Izvajanje orodij**: Pošiljajte klice orodij, ki jih je odobril gostitelj, in njihove rezultate vrnite gostitelju
- **Posodobitve v realnem času**: Omogočite prejemanje podprtih obvestil o spremembah z `subscriptions/listen`
- **Obdelava odgovorov**: Dekodirajte rezultate protokola; gostitelj določi, kaj se posreduje modelu in uporabniškemu vmesniku

### 3. Strežniki

**Strežniki** so programi, ki MCP odjemalcem zagotavljajo kontekst, orodja in zmogljivosti. Lahko delujejo lokalno (na istem računalniku kot gostitelj) ali oddaljeno (na zunanjih platformah) in so odgovorni za obravnavo zahtev odjemalcev ter zagotavljanje strukturiranih odgovorov. Strežniki ponujajo specifične funkcionalnosti preko standardiziranega protokola Model Context.

**Strežniki** so storitve, ki zagotavljajo kontekst in zmogljivosti. Oni:

- **Registracija funkcionalnosti**: Registrirajte in izpostavite razpoložljive primitivne elemente (viri, pozivi, orodja) odjemalcem
- **Obdelava zahtev**: Prejemajte in izvajajte klice orodij, zahteve za vire in zahteve za pozive odjemalcev
- **Zagotavljanje konteksta**: Zagotovite kontekstualne informacije in podatke za izboljšanje odgovorov modela
- **Upravljanje stanja**: Ohranjajte stanje aplikacije z izrecnimi ročaji, ki se posredujejo
  v zahtevah, kadar je to potrebno; MCP `2026-07-28` nima sej na ravni protokola
- **Obvestila v realnem času**: Pošiljajte obvestila o spremembah samo odjemalcem, ki so se prijavili prek `subscriptions/listen`; napredek, povezan z zahtevami, ostane v odzivnem toku izvorne zahteve

Strežnike lahko razvije kdorkoli za razširitev zmogljivosti modela s specializirano funkcionalnostjo, podpirajo pa tako lokalne kot oddaljene scenarije namestitve.

### 4. Strežniški primitivi

Strežniki v Model Context Protocol (MCP) zagotavljajo tri osnovne **primitivne elemente**, ki definirajo temeljne gradnike za bogate interakcije med odjemalci, gostitelji in jezikovnimi modeli. Ti primitivni elementi določajo vrste kontekstualnih informacij in dejanj, ki so dostopna prek protokola.

Strežniki MCP lahko izpostavijo katerokoli kombinacijo naslednjih treh osnovnih primitivov:

#### Viri

**Viri** so podatkovni viri, ki zagotavljajo kontekstualne informacije za AI aplikacije. Predstavljajo statično ali dinamično vsebino, ki lahko izboljša razumevanje modela in sprejemanje odločitev:

- **Kontekstualni podatki**: Strukturirane informacije in kontekst za porabo modela AI
- **Baze znanja**: Dokumentacijski skladi, članki, priročniki in raziskovalni prispevki
- **Lokalni podatkovni viri**: Datoteke, baze podatkov in lokalne sistemske informacije  
- **Zunanji podatki**: Odzivi API-jev, spletne storitve in podatki oddaljenih sistemov
- **Dinamična vsebina**: Podatki v realnem času, ki se posodabljajo glede na zunanje pogoje

Viri so identificirani z URI-ji in omogočajo odkrivanje preko metod `resources/list` in pridobivanje preko `resources/read`:

```text
file:///documents/project-spec.md
database://production/users/schema
api://weather/current
```

Ti URI-ji so ponazoritveni identifikatorji, ne pa zahteve za dostop do teh sistemov.
Viri s parametri se oglašujejo prek `resources/templates/list`.
Gostitelj izbere, katero vsebino vira bo vključil v kontekst modela.

#### Pozivi

**Pozivi** so ponovno uporabni predlogi, ki pomagajo strukturirati interakcije z jezikovnimi modeli. Zagotavljajo standardizirane vzorce interakcij in predloge potekov dela:

- **Interakcije na podlagi predlog**: Vnaprej strukturirana sporočila in začetki pogovorov
- **Predloge potekov dela**: Standardizirani nizi za pogosta opravila in interakcije
- **Primeri z nekaj zgledi**: Predloge na podlagi primerov za dajanje navodil modelu
- **Navodila, ki jih izbere gostitelj**: Predloge, ki jih gostitelj lahko vključi v kontekst modela; niso namenjene temu, da bi strežnik preglasil sistemska navodila gostitelja
- **Dinamične predloge**: Parametrizirani pozivi, ki se prilagajajo določenim kontekstom

Pozivi podpirajo zamenjavo spremenljivk in jih je mogoče odkriti preko metode `prompts/list` ter pridobiti z `prompts/get`:

```markdown
Generate a {{task_type}} for {{product}} targeting {{audience}} with the following requirements: {{requirements}}
```

To je ilustrativno besedilo predloge, ne sporočilo MCP v žičnem formatu ali zahtevana
sintaksa interpolacije. Strežnik izvaja zamenjavo argumentov; uporabnik
običajno izbere poziv prek gostitelja.

#### Orodja

**Orodja** so izvršljive funkcije, ki jih model lahko predlaga za uporabo. Gostitelj izvede preverjanja pravil in soglasja, nato njegov odjemalec MCP pošlje klic strežniku. Orodja predstavljajo »glagole« ekosistema MCP:

- **Izvršljive funkcije**: Posamezne operacije, ki jih modeli lahko kličejo s specifičnimi parametri
- **Integracija z zunanjimi sistemi**: Klici API-jev, poizvedbe baz podatkov, operacije z datotekami, izračuni
- **Edinstvena identiteta**: Vsako orodje ima edinstveno ime, opis in shemo parametrov
- **Strukturiran vhod/izhod**: Orodja sprejemajo preverjene parametre in vračajo strukturirane, tipizirane odgovore
- **Zmožnosti izvedbe dejanj**: Omogočajo modelom izvajanje realnih dejanj in pridobivanje živih podatkov

Orodja so definirana z JSON schemo za preverjanje parametrov in jih je mogoče odkriti preko `tools/list` ter izvajati preko `tools/call`. Orodja lahko vključujejo tudi **ikone** kot dodatne metapodatke za boljšo predstavitev uporabniškega vmesnika.

**Opombe orodij**: Orodja podpirajo vedenjske opombe (npr., `readOnlyHint`, `destructiveHint`) ki opisujejo predvideno vedenje. To so nezaupanja vredni namigi, ne podelitve dovoljenj ali dokaz varnosti.

Ta opredelitev konceptualnega orodja so protokolarni podatki, ne klic za registracijo v SDK-ju:

```json
{
  "name": "search_products",
  "description": "Search the product catalog",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string", "minLength": 1 },
      "category": { "type": "string" },
      "max_results": { "type": "integer", "minimum": 1, "maximum": 100 }
    },
    "required": ["query"],
    "additionalProperties": false
  }
}
```

strežnikovi
implementaciji; anotacija JSON Schema `default` ne zapolni vrednosti.
Pri prilagajanju orodij MCP za ponudnika modela ohranite celotno
`inputSchema`, vključno z `$defs`, sklici in ključnimi besedami za sestavljanje. Ne
rekonstruirajte je zgolj iz `properties` in `required`.
podpira funkcijo sheme, to omejitev navedite, namesto da bi tiho opustili
omejitve. Ohranite preverjanje veljavnosti na strani strežnika, tudi kadar preverjanje izvaja tudi gostitelj.
Glejte končna [pravila za shemo orodja](https://modelcontextprotocol.io/specification/2026-07-28/server/tools).

## Primitivi odjemalca

V Model Context Protocol (MCP) lahko **odjemalci** izpostavijo primitivne elemente, ki strežnikom omogočajo zahtevanje dodatnih zmogljivosti od gostiteljske aplikacije. Ti klient-side primitivni elementi omogočajo bogatejše, bolj interaktivne implementacije strežnikov, ki lahko dostopajo do zmogljivosti AI modelov in interakcij uporabnikov.

### Vzorec

> **Zastarelo v MCP `2026-07-28`:** Vzorec ostaja na voljo zaradi
> združljivosti, vendar naj nove implementacije integrirajo neposredno z LLM
> ponudniškim API-jem. Primeren je za odstranitev pri prvi reviziji specifikacije,
> izdani po ali 28. juliju 2027. Glej
> [Kaj je spremenjeno v MCP: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Vzorec** omogoča strežnikom, da zahtevajo zaključke jezikovnega modela iz AI aplikacije odjemalca. Ta primitiv omogoča strežnikom dostop do LLM zmogljivosti brez vgrajevanja lastnih odvisnosti modela:

- **Dostop, neodvisen od modela**: Strežniki lahko zahtevajo dopolnitve, ne da bi vključevali SDK-je za LLM ali upravljali dostop do modela
- **UI v okviru zahteve**: Strežnik lahko zahteva dopolnitev med obravnavo podprte zahteve odjemalca, v skladu s pravilnikom gostitelja
- **Rekurzivne interakcije z LLM**: Podpira zapletene scenarije, v katerih strežniki pri obdelavi potrebujejo pomoč UI
- **Dinamično ustvarjanje vsebine**: Gostitelju omogoča ustvarjanje kontekstualnih odgovorov z uporabo njegovega modela
- **Podpora za klicanje orodij**: Strežniki lahko vključijo `tools` in `toolChoice` parametre, da modelu odjemalca omogočijo klicanje orodij med vzorčenjem

V tej reviziji vzorčenje združljivosti vgradi `sampling/createMessage` v
en `InputRequiredResult`; ne gre za neodvisen RPC od strežnika do odjemalca.

### Korenine

> **Zastarelo v MCP `2026-07-28`:** Korenine ostajajo na voljo zaradi
> združljivosti, vendar naj nove implementacije posredujejo imenike ali datoteke preko
> parametrov orodij, URI-jev virov ali konfiguracije strežnika. Korenine so primerne
> za odstranitev pri prvi reviziji specifikacije, izdani po ali 28.
> juliju 2027. Glej
> [Kaj je spremenjeno v MCP: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Korenine** zagotavljajo standardiziran način, da odjemalci identificirajo lokacije datotečnega sistema,
ki so pomembne za strežnike:

- **Namigi datotečnega sistema**: Identificirajo imenike in datoteke, ki so pomembne za zahtevo
- **Ločena avtorizacija**: Ne podeljuje dostopa ali ne uveljavlja varnostnih meja
- **ZmOgljivost na zahtevo**: Odjemalci oglašujejo podporo korenin v metapodatkih zahtev
- **Identifikacija na osnovi URI-jev**: Korenine uporabljajo `file://` URI-je za identifikacijo dostopnih imenikov in datotek

V MCP `2026-07-28` strežnik zahteva `roots/list` preko
`InputRequiredResult`, med obdelavo podprte zahteve odjemalca. Odjemalec
vrne korenine, ko ponovno poizkusi prvotno zahtevo.

### Elicitacija  

**Elicitacija** omogoča strežnikom, da zahtevajo dodatne informacije ali potrditev od uporabnikov preko odjemalskega vmesnika:

- **Zahteve za uporabniški vnos**: Strežniki lahko vprašajo za dodatne informacije, kadar so potrebne za izvajanje orodij
- **Pogovorna okna za potrditev**: Zahtevajte odobritev uporabnika za občutljive ali pomembne operacije
- **Interaktivni poteki dela**: Omogočajo strežnikom ustvarjanje interaktivnih uporabniških korakov
- **Dinamično zbiranje parametrov**: Zbirajte manjkajoče ali izbirne parametre med izvajanjem orodij

Postopek pridobivanja podatkov uporablja `elicitation/create` metodo znotraj
`InputRequiredResult` za zbiranje uporabniških vnosov prek vmesnika odjemalca.
Gostitelj mora oglaševati ustrezno zmožnost pridobivanja podatkov. Lahko zavrne
ali prekliče, strežnik pa ne sme predpostavljati, da bo prišlo do ponovnega poskusa. Pridobivanje podatkov z obrazcem
ne sme zbirati gesel, žetonov ali drugih občutljivih poverilnic.

**Elicitacija v načinu URL**: Strežniki lahko zahtevajo spletno interakcijo zunaj komunikacijskega kanala.
Gostitelj uporabniku prikaže cilj v pregled; dokončanje te interakcije
samo po sebi ne pomeni dovoljenja za izvedbo nepovezanega dejanja orodja. V tej
reviziji odjemalec izve izid tako, da ponovi izvirno zahtevo, ne pa
prek `notifications/elicitation/complete`.

### Beleženje

> **Opustjeno v MCP `2026-07-28`:** Beleženje ostaja na voljo zaradi združljivosti,
> vendar naj nove implementacije uporabljajo `stderr` s stdio in
> OpenTelemetry za strukturirano opazljivost. Beleženje je upravičeno do odstranitve
> pri prvi reviziji specifikacije, izdani 28. julija 2027 ali kasneje. Glej
> [Kaj se je spremenilo v MCP: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Beleženje** strežnikom omogoča pošiljanje strukturiranih dnevniških sporočil odjemalcem za razhroščevanje, spremljanje in operativno preglednost:

- **Podpora za razhroščevanje**: Omogoča strežnikom podrobne dnevnike izvajanja za odpravljanje težav
- **Operativno spremljanje**: Pošilja posodobitve stanja in metrike uspešnosti odjemalcem
- **Poročanje o napakah**: Nudi podrobni kontekst napak in diagnostične informacije
- **Revizijske sledi**: Ustvarja obsežne dnevnike strežniških operacij in odločitev

Beleženje združljivosti zahteva `io.modelcontextprotocol/logLevel` v
izvorne zahteve `_meta`; brez tega strežnik ne sme oddati
`notifications/message`. `logging/setLevel` je bilo odstranjeno. Nikoli ne zapisujte diagnostičnih
dnevnikov v stdout strežnika stdio, ki je rezerviran za protokolarna sporočila.

## Tok informacij v MCP

Protokol Model Context Protocol (MCP) definira strukturiran tok informacij med gostitelji, odjemalci, strežniki in modeli. Razumevanje tega toka pomaga pojasniti, kako so uporabniške zahteve obdelane in kako so zunanja orodja ter podatki vključeni v odgovore modela.

- **Gostitelj ustvari odjemalca**
  Gostitelj ustvari protokolarnega odjemalca za strežnik z uporabo stdio ali Streamable HTTP, dveh standardnih prenosov. Za transport po meri je potreben izrecen dogovor; WebSocket ni standardni transport MCP.

- **Odkrivanje različic in zmožnosti**
  Odjemalec lahko pokliče `server/discover` za pridobitev informacij o različicah in zmožnostih, ki jih podpira strežnik. Vsaka zahteva vsebuje svojo različico in zmožnosti odjemalca v `_meta`; seja se ne vzpostavi z rokovanjem za inicializacijo.

- **Uporabniška zahteva**  
  Uporabnik komunicira z gostiteljem (npr. vnese poziv ali ukaz). Gostitelj usklajuje pogovor z modelom; odjemalec MCP ne nadomešča gostitelja in ne kliče modela v njegovem imenu.

- **Uporaba virov ali orodij**  
  - Odjemalec lahko od strežnika zahteva dodaten kontekst ali vire (kot so datoteke, vnosi v zbirki podatkov ali članki iz baze znanja) za obogatitev razumevanja modela.
  - Če model predlaga orodje (npr. za pridobivanje podatkov ali izvedbo izračuna), gostitelj pred pošiljanjem imena in argumentov strežniku prek svojega odjemalca preveri dovoljenja in morebitno zahtevano odobritev.

- **Izvajanje na strežniku**  
  Strežnik prejme zahtevo za vir ali orodje, izvede potrebna opravila (na primer zažene funkcijo, poizveduje po zbirki podatkov ali pridobi datoteko), nato pa vrne rezultate odjemalcu v strukturirani obliki.

- **Ustvarjanje odgovora**  
  Odjemalec vrne rezultat protokola gostitelju. Gostitelj obravnava vsebino strežnika kot nezaupanja vredne podatke in odloči, kaj vključiti v interakcijo z modelom.

- **Predstavitev rezultata**  
  Gostitelj uporabniku predstavi odgovor modela ter ustrezne rezultate orodij ali virov. MCP ne standardizira API-ja ponudnika modela ali uporabniškega vmesnika gostitelja.

Ta tok omogoča MCP podporo naprednim, interaktivnim in kontekstno zavednim AI aplikacijam z brezhibno povezavo modelov z zunanjimi orodji in viri podatkov.

## Arhitektura protokola in plasti

MCP sestavljata dva različna arhitekturna sloja, ki skupaj zagotavljata celovit komunikacijski okvir:

### Podatkovna plast

**Podatkovni sloj** izvaja osnovni MCP protokol s pomočjo **JSON-RPC 2.0** kot temelja. Ta sloj definira strukturo sporočil, semantiko in vzorce interakcij:

#### Osnovne komponente

- **Protokol JSON-RPC 2.0**: Vsa komunikacija uporablja standardizirano obliko sporočil JSON-RPC 2.0 za klice metod, odgovore in obvestila
- **Različice in odkrivanje**: Za vsako zahtevo navede različico protokola in zmožnosti odjemalca; `server/discover` razkrije podporo strežnika
- **Primitivi strežnika**: Strežnikom omogoča zagotavljanje osnovnih funkcij z orodji, viri in pozivi
- **Vnos odjemalca**: Za pridobivanje uporabniškega vnosa uporablja MRTR (zahteva dodatni vnos); Sampling in Roots ostajata zastareli funkciji za združljivost
- **Obvestila**: Ločujejo naročnine na spremembe, za katere se je treba izrecno odločiti, od napredka, povezanega z zahtevami

#### Ključne funkcije

- **Pogajanje o različici protokola**: Uporablja datumsko različicanje (YYYY-MM-DD) za zagotavljanje združljivosti
- **Odkrivanje zmogljivosti**: Odjemalci lahko v vsaki zahtevi odkrijejo zmogljivosti strežnika in navedejo svoje
- **Eksplicitno stanje aplikacije**: Stanje se naslavlja prek običajnih argumentov, kot je oznaka košarice, ki jo ustvari strežnik, ne pa prek skritih sej protokola; oznaka nikoli ne nadomesti avtorizacije

### Transportna plast

**Transportni sloj** upravlja komunikacijske kanale, okvirje sporočil in avtentikacijo med MCP udeleženci:

#### Podprti transportni mehanizmi

1. **Prenos STDIO**:
   - Uporablja JSON-RPC, ločen z znaki za novo vrstico, na standardnem vhodu/izhodu za neposredno komunikacijo med procesi
   - Primeren za lokalne procese na istem računalniku, ki ne potrebujejo poslušalnika HTTP
   - Pogosto se uporablja za lokalne implementacije strežnikov MCP

2. **Pretočni prenos HTTP**:
   - Za sporočila odjemalca strežniku uporablja HTTP POST  
   - Vrne bodisi JSON bodisi na zahtevo vezan odziv Server-Sent Events (SSE) , tok dogodkov prek HTTP; odjemalci HTTP morajo podpirati oboje
   - Omogoča komunikacijo z oddaljenim strežnikom prek omrežij
   - Za zaščitene oddaljene strežnike uporablja specifikacijo OAuth za avtorizacijo MCP
   - Nima samostojnega toka dogodkov GET; za spremembe, na katere se je naročil odjemalec, se uporablja POST `subscriptions/listen` tok odziva

#### Abstrakcija transporta

Transportni sloj abstraktno loči podrobnosti komunikacije od podatkovnega sloja, kar omogoča enak format sporočil JSON-RPC 2.0 preko vseh transportnih mehanizmov. Ta abstrakcija omogoča aplikacijam brezhibno prehajanje med lokalnimi in oddaljenimi strežniki.

### Varnostni vidiki

Implementacije MCP morajo upoštevati več ključnih varnostnih načel za zagotavljanje varnih, zaupanja vrednih in zaščitenih interakcij v vseh operacijah protokola:

- **Soglasje uporabnika in nadzor**: Uporabniki morajo dati izrecno soglasje, preden se dostopa do katerih koli podatkov ali izvedejo operacije. Imeti morajo jasen nadzor nad tem, kateri podatki se delijo in katera dejanja so odobrena, pri čemer jim morajo intuitivni uporabniški vmesniki omogočati pregledovanje in odobravanje dejavnosti.

- **Zasebnost podatkov**: Uporabniški podatki se smejo razkriti samo z izrecnim soglasjem in morajo biti zaščiteni z ustreznimi nadzornimi mehanizmi dostopa. Implementacije MCP morajo preprečevati nepooblaščen prenos podatkov in zagotavljati ohranjanje zasebnosti pri vseh interakcijah.

- **Varnost orodij**: Poskrbite, da bodo razpoložljiva orodja in njihovi klici vidni, uporabnikom omogočite, da jih zavrnejo, za občutljive ali pomembne operacije pa zahtevajte potrditev. MCP ne zahteva ločenega potrditvenega pogovornega okna za vsak klic. Pooblastitev na strani strežnika je še vedno obvezna, tudi če je gostitelj klic odobril.

To so odgovornosti pri implementaciji, ne jamstva, ki jih zagotavlja že samo
uporaba MCP. Pri HTTP preverite `Origin`, razvojne poslušalnike za lokalni razvoj vežite na
vmesnik povratne zanke in preverjajte pristnost zaščitenih zahtev. Glejte
[zahteve glede varnosti transporta](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http#security-%26-endpoint).

## Primeri kode: ključne komponente

Ti celoviti strežniki stdio ponujajo po eno `add` orodje. Aritmetika poskrbi, da primer ostane
determinističen: ne potrebujete vremenskega API-ja, poverilnic ali računa pri ponudniku modela.
Vsak SDK poskrbi za uokvirjanje sporočil, odkrivanje, metapodatke za posamezne zahteve in ovojnice rezultatov.
Uporabite odjemalca, konfiguriranega za MCP `2026-07-28`, ne pa odjemalca tipa `initialize`, ki je omejen samo na ta način.
To so referenčne izvedbe, ne pa predpogoji za konceptualno
vajo. Za vodeno nastavitev zaženite
[prvo lekcijo o strežniku](../03-GettingStarted/01-first-server/README.md) namesto tega;
zagotavlja okolje in potek dela za testiranje.

### .NET: atributi in vbrizgavanje odvisnosti

Z .NET SDK 10 ustvarite konzolni projekt in dodajte pripete pakete:

```shell
dotnet new console -f net10.0 -n ConceptsServer
cd ConceptsServer
dotnet add package ModelContextProtocol --version 2.4.0
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

Zamenjaj `Program.cs` z:

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(options =>
    options.LogToStandardErrorThreshold = LogLevel.Trace);
builder.Services
    .AddMcpServer(options => options.ProtocolVersion = "2026-07-28")
    .WithStdioServerTransport()
    .WithTools<CalculatorTools>();

await builder.Build().RunAsync();

[McpServerToolType]
public sealed class CalculatorTools
{
    [McpServerTool(Name = "add"), Description("Add two numbers.")]
    public static double Add(double a, double b) => a + b;
}
```

Zgradite z `dotnet build`. Konfigurirajte odjemalca MCP, da zažene `dotnet` z
prevedene datoteke `ConceptsServer.dll` kot pot argumenta. Uporabite prevedeno datoteko DLL
namesto `dotnet run` da izhod gradnje ne more poškodovati stdout.
Atributi opisujejo orodje; generični gostitelj .NET ga registrira in upravlja
zaustavitev strežniškega procesa. Ta abstrakcija gostovanja .NET ni gostitelj UI
opisan prej v lekciji.
Izrecna različica protokola zavrne zastarelo inicializacijo.

Viri: [C# Hitri začetek za SDK v2.4.0](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/samples/QuickstartWeatherServer/Program.cs)
in [možnost različice protokola](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.0/src/ModelContextProtocol.Core/Server/McpServerOptions.cs).

### Java: sodobne funkcije strežnika

Java SDK razdeli sodobni protokol na
`io.modelcontextprotocol.modern`. Funkcija orodja zagotavlja tako operacijo za seznam
kot iskanje po imenu; transport omogoča protokol brez začetnega
rokovanja pri inicializaciji.

Z JDK 25 in Mavenom ustvarite prazen projektni imenik in vanj zapišite naslednje
`pom.xml` :

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
  <modelVersion>4.0.0</modelVersion>
  <groupId>example</groupId>
  <artifactId>concepts-server</artifactId>
  <version>1.0.0</version>
  <properties>
    <maven.compiler.release>25</maven.compiler.release>
    <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
  </properties>
  <build>
    <plugins>
      <plugin>
        <groupId>org.apache.maven.plugins</groupId>
        <artifactId>maven-compiler-plugin</artifactId>
        <version>3.14.1</version>
      </plugin>
    </plugins>
  </build>
  <dependencies>
    <dependency>
      <groupId>io.modelcontextprotocol.sdk</groupId>
      <artifactId>mcp</artifactId>
      <version>2.2.0</version>
    </dependency>
  </dependencies>
</project>
```

Ustvarite `src/main/java` imenike znotraj projekta, nato to shranite kot
`src/main/java/AddServer.java`:

```java
import io.modelcontextprotocol.json.McpJsonDefaults;
import io.modelcontextprotocol.modern.McpSchema.CallToolResult;
import io.modelcontextprotocol.modern.McpSchema.Implementation;
import io.modelcontextprotocol.modern.McpSchema.TextContent;
import io.modelcontextprotocol.modern.McpSchema.Tool;
import io.modelcontextprotocol.modern.server.McpRequestContext;
import io.modelcontextprotocol.modern.server.McpServer;
import io.modelcontextprotocol.modern.server.McpSyncResponse;
import io.modelcontextprotocol.modern.server.feature.McpSyncTool;
import io.modelcontextprotocol.modern.server.feature.McpSyncToolRepository;
import io.modelcontextprotocol.modern.server.feature.ToolsFeature;
import io.modelcontextprotocol.modern.server.feature.ToolsPage;
import io.modelcontextprotocol.modern.server.transport.StdioMcpTransport;
import java.util.List;
import java.util.Map;

public class AddServer {
    public static void main(String[] args) {
        var definition = Tool.builder("add", Map.of(
                "type", "object",
                "properties", Map.of("a", Map.of("type", "number"),
                                     "b", Map.of("type", "number")),
                "required", List.of("a", "b"),
                "additionalProperties", false))
                .description("Add two numbers.").build();
        var add = McpSyncTool.of(definition, (context, request) -> {
            double a = ((Number) request.arguments().get("a")).doubleValue();
            double b = ((Number) request.arguments().get("b")).doubleValue();
            return McpSyncResponse.result(CallToolResult.builder()
                    .addContent(TextContent.builder(Double.toString(a + b)).build())
                    .build());
        });
        var tools = new McpSyncToolRepository() {
            public ToolsPage list(McpRequestContext context, String cursor) {
                return ToolsPage.of(List.of(definition));
            }
            public McpSyncTool find(McpRequestContext context, String name) {
                return "add".equals(name) ? add : null;
            }
        };
        var server = McpServer.builder()
                .serverInfo(Implementation.builder("Concepts", "1.0.0").build())
                .supportedVersions(List.of("2026-07-28"))
                .feature(ToolsFeature.ofSync(tools)).build();
        var transport = new StdioMcpTransport(server, McpJsonDefaults.getMapper());
        try {
            transport.start().block();
        } finally {
            transport.closeGracefully().block();
            server.closeGracefully();
        }
    }
}
```

Zgradite razred in kopirajte njegove izvajalne odvisnosti:

```shell
mvn -B -ntp compile dependency:copy-dependencies
```

Nastavite odjemalca za zagon `java` z argumenti `-cp`,
`target/classes;target/dependency/*`, in `AddServer`, z uporabo projektnega
imenika kot njegovega delovnega imenika. V Linuxu in macOS uporabite `:` namesto
`;` kot ločilo classpatha. Funkcija preveri argumente, preden se
izvede obravnavalnik. Proces ohranite aktiven z `start().block()` dokler se stdin ne zapre.

Za projekt Java, ki temelji na ogrodju, in navodila za gradnjo uporabite
[prvo strežniško rešitev Java](../03-GettingStarted/01-first-server/solution/java/README.md).
Viri: [sodobni testni primerek strežnika stdio](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-test/src/test/java/io/modelcontextprotocol/modern/client/StdioTestServer.java)
in [preverjena funkcija orodja](https://github.com/modelcontextprotocol/java-sdk/blob/v2.2.0/mcp-core/src/main/java/io/modelcontextprotocol/modern/server/feature/ToolsFeature.java).

### Python: namigi za tipe in dekoratorji

Uporabite Python 3.13.17 in uradni `mcp` paket, ne pa ločenega
tretjeosebnega `fastmcp` paketa:

```shell
python -m venv .venv
python -m pip --python .venv install "mcp==2.3.0"
```

Zaženite namestitveni ukaz z novejšo različico pip, ki podpira `--python`, ali
aktivirajte `.venv` in zaženite `python -m pip install "mcp==2.3.0"`.
Shranite to kot `server.py`:

```python
from mcp.server import MCPServer

mcp = MCPServer("Concepts", version="1.0.0")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


if __name__ == "__main__":
    mcp.run(transport="stdio")
```

Konfigurirajte odjemalca tako, da zažene tolmač Pythona v navideznem okolju
z absolutno `server.py` potjo. Namigi za tipe tvorijo shemo argumentov;
dekorator registrira funkcijo. Ta strežnik podpira sodobne zahteve;
SDK podpira tudi starejše odjemalce, zato svojega odjemalca izrecno konfigurirajte za
`2026-07-28` pri preverjanju te lekcije.

Vir: [minimalni strežnik Python SDK v2.3.0](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/docs_src/index/tutorial001.py)
in [implementacija strežnika](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/server/mcpserver/server.py).

### JavaScript: sheme in tovarna strežnikov

Uporabite Node.js 26.14.0. V praznem imeniku namestite modularni strežniški
paket in Zod:

```shell
npm init -y
npm install --save-exact @modelcontextprotocol/server@2.4.0 zod@4.6.7
```

Shranite to kot `server.mjs` (končnica `.mjs` omogoča module ES):

```javascript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
  const server = new McpServer({ name: "Concepts", version: "1.0.0" });
  server.registerTool(
    "add",
    {
      description: "Add two numbers.",
      inputSchema: z.object({ a: z.number(), b: z.number() })
    },
    ({ a, b }) => ({
      content: [{ type: "text", text: String(a + b) }]
    })
  );
  return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

Odjemalca konfigurirajte tako, da zažene `node` z absolutno `server.mjs` pot.
`registerTool` poveže validirano shemo z njeno implementacijo.
`serveStdio` izbere sodobno vedenje pri streženju; neposredna povezava strežnika z
`StdioServerTransport` je zastarel način uporabe tega SDK-ja, tudi če je različica
konfigurirana. `legacy: "reject"` preprečuje nenameren preklop na rezervno možnost.

Viri: [primeri registracije za TypeScript SDK v2.4.0](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.examples.ts)
in [sodobna vstopna točka stdio](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/serveStdio.ts).

### Preizkusite isto operacijo v različnih jezikih

Če ste že konfigurirali sodoben odjemalec, pošljite `server/discover`, nato `tools/list`, in pokličite `add`
z `{"a": 2, "b": 3}`. Rezultat bi moral predstavljati `5`. SDK-ji lahko ovijejo
primitivni rezultat drugače, zato preglejte `content` in, če je na voljo,
`structuredContent` namesto da bi predpostavljali, da vsak SDK vrne enako besedilo.
Pošljite tudi neštevilski argument in preverite, ali je zavrnjen, namesto da bi ustvaril
uspešno vsoto. Preverite podprte različice, ki jih odkrije mehanizem za odkrivanje, in dejanske metapodatke zahteve:
sam zagnan proces ne dokazuje, kateri protokol uporablja.

Vsi štirje vgrajeni strežniki uporabljajo stdio in čakajo na vhodne podatke odjemalca; če enega zaženete v
običajnem terminalu, ne izpiše odgovora v klepetu. stdout uporabljajte izključno
za sporočila MCP, stderr pa za diagnostiko. Če odjemalec ne more zagnati
strežnika, preverite izvršno datoteko in absolutno pot do skripta ali DLL-ja, njegov
delovni imenik in nameščeno različico SDK-ja. Če odkrivanje ne uspe, preverite, ali
odjemalec uporablja `2026-07-28` namesto starejšega rokovanja pri inicializaciji.
Preglejte stderr strežnika, namesto da bi predpostavljali, da se delujoč proces
odziva. Za vodenega odjemalca glejte
[lekcijo o odjemalcu](../03-GettingStarted/02-client/README.md).

## Varnost in avtorizacija

MCP vsebuje več vgrajenih konceptov in mehanizmov za upravljanje varnosti in pooblastil v celotnem protokolu:

1. **Nadzor dovoljenj za orodja**:  
  Odjemalci lahko za vsako zahtevo ali potek dela določijo, katera orodja lahko uporablja model.
  To zmanjša nenamerno izpostavljenost modelu, vendar ne gre za strežniški nadzor
  dostopa. Strežnik mora klicatelja neodvisno avtorizirati pri vsaki zahtevi.

2. **Preverjanje pristnosti**:  
  Zaščiteni oddaljeni strežniki upoštevajo specifikacijo za avtorizacijo OAuth v MCP.
  Preverjajte žetone Bearer za predvideni vir in razlikujte med
  preverjanjem pristnosti (kdo kliče) in avtorizacijo (kaj sme početi).

3. **Preverjanje veljavnosti**:  
  Vsako orodje določa pričakovane tipe in omejitve, strežnik pa mora preveriti
  argumente pred izvedbo. Samo preverjanje sheme ne prepreči napadov z vbrizgavanjem:
  uporabljajte parametrizirane poizvedbe v podatkovnih bazah, varne API-je za podprocese in izrecne
  omejitve poti v implementaciji.

4. **Omejevanje hitrosti**:  
  Da preprečijo zlorabe in zagotovijo pravično uporabo strežniških virov, lahko strežniki MCP
  omejujejo hitrost klicev orodij in dostopa do virov. Omejitve hitrosti je mogoče
  uveljavljati za posameznega uporabnika, poverilnico ali operacijo oziroma globalno.

S kombiniranjem teh mehanizmov MCP zagotavlja varen temelj za integracijo jezikovnih modelov z zunanjimi orodji in viri podatkov, hkrati pa uporabnikom in razvijalcem omogoča fin nadzor nad dostopom in uporabo.

## Sporočila protokola in potek komunikacije

MCP komunikacija uporablja strukturirana **JSON-RPC 2.0** sporočila za omogočanje jasnih in zanesljivih interakcij med gostitelji, odjemalci in strežniki. Protokol definira specifične vzorce sporočil za različne vrste operacij:

### Osnovne vrste sporočil

#### Metapodatki zahteve in odkrivanje

- **Metapodatki za vsako zahtevo**: Vsaka `2026-07-28` zahteva je samostojna.
  Različica protokola in zmožnosti odjemalca v `_meta` sta obvezni. Odjemalčeva
  identiteta (`clientInfo`) je priporočilo SHOULD: primeri v tem tečaju jo pošiljajo kot
  konvencijo in sprejemajo zahteve brez nje. Vse tri so samodeklarirane
  trditve odjemalca, ne avtentikacija; zahteve nikoli ne avtorizirajte na podlagi
  njih. Korak `identity-is-optional` v
  [3.17 zapis izmenjave na žici](../../../03-GettingStarted/17-stateless-core/wire-transcript.json)
  to preizkuša.
- **`server/discover` Zahteva**: Pridobi podprte različice protokola, strežnikovo
  identiteto, zmožnosti in razširitve, ko jih odjemalec potrebuje.
- **Glave Streamable HTTP**: Zahteve HTTP vključujejo `MCP-Protocol-Version` in
  `Mcp-Method`; `tools/call`, `resources/read`, in `prompts/get` vključujejo tudi
  `Mcp-Name`, kar se ujema z vsebino telesa `name` ali vira `uri`. Glava protokola
  se mora ujemati z metapodatki o različici v telesu.

Ta `initialize`/`notifications/initialized` rokovanje in ID-ji sej na ravni protokola spadajo
v prejšnje različice protokola in niso del MCP-ja `2026-07-28`.

#### Sporočila za odkrivanje

- **Zahteva `tools/list`**: Odkrije na voljo stojata orodja na strežniku
- **Zahteva `resources/list`**: Navede na voljo vire (podatkovne vire)
- **Zahteva `prompts/list`**: Pridobi na voljo predloge pozivov

#### Sporočila o izvajanju

- **Zahteva `tools/call`**: Izvede določeno orodje z danimi parametri
- **Zahteva `resources/read`**: Pridobi vsebino določenega vira
- **Zahteva `prompts/get`**: Pridobi predlogo poziva z izbirnimi parametri

#### Zahteve za uporabniški vnos na strani odjemalca

- **`elicitation/create`**: Strežnik zahteva uporabniški vnos prek odjemalskega
  vmesnika med obdelavo zahteve odjemalca.
- **`sampling/createMessage`**: Opustjena strežniška zahteva za dokončanje LLM.
- **`roots/list`**: Opustjena strežniška zahteva za korenine datotečnega sistema odjemalca.

Po specifikaciji `2026-07-28` strežniške zahteve vnosa odjemalcu uporabljajo vzorec `InputRequiredResult`
z večkratnimi krožnimi odgovori namesto vztrajanja seje.

#### Obvestilna sporočila

Obvestila o spremembah zahtevajo podprto `subscriptions/listen` zahtevo z
ustreznim filtrom za izrecno vključitev in potrditvijo. Ne oddajajo se
vsem povezanim odjemalcem:

- **`notifications/tools/list_changed`**: Strežnik sporoča odjemalcu spremembe orodij
- **`notifications/resources/list_changed`**: Strežnik sporoča odjemalcu spremembe virov  
- **`notifications/prompts/list_changed`**: Strežnik sporoča odjemalcu spremembe pozivov

Vezano na zahtevo `notifications/progress` zahteva žeton napredka od
odjemalca in ostane povezano z izvorno zahtevo, ne pa s tokom
naročnin za spremembe. Dokončani, predpomnljivi rezultati odkrivanja, seznama in
branja virov zahtevajo `ttlMs` in `cacheScope`; uporabite navedeno
svežino ter zasebne predpomnilnike ločite glede na kontekst avtorizacije, ne zgolj glede na
uporabnika. Ne predpomnite vmesnih rezultatov MRTR ali rezultatov ponovnih poskusov, ki vsebujejo
`inputResponses` ali `requestState`.
[naročnine](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
in [predpomnjenje](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/caching).

### Struktura sporočila

Vsa sporočila MCP sledijo formatu JSON-RPC 2.0 z:

- **Sporočila zahtev**: Vključujejo `id` in `method`; sodobne zahteve MCP zahtevajo tudi `params._meta`, čeprav osnovni JSON-RPC obravnava `params` kot neobvezno
- **Sporočila odgovorov**: Vključujejo `id` in bodisi `result` bodisi `error`  
- **Sporočila obvestil**: Vključujejo `method` in neobvezno polje `params` (brez `id` ali pričakovanega odgovora)

Tudi objekti uspešnih rezultatov zahtevajo `resultType`: `"complete"` za končni
rezultat ali `"input_required"` za vmesni rezultat MRTR. Manjkajoči
`resultType` obravnavajte kot `"complete"` le pri strežniku s starejšo različico protokola
različico; strežnik z dne 2026-07-28 to MORA poslati. Odjemalec MORA obravnavati
`resultType` vrednost, ki je ne prepozna, kot neveljavno. Napake protokola
uporabljajo JSON-RPC `error`; napaka pri izvajanju orodja pa je lahko namesto tega dokončan
rezultat orodja z `isError: true`. Nobenega od njiju ne obravnavajte kot uspešen izhod.

Ta strukturirana komunikacija zagotavlja zanesljive, sledljive in razširljive interakcije, ki podpirajo napredne scenarije, kot so posodobitve v realnem času, verižna uporaba orodij in robustno ravnanje z napakami.

### Razširitev za opravila

V MCP `2026-07-28` je Tasks uradna razširitev, ne eksperimentalna
osnovna funkcija. Uporablja prenovljen življenjski cikel `tasks/get`, `tasks/update` in
`tasks/cancel`; `tasks/list` je bil odstranjen. Eksperimentalni
API Tasks iz `2025-11-25` ni združljiv nazaj s to razširitvijo. Glej
[Kaj se je spremenilo v MCP: Specifikacija 2026-07-28](./mcp-2026-07-28.md).

**Tasks** zagotavljajo trajne ovojnice za izvajanje z odloženim pridobivanjem rezultatov in
spremljanjem stanja:

- **Dolge operacije**: Spremljajo drage izračune, avtomatizirane poteke dela in paketno obdelavo
- **Odloženi rezultati**: Preverjajo stanje naloge in pridobivajo rezultate, ko se operacije zaključijo
- **Spremljanje stanja**: Nadzorujejo napredek naloge skozi definirane faze življenjskega cikla
- **Večstopenjske operacije**: Podpirajo kompleksne delovne tokove, ki presegajo več interakcij

Tasks ovijajo standardne zahteve MCP, da omogočijo asinhrone vzorce izvajanja za operacije, ki se ne morejo takoj zaključiti.

## Ključne ugotovitve

- **Arhitektura**: MCP uporablja arhitekturo odjemalec–strežnik, v kateri gostitelji upravljajo več povezav odjemalcev s strežniki
- **Udeleženci**: Ekosistem vključuje gostitelje (aplikacije umetne inteligence), odjemalce (protokolarne povezovalnike), in strežnike (ponudnike zmogljivosti)
- **Transportni mehanizmi**: Komunikacija podpira stdio (lokalno) in Streamable
  HTTP (oddaljeno); `2026-07-28` odpravlja samostojni tok dogodkov GET
- **Temeljni gradniki**: Strežniki izpostavljajo orodja (izvršljive funkcije), vire (podatkovne vire), in pozive (predloge)
- **Gradniki odjemalca**: Elicitation podpira uporabniški vnos, medtem ko Sampling in
  Roots sta ohranjena zgolj kot zastareli funkciji za združljivost
- **Razširitve**: Uradna razširitev Tasks zagotavlja trajno izvajanje
  ovojnice za dolgotrajne operacije
- **Temelj protokola**: Zgrajen je na JSON-RPC 2.0 z različicanjem na podlagi datuma
  (trenutno: `2026-07-28`)
- **Zmožnosti v realnem času**: Podpira naročnine na spremembe z izrecno prijavo in obvestila o napredku, vezana na posamezne zahteve
- **Varnost na prvem mestu**: Izrecno soglasje uporabnika, varstvo zasebnosti podatkov in varen prenos so temeljne zahteve

## Vaja

Vadite brez nameščanja česar koli:

1. Uporabnik prosi pomočnika, naj sešteje 2 in 3. Določi gostitelja, odjemalca, strežnik,
   orodje, vhod in rezultat v tem primeru.
2. Poimenuj eno dejanje, ki naj ga gostitelj izvede pred klicem orodja s pomembnimi posledicami.
3. Zasnuji orodje, uporabno na tvojem področju. Zapiši njegovo ime, vhodne parametre,
   pričakovani izhod in okoliščine, v katerih bi ga model lahko predlagal.

**Preverite svoje delo:** Aplikacija pomočnika je gostitelj, njena komponenta MCP
je odjemalec, program kalkulatorja pa strežnik. Njegovo `add` orodje
prejme `2` in `3` ter vrne `5`. Gostitelj bi moral prikazati dejanje in vprašati
za potrditev, kadar je občutljivo ali ima pomembne posledice; strežnik mora
še vedno odobriti zahtevo. Odgovor vašega lastnega orodja se bo razlikoval.

---

## Kaj sledi

Nadaljujte do [revizije z dne 2026-07-28](./mcp-2026-07-28.md) da boste razumeli
trenutni model zahtev in prepoznali starejše primere. Nato izdelajte
[prvi strežnik](../03-GettingStarted/01-first-server/README.md).
[lekcija o varnosti](../02-Security/README.md) sledi uvodnemu praktičnemu
zaporedju.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->