# Kalkulator sigurnosti sadržaja

Ova je lekcija namijenjena za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Upotrijebite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 i
LangChain4j 1.24.1. MCP klijent izričito odabire `2026-07-28`, bez
zastarjelog rezervnog načina.

Ovo je napredna neobavezna grana
[lekcije o praktičnoj implementaciji](../../../README.md), procijenjenog trajanja od 60 do 120
minuta, bez vremena potrebnog za postavljanje, preuzimanja i dodjelu resursa u oblaku. Trebali biste se
dobro snalaziti u Javi, pokretanju HTTP MCP poslužitelja i varijablama okruženja.
Za izvanmrežne testove nisu potrebni resursi servisa Azure; za vježbu s webom potreban je model Microsoft
Foundry, resurs servisa Azure Content Safety i pokrenut
poslužitelj kalkulatora. Korištenje usluga u oblaku može se naplaćivati.

Pratit ćete upit kroz provjeru, model i alat kalkulatora te
utvrditi koje provjere ne zamjenjuju autentifikaciju ni autorizaciju.
LangChain4j je Java biblioteka koja povezuje model s MCP klijentom. Krajnja
točka adresa je koju aplikacija upotrebljava za pristup usluzi. Implementacija
modela model je stavljen na raspolaganje na krajnjoj točki usluge.

## Arhitektura sustava

Ovaj projekt prikazuje web-aplikaciju koja provjerava sigurnost sadržaja prije prosljeđivanja korisničkih upita usluzi kalkulatora putem Model Context Protocol (MCP).

![Dijagram slijeda koji prikazuje provjeru upita, pozive kalkulatora i provjeru odgovora.](../../../../../../translated_images/hr/plant.b079fed84e945b7c.webp)

Korak „Prikaži upozorenje” na dijagramu nije potpun za nesiguran odgovor:
prikazana sigurnosna analiza obuhvaća i tekst označenog odgovora.

### Kako to funkcionira

1. **Korisnički unos**: Korisnik unosi upit za izračun u web-sučelje
2. **Provjera sigurnosti sadržaja (unosa)**: Upit analizira API servisa Azure Content Safety
3. **Sigurnosna odluka (unosa)**:
   - Ako je sadržaj siguran (razina ozbiljnosti < 2 u svim kategorijama), prosljeđuje se kalkulatoru
   - Ako je sadržaj označen kao potencijalno štetan, postupak se zaustavlja i prikazuje se upozorenje
4. **Integracija kalkulatora**: Siguran sadržaj obrađuje LangChain4j, koji komunicira s MCP poslužiteljem kalkulatora
5. **Provjera sigurnosti sadržaja (izlaza)**: Odgovor robota analizira API servisa Azure Content Safety
6. **Sigurnosna odluka (izlaza)**:
   - Ako je odgovor robota siguran, prikazuje se korisniku
   - Ako je odgovor robota označen kao potencijalno štetan, polje odgovora
     prikazuje upozorenje, ali prikazana sigurnosna analiza i dalje obuhvaća
     tekst označenog odgovora
7. **Odgovor**: Rezultati (ako su sigurni) prikazuju se korisniku zajedno s objema sigurnosnim analizama

## Upotreba Model Context Protocol uz usluge kalkulatora

Ovaj projekt prikazuje kako upotrebljavati Model Context Protocol (MCP) za pozivanje MCP usluga kalkulatora iz LangChain4jja. Implementacija koristi lokalni MCP poslužitelj koji radi na priključku 8080 i omogućuje operacije kalkulatora.

### Postavljanje servisa Azure Content Safety

Prije upotrebe značajki za sigurnost sadržaja morate stvoriti resurs servisa Azure Content Safety:

