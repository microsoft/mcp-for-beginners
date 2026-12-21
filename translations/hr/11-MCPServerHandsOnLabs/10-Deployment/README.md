# Strategije implementacije

Ova je lekcija namijenjena za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Koristite CPython **3.13.17**, **mcp 2.3.0**, i neobavezni Inspector **2.18.0**.
U ovoj se fazi pakira [zajednička lokalna aplikacija](../solution/README.md), a zatim se
definira zasebna vježba prihvaćanja za udaljenu implementaciju.
Odvojite 45–90 minuta, ne računajući postavljanje i dodjelu resursa. Najprije pročitajte
[testiranje](../08-Testing/README.md) . Za izradu neobavezne slike potreban je
Docker; za stvarni pristup bazi podataka potrebna je vježba 04. Udaljena implementacija koncepcijska je
vježba koja zahtijeva dodatnu implementaciju i odobrene resurse Azurea.

## Ciljevi učenja

- Pakirati poslužitelj višefaznom izgradnjom spremnika.
- Planirati implementaciju u Azure Container Apps uz sigurno umrežavanje.
- Konfigurirati dostupnost i oporavak PostgreSQL-a.
- Osmisliti cjevovode implementacije i uvjete za promicanje.
- Skalirati na temelju izmjerenih ograničenja resursa.
- Nadzirati implementacije i uvježbati vraćanje na prethodnu verziju.

## Pakiranje aplikacije stdio

Pročitajte [Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) i
[.dockerignore](../../../../11-MCPServerHandsOnLabs/solution/.dockerignore). Izgradnja koristi CPython 3.13.17,
instalira izravne ovisnosti sa zaključanim verzijama u virtualno okruženje faze izgradnje,
a u završnu sliku koja nije root kopira samo izvorni kod za izvođenje. Iz nje izostavlja `.env`,
testne datoteke, predmemorije i lokalno virtualno okruženje.

Pokrenite `solution`, na računalu na kojem ste odlučili instalirati Docker:

```powershell
docker build --tag zava-mcp:lab .
docker run --rm --interactive --env DATABASE_URL --env ALLOWED_STORES zava-mcp:lab
```

Druga je naredba proces stdio koji čeka MCP klijent. Ne
izlaže priključak niti stvara HTTP uslugu. Neka ga kompatibilni host pokrene
`docker run --rm --interactive` uz prosljeđivanje varijabli okruženja ili mu proslijedite zahtjeve
putem testnog klijenta. Nemojte koristiti pseudo-TTY jer može narušiti uokvirivanje stdio prometa.

Ruta do baze podataka mora biti dostupna **iz spremnika**; spremnik
`localhost` nije PostgreSQLov slušatelj na hostu. Koristite odobrenu privatnu
vezu i pravilnu konfiguraciju TLS-a. Nemojte izložiti zajedničku bazu podataka
na svim sučeljima samo da bi se primjer mogao povezati.

Prodajna/shema/i alati za provjeru stanja ne trebaju vjerodajnice pružatelja. Pretraživanje u spremniku
dodatno zahtijeva odobrenu neinteraktivnu vjerodajnicu Entra ili
upravljani identitet na odgovarajućem hostu. Prijava Azure CLI-ja na računalu razvojnog programera
ne prenosi se automatski u sliku. Nikad ne ugrađujte vjerodajnice u slojeve.

Izgradite, pokrenite i skenirajte spremnik u svom okruženju. Sintaktički ispravan
Dockerfile ne dokazuje da osnovna slika, binarne distribucije ni mreža spremnika
rade na svakoj platformi.

## Osmislite udaljenu implementaciju u Container Apps

Azure Container Apps očekuje radno opterećenje sa slušateljem/za ulazni promet; proces stdio
nije mrežni poslužitelj. Nemojte implementirati ovu sliku iza javnog ulaznog prometa i
nazivati je funkcionalnom MCP krajnjom točkom. **Ulazni promet** jest ruta kojom mrežni
zahtjevi ulaze u uslugu; **slušatelj** prihvaća te zahtjeve na priključku.

