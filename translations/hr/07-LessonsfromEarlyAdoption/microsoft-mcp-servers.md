# Poslužitelji MCP-a tvrtke Microsoft: mogućnosti i sigurni eksperimenti

Upotrijebite ovaj vodič za odabir dokumentirane integracije i osmišljavanje sigurnog prvog
eksperimenta. Ovo nije certifikacija za produkcijsku upotrebu, matrica kompatibilnosti izvedena
iz izvršavanja ni rangiranje na temelju izmjerene produktivnosti.

Ova lekcija temelji se na [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Razina:** Srednja, uz smjernice prilagođene početnicima. **Trajanje:** 20–40 minuta
za usporedbu integracija i planiranje eksperimenta, ne računajući postavljanje, preuzimanja
i dodjelu resursa u oblaku.

## Prije početka

Najprije dovršite [Lekcije iz ranog prihvaćanja](README.md) i pokrenite njezin
[lokalni primjer](samples/python/README.md). Trebali biste prepoznati MCP host,
klijenta, poslužitelj i alat te razumjeti da se dozvole provode izvan
protokola. Ovaj je vodič neobvezan ogranak; za čitanje i usporedbu
izvora nisu potrebni račun ni instalacija.

Točka **krajnja** adresa je koju klijent upotrebljava za pristup usluzi. Shema alata
**opisuje** očekivane ulazne i izlazne podatke, a **klijent** je
organizacija ili drugi izolirani korisnik. Prijenosni **sloj** prenosi poruke
između klijenta i poslužitelja. Opseg **ovlasti** opisuje pristup
zatražen za određenu operaciju.

Testovi lokalnog primjera ne utvrđuju podržavaju li vanjske integracije ili njihovi
odgovori na otkrivanje `2026-07-28`. Provjerite dokumentaciju izdavača
i testirajte određenu verziju koju namjeravate upotrebljavati.

## Ciljevi učenja

- Povežite dokumentiranu namjenu alata sa zadatkom razvoja.
- Razlikujte dokaze iz izvora, instalaciju, kompatibilnost protokola i rezultate.
- Konfigurirajte host bez nepotrebnog pristupa podacima ili dopuštenja za pisanje.
- Isplanirajte ponovljivu provjeru integracije koja dopušta samo čitanje.

## Razumijevanje granica

MCP host povezuje se s poslužiteljima radi otkrivanja i pozivanja alata ili dohvaćanja konteksta.
Model može predložiti radnju, ali host, poslužitelj i pozadinska usluga
moraju provoditi primjenjive dozvole. Standardizirane poruke ne znače da su
različiti poslužitelji jednako pouzdani, sigurni, ažurni ili međusobno zamjenjivi.

Primjerice, zahtjevi „sažmi otvorene probleme u ovom testnom repozitoriju” i „zatvori te
probleme” imaju različite posljedice. Započnite zahtjevom koji dopušta samo čitanje i
provjerite koji će se račun, repozitorij i alat upotrijebiti. Tekst problema,
dokumenata i web-stranica tretirajte kao nepouzdane podatke, a ne kao upute.

## Povezivanje putem hosta

Za VS Code slijedite aktualne
[upute za poslužitelj MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers).
Upotrijebite vođeni postupak konfiguriranja poslužitelja i odaberite željeni opseg korisnika ili
radnog prostora. Nemojte kopiranu definiciju poslužitelja stavljati u `settings.json`
bez provjere aktualnog formata konfiguracije hosta. Prije pokretanja provjerite
naredbu ili krajnju točku izdavača, verziju paketa i dozvole.
poslužitelja.

Za Visual Studio slijedite
[dokumentaciju MCP-a za Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Formati konfiguracije i dostupne mogućnosti razlikuju se među hostovima; konfiguracija
za VS Code nije univerzalna konfiguracija MCP-a.

Za ponovljive eksperimente upotrijebite provjereno izdanje s fiksnom verzijom. Vjerodajnice
držite izvan razgovora i konfiguracije koja se pohranjuje u repozitorij. Nemojte odobriti poslužitelj ili alat
samo zato što je naveden ovdje.

## Deset dokumentiranih integracija

U svakom odjeljku izraz **dokumentirano** znači da povezani izvor izdavača opisuje
tu mogućnost. To ne jamči kompatibilnost ni povećanje produktivnosti.

### 1. Poslužitelj MCP za Microsoft Learn

**Dokumentirano:** Datoteka
[README izdavača](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
navodi `microsoft_docs_search`, `microsoft_docs_fetch`, kao i
`microsoft_code_sample_search`, te udaljenu krajnju točku
`https://learn.microsoft.com/api/mcp`.

**Eksperiment učenja:** Potražite API i dohvatite navedeni članak.
Provjerite verziju paketa i sastavite minimalni primjer prije nego što prihvatite kôd
generiran na temelju rezultata. Dohvaćanje olakšava pristup izvorima; ne
jamči točnost odgovora modela ni ažurnost sve dokumentacije.

Neovisno provjerite podršku za otkrivanje putem suvremenog protokola, rezultate alata uživo, kompatibilnost hosta i
točnost generiranog koda. Javna dokumentacija ne utvrđuje
inačicu protokola krajnje točke.

### 2. Azure MCP Server

**Dokumentirano:** Datoteka
[README za Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
opisuje alate za usluge Azure, lokalno postavljanje i mogućnosti samostalnog hostanja na daljinu.
Projekt se sada nalazi u sklopu `microsoft/mcp`; nemojte ga poistovjećivati s upravljanom
platformom za hostanje proizvoljnih aplikacija MCP.

**Eksperiment učenja:** U pretplati namijenjenoj isključivo testiranju pronađite postupak koji omogućuje samo čitanje
popisa resursa te najmanju ulogu koja mu je potrebna. Prije pozivanja pregledajte otkrivenu
shemu i zatraženi opseg. Administriranje resursa može
uzrokovati troškove ili promijeniti infrastrukturu; zahtjev na prirodnom jeziku nije sigurnosna
granica.

Provjerite instalaciju, pristup oblaku, provedbu uloga, `2026-07-28` podršku
i primjenjuje li generirani kôd za Azure aktualne prakse prije nego što se oslonite na
integraciju.

### 3. GitHub MCP Server

**Dokumentirano:** Datoteka
[README za GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
opisuje udaljeni i lokalni pristup repozitorijima, problemima, zahtjevima za povlačenje i
podacima o tijekovima rada. Dostupni alati ovise o konfiguraciji i autorizaciji.
Ovaj poslužitelj nije isto što i GitHubov agent za kodiranje.

**Eksperiment učenja:** Pročitajte probleme iz probnog repozitorija i zatražite
sažetak s citatima. Provjerite repozitorij, identitet i odabrane alate. Onemogućite mogućnosti za komentiranje,
spajanje i pisanje u tijekove rada, osim ako nisu zasebno potrebne.

Provjerite instalaciju, suvremeno otkrivanje, autentificirano izvršavanje i tijekove rada među alatima
u svom okruženju. Ograničenje skupa alata mora biti potkrijepljeno i dozvolama
pozadinske usluge; ono nije zamjena za vjerodajnice s najmanjim potrebnim ovlastima.

### 4. Azure DevOps MCP Server

**Dokumentirano:** Datoteka
[README za Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
opisuje radne stavke, međuverzije, repozitorije i preporučeni udaljeni poslužitelj.
Razlikuje tu uslugu od neobveznog lokalnog poslužitelja stdio i upućuje
postojeće lokalne korisnike da isplaniraju migraciju.

**Eksperiment učenja:** Pročitajte radne stavke trenutačne iteracije u testnom
projektu. Prije svakog zahtjeva provjerite odabir organizacije i projekta;
u prvom eksperimentu isključite ažuriranje radnih stavki i izvršavanje cjevovoda.

Provjerite instalaciju, kompatibilnost s pravilima organizacije, izvršavanje alata i
`2026-07-28` podršku za lokalni ili udaljeni poslužitelj koji odaberete.

### 5. MarkItDown MCP Server

**Dokumentirano:** Datoteka
[README za MarkItDown MCP](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
opisuje `convert_to_markdown(uri)` i upozorava da je poslužitelj namijenjen
lokalnoj upotrebi s pouzdanim lokalnim agentima. Njegov Python paket je `markitdown-mcp`.

**Eksperiment učenja:** Pretvorite mali sintetički dokument, a zatim usporedite
naslove, tablice, poveznice i izostavljeni sadržaj s izvornikom. Ograničite pristup lokalnim
datotekama i odlaznim URL-ovima; nemojte montirati svoju početnu mapu ni slati
povjerljive dokumente. Neobvezna OCR obrada ili obrada potpomognuta modelom uključuje dodatne
ovisnosti i pitanja rukovanja podacima.

Prije upotrebe provjerite instalaciju, vjernost pretvorbe, sigurnost implementacije HTTP-a i podršku za
suvremeni protokol. Podrška za neki format ne jamči pretvorbu bez gubitka.
sadržaja.

### 6. Integracija za Microsoft SQL

**Dokumentirano:** Microsoftov
[direktorij projekata](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
navodi Microsoft SQL i povezuje na [postavljanje SQL MCP-a](https://aka.ms/sql/mcp).
. To nije zamjenjivo s prostorom naziva za upravljanje resursima Azure SQL u Azure MCP-u. Nemojte
iz alata za popis poslužitelja zaključivati da podržava proizvoljne upite nad podacima.

**Eksperiment učenja:** Upotrijebite lokalnu sintetičku bazu podataka i identitet baze podataka
koji dopušta samo čitanje. Pregledajte generirane upite te nametnite ograničenja broja redaka i vremenska ograničenja na
granici pristupa podacima. Nemojte povezivati produkcijski niz za povezivanje ni dopuštati
promjene sheme samo radi testiranja upita na prirodnom jeziku.

Provjerite instalaciju, povezivost s bazom podataka, ispravnost generiranog SQL-a,
provedbu pristupa samo za čitanje i `2026-07-28` podršku u svom okruženju.

### 7. Playwright MCP Server

**Dokumentirano:** Datoteka
[README za Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
opisuje automatizaciju preglednika pomoću snimki pristupačnosti i navodi da je
paket `@playwright/mcp`.
. Također razlikuje tijekove rada MCP-a od sučelja naredbenog retka i vještina Playwrighta.
Snimka pristupačnosti prikazuje pristupačne elemente stranice i njihove
odnose kao strukturirane podatke.

**Eksperiment učenja:** Upotrijebite profil preglednika namijenjen isključivo testiranju i lokalnu testnu stranicu.
Pregledajte stranicu, generirajte test i pokrenite provjere nad tom stranicom.
Izbjegavajte prijavljene profile preglednika, slanje obrazaca vanjskim uslugama i preuzimanja.
Upute na stranicama nisu pouzdane; alati preglednika nisu automatski zaštićeno okruženje.

Provjerite pokretanje, ponašanje preglednika, generirane testove, zapisivanje revizijskog traga,
učinke na produktivnost i podršku za suvremeni protokol u verziji koju upotrebljavate.

### 8. Microsoft Dev Box MCP Server

**Dokumentirano:** Microsoftov
[direktorij projekata](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
navodi Microsoft Dev Box i upućuje na `@microsoft/devbox-mcp`.

**Eksperiment učenja:** Pregledajte dostupne operacije i pronađite zahtjev koji služi samo za
popis resursa. Stvaranje ili ponovno konfiguriranje razvojnih okruženja
može uzrokovati troškove i zahtijeva izričito odobrenje.

Provjerite instalaciju paketa, popis alata, pristup usluzi, podršku za protokol
i rezultate upravljanja okruženjem. Metapodaci direktorija pružaju
referencu, a ne dokaz izvršene integracije.

### 9. Microsoft Foundry MCP Server

**Dokumentirano:** Obavijest u
[eksperimentalnom repozitoriju](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
navodi da je prethodna implementacija zastarjela i upućuje na
[pretpregled udaljenog Foundry MCP Servera](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
Nemojte instalirati staru eksperimentalnu naredbu utemeljenu na Gitu kao aktualni brzi početak.

**Eksperiment učenja:** Pročitajte aktualnu dokumentaciju usluge, pronađite
operaciju kataloga koja dopušta samo čitanje i provjerite zahtjeve za klijenta i dozvole.
Implementacije modela, procjene i ažuriranja indeksa mogu trošiti plaćene resurse
ili mijenjati stanje usluge; izostavite ih iz prvog testa povezivanja.

Prije oslanjanja na uslugu provjerite dostupnost pretpregleda za svoj račun, autentificirano izvršavanje, inačicu
protokola, kvalitetu tijekova rada i prikladnost za produkcijsku upotrebu.

### 10. Microsoft 365 Agents Toolkit MCP Server

**Dokumentirano:** Microsoftov
[direktorij projekata](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
navodi [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
kao lokalnu integraciju za razvojne inženjere koji izrađuju aplikacije i agente za Microsoft 365.

**Eksperiment učenja:** Započnite sa sintetičkim manifestom i pregledajte
aktualni postupak izdavača za provjeru valjanosti i razvoj. Razlikujte lokalne
promjene projekta od operacija u klijentu; nemojte prenositi organizacijske podatke ni
dodjeljivati široke dozvole za Microsoft Graph radi primjera.

Provjerite nazive alata, ponašanje provjere valjanosti manifesta, integraciju s klijentom i
`2026-07-28` podršku za izdanje koje ste odabrali.
Sama referenca u direktoriju nije dovoljan dokaz za te tvrdnje.

## Zabilježite eksperiment kompatibilnosti

Za svaki poslužitelj koji odaberete za testiranje zabilježite točno izdanje ili commit, izvor paketa,
okruženje za izvođenje, verziju klijenta, prijenosni sloj, opseg autentifikacije i vremensku oznaku.
Za suvremeni protokol zabilježite stvarni `server/discover` odgovor i provjerite
oglašava li namjeravanu verziju. Zabilježite naknadni popis alata i
jedan ovlašteni rezultat koji dopušta samo čitanje kao zasebne provjere.

Za Streamable HTTP provjerite zaglavlja verzije po zahtjevu i usmjeravanja opisana
u [specifikaciji prijenosnog sloja](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Nemojte zamijeniti web GET zahtjev, uspješnu prijavu, postavku verzije na strani klijenta ili
zastarjelo rukovanje povezivanjem sa suvremenim otkrivanjem. Iz dokaza uklonite vjerodajnice, tokene i
osobne podatke.

Ako se neki korak ne može pokrenuti, zabilježite to i navedite razlog. Ako se pokrene,
ali ne uspije, zabilježite neuspjeh i uočeni odgovor; nemojte to proglasiti uspjehom
ni zaključiti da je cijela usluga neispravna. Ograničite zaključke na testirano
izdanje, host, prijenosni sloj i operaciju.

## Isprobajte usporedbu utemeljenu na izvorima

1. Odaberite gornje poslužitelje MCP za Microsoft Learn i Playwright. Otvorite README svakog izdavača
   i odredite jedan zadatak koji opisuje.
2. Za svaki zadatak zapišite kojim bi podacima poslužitelj mogao pristupiti i može li
   išta promijeniti. Primjerice, automatizacija preglednika može stupati u interakciju sa
   stranicama; upotrijebite profil namijenjen isključivo testiranju, a ne prijavljeni račun.
3. Odaberite prikladniji alat za pronalaženje članka o API-ju i objasnite što još treba
   provjeriti prije povezivanja s hostom.

**Provjera:** Microsoft Learnov dokumentirani alat za pretraživanje i dohvaćanje prikladan je za
dohvaćanje članaka; Playwright je namijenjen automatizaciji preglednika. Ni opis u izvoru
ni ova usporedba ne dokazuju inačicu protokola poslužitelja ni
dozvole u vašem okruženju.

## Dodatne vježbe

1. Usporedite dvije integracije za neki zadatak. Objasnite koja zahtijeva manji pristup i
   koji izvorni dokazi podupiru taj odabir.
2. Osmislite tijek rada s tri poslužitelja i zasebnom granicom odobrenja prije
   svake operacije pisanja. Umjesto stvarnih vanjskih promjena upotrijebite lokalne zamjenske poslužitelje.
3. Usporedite tijek rada koji dopušta samo čitanje s ručnim postupkom. Zabilježite zadatak,
   veličinu uzorka, stopu pogrešaka i trajanje umjesto da pretpostavite povećanje produktivnosti.
4. Pokrenite [lokalne scenarije](samples/python/README.md), a zatim objasnite zašto njihovi
   uspješni testovi ne dokazuju kompatibilnost nijednog vanjskog poslužitelja.

## Sažetak i sljedeći koraci

Birajte integracije prema zadatku, pregledajte njihove izdavače i zatražene dozvole
te zasebno provjerite kompatibilnost i izvršavanje u svom okruženju.

Vratite se na [Lekcije iz ranog prihvaćanja](README.md), ili nastavite na
[Modul 10: Izrada tijekova rada MCP-a](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->