1. Prijavite se na [Azure Portal](https://portal.azure.com)
2. Kliknite „Create a resource” i potražite „Content Safety”
3. Odaberite „Content Safety” i kliknite „Create”
4. Unesite jedinstveni naziv resursa
5. Odaberite pretplatu i grupu resursa (ili stvorite novu)
6. Odaberite podržanu regiju (provjerite [Dostupnost regija](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) za pojedinosti)
7. Odaberite odgovarajuću cjenovnu razinu
8. Kliknite „Create” da biste implementirali resurs
9. Po dovršetku implementacije kliknite „Go to resource”
10. U lijevom oknu, u odjeljku „Resource Management”, odaberite „Keys and Endpoint”
11. Kopirajte jedan od ključeva i URL krajnje točke za upotrebu u sljedećem koraku

### Konfiguriranje varijabli okruženja

Postavite krajnju točku modela Microsoft Foundry, API ključ i naziv postojeće
implementacije u terminalu iz kojeg ćete pokrenuti aplikaciju. Sljedeći
primjer namijenjen je za PowerShell; lokalno zamijenite rezervirana mjesta i nikad ne predajte ključeve u repozitorij:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

U ljusci POSIX upotrijebite `export` umjesto toga:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Za značajke sigurnosti sadržaja postavite:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikaciji su potrebne valjane vjerodajnice. Ako nedostaju postavke servisa Content Safety,
upotrebljavaju se zamjenske vrijednosti koje ne omogućuju autentifikaciju; nedostajuća
krajnja točka modela također onemogućuje pokretanje. Nemojte lijepiti tajne u upite niti
dijeliti izlaz terminala koji ih sadrži.

### Pokretanje MCP poslužitelja kalkulatora

U zasebnom terminalu slijedite
[upute za Java poslužitelj kalkulatora](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
da biste izgradili i pokrenuli poslužitelj na localhost:8080. Ostavite ga pokrenutim dok koristite
aplikaciju. Klijent se povezuje s `http://127.0.0.1:8080/mcp` putem prijenosa Streamable
HTTP.

## Opis projekta

Ovaj projekt prikazuje integraciju protokola Model Context Protocol (MCP) s LangChain4jjem za pozivanje usluga kalkulatora. Ključne značajke uključuju:

- Upotrebu MCP-a za povezivanje s uslugom kalkulatora radi osnovnih matematičkih operacija
- Dvoslojnu provjeru sigurnosti sadržaja korisničkih upita i odgovora robota
- Integraciju s implementiranim modelom Microsoft Foundry putem LangChain4jja
- Upotrebu prijenosa Streamable HTTP za MCP (LangChain4j `StreamableHttpMcpTransport`)
- Izrađeno uz Java 25 LTS, Spring Boot 4.1.2 i LangChain4j 1.24.1

## Izgradnja i testiranje

```powershell
mvn clean verify
```

Pokrenite ovo iz `04-PracticalImplementation/samples/java/containerapp` i
očekujte Mavenovu poruku `BUILD SUCCESS`. Ako Maven ili Java nisu pronađeni, provjerite
instalirane verzije i terminal `PATH`; ako preuzimanje ovisnosti ne uspije, provjerite
vezu s registrom i ponovite pokušaj nakon što dijagnosticirate pogrešku.

Izvanmrežni testovi pokreću lokalni testni poslužitelj i provjeravaju može li MCP klijent
otkrivati, izlistavati i pozivati alate uz potrebnu verziju i HTTP zaglavlja.
Drugi testovi zamjenjuju model i usluge Content Safety testnim zamjenama,
pa mogu provjeriti provjeru ulaza i izlaza bez servisa Azure. Popis alata
kalkulatora je fiksan; klijent se ne pretplaćuje na promjene popisa alata.

Microsoft Entra ID Microsoftova je usluga za upravljanje identitetom i pristupom.
Pozivi uživo servisa Content Safety, modela Microsoft Foundry, Entra ID-a i implementacija u servisu Azure
zahtijevaju zasebne vjerodajnice i moraju se zasebno provjeriti.
Web-aplikacija prema zadanim postavkama veže se na `127.0.0.1` ; prije izlaganja izvan vlastitog računala pregledajte autentifikaciju i
zaštitu HTTP-a.

## Integracija servisa Content Safety

Projekt provjerava i korisničke unose i odgovore sustava:

1. **Provjera ulaza**: Svi korisnički upiti analiziraju se radi štetnog sadržaja, primjerice govora mržnje, nasilja, samoozljeđivanja i seksualnog sadržaja, prije obrade.

2. **Provjera izlaza**: Sustav provjerava generirane odgovore putem
   istih filtara za sigurnost sadržaja. Analiza prikazuje provjereni tekst,
   uključujući označene odgovore.

Provjera smanjuje rizik, ali ne jamči da će se otkriti sav štetan sadržaj.
Pregledajte kategorije i pragove usluge u skladu sa svojim slučajem upotrebe.

## Web-klijent

Aplikacija uključuje jednostavno web-sučelje koje korisnicima omogućuje interakciju sa sustavom kalkulatora sa sigurnošću sadržaja:

### Značajke web-sučelja

- Jednostavan, intuitivan obrazac za unos upita za izračun
- Dvoslojna provjera sigurnosti sadržaja (ulaza i izlaza)
- Povratne informacije u stvarnom vremenu o sigurnosti upita i odgovora
- Sigurnosni pokazatelji označeni bojama radi lakšeg tumačenja
- Uredan responzivni dizajn koji funkcionira na raznim uređajima
- Primjeri sigurnih upita koji korisnicima služe kao smjernice

### Upotreba web-klijenta

1. Pokrenite aplikaciju:
   ```sh
   mvn spring-boot:run
   ```

2. Otvorite preglednik i idite na `http://localhost:8087`

3. Unesite upit za izračun u predviđeno tekstno polje (npr. „Izračunaj zbroj brojeva 24.5 i 17.3”)

4. Kliknite „Submit” da biste obradili zahtjev

5. Pregledajte rezultate, koji će obuhvaćati:
   - Analizu sigurnosti sadržaja vašeg upita
   - Izračunati rezultat (ako je upit bio siguran)
   - Analizu sigurnosti sadržaja odgovora robota
   - Sva sigurnosna upozorenja ako je označen ulaz ili izlaz

Uspješan odgovor na gornji primjer trebao bi prikazati rezultat od `41.8`
i obje sigurnosne analize. Formulacija modela može se razlikovati. Ako se aplikacija ne pokrene,
provjerite varijable okruženja i potvrdite da kalkulator sluša na
priključku 8080. Ako provjere ili pozivi modela ne uspiju, provjerite odgovarajuću krajnju točku,
implementaciju, vjerodajnice i pristup usluzi; nemojte objavljivati vjerodajnice dok
dijelite pojedinosti o pogreškama. Pritisnite Ctrl+C u svakom terminalu da biste zaustavili oba lokalna procesa.
Po završetku izbrišite sve resurse u oblaku stvorene samo za ovu vježbu.

## Provjerite i nastavite

**Provjera:** Znači li prolazak provjere ulaza da je generirani odgovor siguran
ili da je korisnik ovlašten pozvati alat? Ne. Aplikacija zasebno provjerava
odgovor, a provjera ne daje dopuštenje niti jamči
sigurnost.

Aplikacija provjerava upit, poziva model i kalkulator za prihvaćeni unos
te provjerava odgovor. Ovaj je primjer lokalna demonstracija, a ne
sigurnosna granica za produkcijsko okruženje.
Vratite se na [vježbu lekcije](../../../README.md#exercise) ili nastavite na
[najbolje prakse](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->