Za vježbu proširenja za udaljeni pristup najprije implementirajte i testirajte
[granicu HTTP autorizacije](../02-Security/README.md#design-a-remote-http-authorization-boundary).
Upotrijebite aktualnu aplikaciju bez stanja Streamable HTTP iz službenog SDK-a s identitetom
ograničenim na zahtjev. Ostavite metapodatke autorizacije javnima, kako se zahtijeva, zaštitite rute alata
i provjeravajte Host/i Origin na odgovarajućem sloju. Nemojte koristiti afinitet
veze, sesijski kolačić ni globalni identifikator klijenta instance za prenošenje ovlasti.

Koristeći odobrene alate Azurea i pregledani predložak infrastrukture:

1. Odaberite namjeravanu pretplatu/grupu resursa, regiju, privatnu mrežu,
   registar i proračun. Pregledajte predložene promjene prije stvaranja resursa.
1. Izradite/i skenirajte sliku za proširenje autentificiranog HTTP-a; zabilježite njezin nepromjenjivi
   sažetak, razrješenje ovisnosti, reviziju izvornog koda i dokaze o protokolu.
1. Dodijelite PostgreSQL Flexible Server uz privatnu povezivost i TLS,
   omogućite odobrenu verziju proširenja pgvector te odvojite identitete za dodjelu resursa,
   unos podataka i izvođenje samo za čitanje.
1. Konfigurirajte upravljani identitet za pristup Azure OpenAI i reference na tajne za
   sve preostale vjerodajnice. Ne pohranjujte nizove za povezivanje u sustav kontrole verzija.
1. Konfigurirajte slušatelj Container Apps/ciljni priključak, izričita pravila ulaznog prometa,
   vremenska ograničenja zahtjeva, ograničenja resursa i metapodatke poslužitelja autorizacije.
1. Implementirajte u ograničeno okruženje za pripremu i izvršite testove protokola, tokena,
   Origin/Hosta, izolacije klijenata, otkazivanja i neuspjeha ovisnosti.
1. Promovirajte samo nakon uspješnog prolaska tih provjera; zadržite prethodnu sliku/i konfiguraciju
   za vraćanje na prethodnu verziju. Uklonite neiskorištene resurse vježbe prema odobrenom postupku.

To su zadaci vođeni od strane operatera, a ne izvršene naredbe za dodjelu resursa ni
predložak infrastrukture spreman za produkciju. Zadani laboratorijski testovi ne stvaraju
resurse Azurea niti implementaciju koja se naplaćuje.

## Ograničite skaliranje i osigurajte dostupnost

Ukupan potencijalni broj veza izračunajte kao **broj replika pomnožen s najvećom veličinom skupa veza**,
uz ostavljenu rezervu za administraciju, migracije i unos podataka. Skalirajte na temelju
izmjerenog istodobnog opterećenja, čekanja u skupu veza, latencije i kvote pružatelja, a ne samo
broja CPU jezgri. Izbjegavajte oluje ponovnih pokušaja nakon ograničavanja zahtjeva pružatelja ili prebacivanja baze podataka u slučaju pogreške.

Omogućite PostgreSQLovu visoku dostupnost koju zahtijeva organizacija (HA),
oporavak na određeni trenutak,
prozor održavanja i zadržavanje sigurnosnih kopija. Testirajte vraćanje i prebacivanje u slučaju pogreške
na stvarnom razredu usluge; visoka dostupnost ne jamči ispravnost aplikacije.
Transakcije aplikacije samo za čitanje i dalje zahtijevaju sigurna pravila ponovnih pokušaja i
otkazivanja.

## Definirajte cjevovod implementacije

Upotrijebite CI za instalaciju/i testiranje aplikacije, raščlanjivanje SQL-a/i konfiguracije, izgradnju i skeniranje
slike te objavljivanje nepromjenjivog artefakta. Implementaciju zadržite u zaštićenoj fazi
s izričitim odobrenjem okruženja, ograničenim identitetom i kriterijima za vraćanje na prethodnu verziju.
Nemojte prosljeđivati zaštićene tajne zadacima koji pokreću nepouzdan kod.

Nakon implementacije nadzirite stopu pogrešaka alata, latenciju p95, čekanje u skupu veza baze podataka,
ograničavanje zahtjeva pružatelja i odbijanja zbog izolacije pohrane. Ponovno provjerite reviziju protokola
na stvarnom ulaznom sučelju; lokalni test SDK-a ne dokazuje ponašanje pristupnika.

## Vježba

Zabilježite prihvaćanje implementacije u okruženju za pripremu: reviziju izvornog koda, sažetak
slike, postavke usluge, izdavatelja autentifikacije/publiku/opsege, ulogu baze podataka, replike
i ograničenja veza, izvršene negativne testove, dokaze o vraćanju i odgovornu osobu za
vraćanje na prethodnu verziju. Nemojte opisivati implementaciju kao spremnu za produkciju dok
se ne dovrše sve potrebne provjere.

Provjerite razumijevanje: isporučena slika komunicira putem stdio i nema
HTTP slušatelja. Sam javni ulazni promet ne može je pretvoriti u autentificirani MCP poslužitelj.

## Izborno: izvršite isti poziv na dvije stvarne replike

[Izvršite isti poziv na dvije stvarne replike](two-replicas/README.md) (45–60 min)
pokreće dva zasebna procesa poslužitelja iza proxyja s kružnom raspodjelom zahtjeva i jednim
zajedničkim spremištem. Ponovno pokrećete repliku usred niza, sigurno ponavljate pokušaj s
ključem operacije, pratite jedan W3C trag kroz obje replike i pretvarate izmjerene
vrijednosti u ulazne podatke za izračun troškova. Predložak za Azure Container Apps nije obvezan i
ima ograničen proračun; provjere za ocjenjivanje izvode se lokalno.

## Što ste naučili

Pakiranje, posluživanje preko mreže, autentifikacija i rad u oblaku različiti su
zadaci. [Prethodno: integracija s VS Codeom](../09-VS-Code/README.md) |
[Sljedeće: nadzor](../11-Monitoring/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->