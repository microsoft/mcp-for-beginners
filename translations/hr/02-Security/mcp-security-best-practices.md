# Najbolje sigurnosne prakse za MCP

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Razina:** Referentni priručnik za srednje napredne i napredne korisnike. **Procijenjeno trajanje:** 30 minuta,
ne računajući postavljanje.

**Preduvjeti:** Najprije dovršite [lekciju o sigurnosti](./README.md) .
**JWT** je format tokena koji sadrži tvrdnje; njegova publika označava namjeravani
servis, a njegov opseg označava dopuštene operacije. Pojmovnik
[naprednih pojmova](./README.md#terms-for-the-advanced-references) objašnjava MRTR,
PKCE i registraciju klijenata.

## Ciljevi učenja

Nakon čitanja ovog priručnika moći ćete:

- Razlikovati provjeru valjanosti tokena, vlasništvo nad stanjem i provjere sadržaja alata.
- Odabrati koji se odjeljci sigurnosnog kontrolnog popisa odnose na pregled poslužitelja.

## Odaberite put pregleda

Započnite sa sigurnošću tokena, oznakama stanja, prijetnjama specifičnima za AI i dopuštenjima
(odjeljci 1–4). Odjeljci 5–12 obuhvaćaju neobavezne operativne prakse i prakse za poduzeća
. Za svaku kontrolu utvrdite koja je komponenta provodi i koji biste
dokaz pregledali; sam kontrolni popis ne štiti poslužitelj.

**Provjera:** Ako pozivatelj predoči valjan token za neki drugi poslužitelj, treba li ga
ovaj poslužitelj prihvatiti? Ne. Token mora biti izdan za ovaj poslužitelj i ispunjavati njegove
zahtjeve za autorizaciju, uključujući sve obvezne opsege.

> **Važno:** Ovaj dokument odražava
> [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> i službene
> [najbolje sigurnosne prakse za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Slijedite [specifikaciju autorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
i [kontrolni popis za aktualni model zahtjeva](./README.md#secure-the-current-request-model).
Upotrijebite [izvedivi primjer autorizacije](./samples/cimd-dcr-auth/README.md) za
vježbu provjere JWT-a za svaki zahtjev i opsega specifičnih za operacije.

## Trenutačne granice protokola

MCP `2026-07-28` je bez stanja: nema `initialize`, zaglavlja sesije protokola ni
samostalnog GET toka. Mogućnosti otkrivajte pomoću `server/discover` i šaljite
rezervirana `_meta` polja uz svaki zahtjev. Za HTTP preslikajte verziju,
metodu i imenovanu operaciju u `MCP-Protocol-Version`, `Mcp-Method`, i
`Mcp-Name`. Provjerite valjanost `Host` i prisutnost `Origin`.

Rezultati sadrže `resultType`; savjete predmemorije ovisne o pozivatelju držite privatnima i
ponovno autorizirajte predmemorirana čitanja. Dodatni unos koristi MRTR, a ne neovisne
zahtjeve koje pokreće poslužitelj. Vežite integritetno zaštićeni `requestState` uz
pozivatelja, izvornu operaciju i istek valjanosti; ponovno autorizirajte ponovljene pokušaje i po potrebi provedite
jednokratnu upotrebu.

## 🏔️ Praktična obuka o sigurnosti

Za praktično iskustvo implementacije preporučujemo **[radionicu MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — sveobuhvatnu vođenu ekspediciju za zaštitu MCP poslužitelja u Azureu. Radionica obuhvaća svih 10 najvažnijih rizika OWASP-a za MCP metodologijom „ranjivo → iskorištavanje → popravak → provjera”.

Sve prakse u ovom dokumentu usklađene su s vodičem **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** za smjernice o implementaciji specifične za Azure.

## Osnovne sigurnosne prakse za implementacije MCP-a

Model Context Protocol donosi jedinstvene sigurnosne izazove koji nadilaze
tradicionalnu sigurnost softvera. Ove prakse obuhvaćaju temeljne
zahtjeve i prijetnje specifične za MCP, uključujući ubrizgavanje upita, trovanje
alata, otmicu oznaka stanja, problem zbunjenog zamjenika i ranjivosti
prosljeđivanja tokena.

### **OBVEZNI sigurnosni zahtjevi** 

**Ključni zahtjevi specifikacije MCP-a:**

> **NE SMIJU**: MCP poslužitelji **NE SMIJU** prihvaćati tokene koji nisu izričito izdani za MCP poslužitelj
> 
> **MORAJU**: MCP poslužitelji koji implementiraju autorizaciju **MORAJU** provjeravati SVE dolazne zahtjeve
>  
> **NE SMIJU**: MCP poslužitelji **NE SMIJU** smatrati samo posjedovanje oznake stanja autentifikacijom
>
> **MORAJU**: proxy poslužitelji MCP-a koji koriste statički ID klijenta treće strane **MORAJU**
> pribaviti privolu za svakog MCP klijenta prije prosljeđivanja autorizacije

---

## 1. **Sigurnost tokena i autentifikacija**

**Kontrole autentifikacije i autorizacije:**
   - **Temeljit pregled autorizacije**: Provedite sveobuhvatne revizije logike autorizacije MCP poslužitelja kako biste osigurali da resursima mogu pristupiti samo predviđeni korisnici i klijenti
   - **Integracija s vanjskim davateljem identiteta**: Upotrebljavajte uspostavljene davatelje identiteta kao što je Microsoft Entra ID, a ne implementirajte vlastitu autentifikaciju
   - **Provjera publike tokena**: Uvijek provjerite jesu li tokeni izričito izdani za vaš MCP poslužitelj — nikad ne prihvaćajte uzvodne tokene
   - **Ispravno upravljanje životnim ciklusom tokena**: Implementirajte sigurnu rotaciju tokena i pravila isteka te sprječavajte ponovnu upotrebu tokena
   - **Otkrivanje resursa**: Objavite metapodatke RFC 9728 i `resource_metadata`
     izazov; uključite RFC 8707 `resource` u zahtjeve za autorizaciju i tokene
   - **Vezivanje uz izdavatelja**: Pohranite registracije i tokene po izdavatelju te
     ponovno registrirajte uz novoodabrani autorizacijski poslužitelj

**Sigurna pohrana tokena:**
   - Za sve tajne upotrebljavajte Azure Key Vault ili slična sigurna spremišta vjerodajnica
   - Implementirajte šifriranje tokena u mirovanju i tijekom prijenosa
   - Redovito rotirajte vjerodajnice i nadzirite neovlašteni pristup

## 2. **Sigurnost oznaka stanja i prijenosa**

**Sigurne prakse za stanje aplikacije:**

- **Neprozirne oznake stanja**: Upotrebljavajte sigurne, nedeterminističke oznake za
   stanje aplikacije koje se prenosi između zahtjeva
- **Vezivanje uz pojedinog korisnika**: Na strani poslužitelja povežite oznake s autentificiranim
   glavnim subjektom i odbijte ponovnu upotrebu među korisnicima
- **Upravljanje životnim ciklusom**: Isteknite i opozovite oznake kako biste ograničili razdoblja
   ranjivosti
- **Autorizacija za svaki zahtjev**: Nikad ne smatrajte oznaku stanja autentifikacijom;
   autorizirajte svaki zahtjev koji je predoči

**Sigurnost prijenosnog sloja:**

- Zahtijevajte HTTPS za udaljene HTTP prijenose u produkciji
- Za lokalne stdio poslužitelje upotrebljavajte izolaciju procesa i vjerodajnice okruženja
- Konfigurirajte suvremeni TLS uz pravilnu rotaciju i provjeru valjanosti certifikata

## 3. **Zaštita od prijetnji specifičnih za AI** 🤖

**Obrana od ubrizgavanja upita:**
   - **Microsoft Prompt Shields**: Implementirajte AI Prompt Shields za napredno otkrivanje i filtriranje zlonamjernih uputa
   - **Provjera valjanosti unosa**: Provjeravajte argumente i provodite autorizaciju; sama provjera valjanosti unosa ne sprječava svako ubrizgavanje upita ni svaki napad zbunjenog zamjenika
   - **Granice sadržaja**: Izlaz alata, tekst resursa i metapodatke tretirajte kao
     nepouzdane podatke. Razdjelnici i klasifikatori nisu kontrole autorizacije

**Sprječavanje trovanja alata:**
   - **Provjera valjanosti metapodataka alata**: Implementirajte provjere integriteta definicija alata i nadzirite neočekivane promjene
   - **Nadzor dinamičkih alata**: Nadzirite ponašanje tijekom izvođenja i postavite upozorenja za neočekivane obrasce izvršavanja
   - **Tijekovi odobravanja**: Zahtijevajte izričito odobrenje korisnika za izmjene alata i promjene mogućnosti

## 4. **Kontrola pristupa i dopuštenja**

**Načelo najmanjih ovlasti:**
   - Dodijelite MCP poslužiteljima samo minimalna dopuštenja potrebna za predviđenu funkcionalnost
   - Implementirajte kontrolu pristupa temeljenu na ulogama (RBAC) s granularnim dopuštenjima
   - Redovito pregledavajte dopuštenja i kontinuirano nadzirite eskalaciju ovlasti

**Kontrole dopuštenja tijekom izvođenja:**
   - Primijenite ograničenja resursa kako biste spriječili napade iscrpljivanja resursa
   - Upotrebljavajte izolaciju spremnika za okruženja izvršavanja alata  
   - Ograničite pristup datotečnom sustavu nakon kanonikalizacije i razrješavanja simboličkih veza;
     izričiti argumenti putanje i URI-jevi resursa ne daju dopuštenje
   - Implementirajte pristup administrativnim funkcijama upravo na vrijeme

## 5. **Sigurnost sadržaja i nadzor**

**Implementacija sigurnosti sadržaja:**
   - **Integracija s Azure Content Safety**: Upotrebljavajte Azure Content Safety za otkrivanje štetnog sadržaja, pokušaja zaobilaženja zaštite i kršenja pravila
   - **Analiza ponašanja**: Implementirajte nadzor ponašanja tijekom izvođenja radi otkrivanja nepravilnosti u MCP poslužitelju i izvršavanju alata
   - **Sveobuhvatno bilježenje**: Bilježite sve pokušaje autentifikacije, pozive alata i sigurnosne događaje u sigurnu pohranu otpornu na neovlaštene izmjene

**Kontinuirani nadzor:**
   - Upozoravanje u stvarnom vremenu na sumnjive obrasce i pokušaje neovlaštenog pristupa  
   - Integracija sa SIEM sustavima za centralizirano upravljanje sigurnosnim događajima
   - Redovite sigurnosne revizije i testiranje penetracije implementacija MCP-a

## 6. **Sigurnost lanca opskrbe**

**Provjera komponenti:**
   - **Skeniranje ovisnosti**: Upotrebljavajte automatizirano skeniranje ranjivosti za sve softverske ovisnosti i AI komponente
   - **Provjera podrijetla**: Provjerite podrijetlo, licenciranje i integritet modela, izvora podataka i vanjskih usluga
   - **Potpisani paketi**: Upotrebljavajte kriptografski potpisane pakete i provjeravajte potpise prije implementacije

**Sigurni razvojni cjevovod:**
   - **GitHub Advanced Security**: Implementirajte skeniranje tajni, analizu ovisnosti i statičku analizu CodeQL
   - **CI/Sigurnost CD-a**: Integrirajte sigurnosnu provjeru u automatizirane cjevovode implementacije
   - **Integritet artefakata**: Implementirajte kriptografsku provjeru artefakata i konfiguracija u implementaciji

## 7. **Sigurnost OAutha i sprječavanje problema zbunjenog zamjenika**

**Implementacija OAutha 2.1:**

- **PKCE**: Upotrijebite tijek autorizacijskog koda s **S256**
- **Registracija klijenta**: Dajte prednost dokumentima metapodataka ID-a klijenta ili
  predregistraciji; zastarjelu dinamičku registraciju klijenta upotrebljavajte samo kao
  rezervnu opciju za kompatibilnost
- **Izričita privola**: Proxyji MCP-a koji upotrebljavaju statički ID klijenta treće strane moraju
  pribaviti privolu za svakog MCP klijenta prije prosljeđivanja autorizacije
- **Provjera valjanosti URI-ja za preusmjeravanje**: Zahtijevajte točnu provjeru URI-ja za preusmjeravanje i ID-a klijenta
- **Izdavatelj odgovora**: Usporedite prisutni RFC 9207 `iss` točno s
  provjerenim izdavateljem zabilježenim prije preusmjeravanja, čak i ako nije oglašen.
  Odbijte nedostajući `iss` ako je podrška oglašena, prije razmjene koda
- **CIMD i SSRF pri otkrivanju**: Provjerite identitet metapodataka i URI-je za preusmjeravanje.
  Ograničite izlazni promet, razriješene IP adrese, preusmjeravanja, promjene DNS-a, veličine odgovora i
  vremenska ograničenja; nemojte pretpostaviti da je URL s HTTPS-om siguran za dohvaćanje

### Napomene o zastarjelim značajkama

[Roots, Sampling, Logging i DCR zastarjeli su](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
ali nisu uklonjeni iz ove revizije. Dajte prednost izričitim argumentima putanje uz izolaciju,
izravnim API-jima davatelja usluga, stderru/OpenTelemetryju te CIMD-u ili predregistraciji.
Ako se zadrži bilježenje na razini protokola, postavite `io.modelcontextprotocol/logLevel` u
svakom zahtjevu `_meta`; nemojte upotrebljavati trajnu postavku razine bilježenja.

**Sigurnost proxyja:**

- Spriječite zaobilaženje autorizacije iskorištavanjem statičkog ID-a klijenta
- Implementirajte pravilne tijekove privole za pristup API-jima trećih strana
- Nadzirite krađu autorizacijskih kodova i neovlašteni pristup API-jima

## 8. **Odgovor na incidente i oporavak**

**Mogućnosti brzog odgovora:**
   - **Automatizirani odgovor**: Implementirajte automatizirane sustave za rotaciju vjerodajnica i ograničavanje prijetnji
   - **Postupci vraćanja na prethodno stanje**: Mogućnost brzog vraćanja na poznate ispravne konfiguracije i komponente
   - **Forenzičke mogućnosti**: Detaljni revizijski tragovi i bilježenje za istragu incidenata

**Komunikacija i koordinacija:**
   - Jasni postupci eskalacije za sigurnosne incidente
   - Integracija s timovima za odgovor na incidente u organizaciji
   - Redovite simulacije sigurnosnih incidenata i vježbe za stolom

## 9. **Usklađenost i upravljanje**

**Usklađenost s propisima:**
   - Osigurajte da implementacije MCP-a zadovoljavaju zahtjeve specifične za industriju (GDPR, HIPAA, SOC 2)
   - Implementirajte klasifikaciju podataka i kontrole privatnosti za obradu AI podataka
   - Održavajte sveobuhvatnu dokumentaciju za reviziju usklađenosti

**Upravljanje promjenama:**
   - Formalni postupci sigurnosnog pregleda za sve izmjene sustava MCP
   - Kontrola verzija i tijekovi odobravanja promjena konfiguracije
   - Redovite procjene usklađenosti i analize nedostataka

## 10. **Napredne sigurnosne kontrole**

**Arhitektura nultog povjerenja:**
   - **Nikad ne vjeruj, uvijek provjeravaj**: Kontinuirana provjera korisnika, uređaja i veza
   - **Mikrosegmentacija**: Granularne mrežne kontrole koje izoliraju pojedinačne MCP komponente
   - **Uvjetni pristup**: Kontrole pristupa temeljene na riziku koje se prilagođavaju trenutačnom kontekstu i ponašanju

**Zaštita aplikacija tijekom izvođenja:**
   - **Samostalna zaštita aplikacija tijekom izvođenja (RASP)**: Implementirajte tehnike RASP-a za otkrivanje prijetnji u stvarnom vremenu
   - **Nadzor performansi aplikacija**: Nadzirite nepravilnosti u performansama koje mogu upućivati na napade
   - **Dinamička sigurnosna pravila**: Implementirajte sigurnosna pravila koja se prilagođavaju trenutačnom stanju prijetnji

## 11. **Integracija s Microsoftovim sigurnosnim ekosustavom**

**Sveobuhvatna sigurnost Microsofta:**
   - **Microsoft Defender for Cloud**: Upravljanje sigurnosnim položajem u oblaku za radna opterećenja MCP-a
   - **Azure Sentinel**: Mogućnosti SIEM-a i SOAR-a u oblaku za napredno otkrivanje prijetnji
   - **Microsoft Purview**: Upravljanje podacima i usklađenošću za tijekove rada AI-ja i izvore podataka

**Upravljanje identitetima i pristupom:**
   - **Microsoft Entra ID**: Upravljanje identitetima u poduzeću uz pravila uvjetnog pristupa
   - **Upravljanje privilegiranim identitetima (PIM)**: Pristup upravo na vrijeme i tijekovi odobravanja za administrativne funkcije
   - **Zaštita identiteta**: Uvjetni pristup temeljen na riziku i automatizirani odgovor na prijetnje

## 12. **Kontinuirani razvoj sigurnosti**

**Praćenje novosti:**
   - **Praćenje specifikacije**: Redovito pregledavajte ažuriranja specifikacije MCP-a i promjene sigurnosnih smjernica
   - **Obavještajni podaci o prijetnjama**: Integracija izvora podataka o prijetnjama specifičnima za AI i pokazatelja ugroženosti
   - **Sudjelovanje u sigurnosnoj zajednici**: Aktivno sudjelovanje u sigurnosnoj zajednici MCP-a i programima prijave ranjivosti

**Prilagodljiva sigurnost:**
   - **Sigurnost strojnog učenja**: Upotrebljavajte otkrivanje nepravilnosti temeljeno na ML-u za prepoznavanje novih obrazaca napada
   - **Prediktivna sigurnosna analitika**: Implementirajte prediktivne modele za proaktivno prepoznavanje prijetnji
   - **Sigurnosna automatizacija**: Automatizirana ažuriranja sigurnosnih pravila na temelju obavještajnih podataka o prijetnjama i promjena specifikacija

---

## **Ključni sigurnosni resursi**

### **Službena dokumentacija MCP-a**
- [Specifikacija MCP-a (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Najbolje sigurnosne prakse za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifikacija autorizacije MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Sigurnosni resursi OWASP-a za MCP**
- [OWASP-ov vodič za sigurnost MCP-a na Azureu](https://microsoft.github.io/mcp-azure-security-guide/) - Sveobuhvatan OWASP-ov MCP Top 10 s implementacijom na Azureu
- [OWASP-ov MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Službeni sigurnosni rizici MCP-a koje je utvrdio OWASP
- [Radionica MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktična sigurnosna obuka za MCP na Azureu

### **Microsoftova sigurnosna rješenja**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Sigurnost Microsoft Entra ID-a](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Sigurnosni standardi**
- [Najbolje sigurnosne prakse za OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP-ov Top 10 za velike jezične modele](https://genai.owasp.org/)
- [NIST-ov okvir za upravljanje rizicima umjetne inteligencije](https://www.nist.gov/itl/ai-risk-management-framework)

### **Vodiči za implementaciju**
- [Pristupnik za autentifikaciju MCP-a u usluzi Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID s MCP poslužiteljima](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Sigurnosna napomena:** Sigurnosne prakse za MCP brzo se razvijaju. Uvijek provjerite
> u odnosu na aktualnu [specifikaciju MCP-a](https://modelcontextprotocol.io/specification/2026-07-28/)
> i [službenu sigurnosnu dokumentaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> prije implementacije.

## Zaključak

Provjera valjanosti tokena, odluke o pristupu, provjere vlasništva nad stanjem i pregled sadržaja
štite različite granice. Nijedna od tih mjera ne zamjenjuje ostale.

## Što slijedi

- Prethodno: [Brzi sigurnosni priručnik](./mcp-best-practices.md)
- Sljedeće (neobavezno): [Sigurnosne kontrole MCP-a](./mcp-security-controls.md)
- Povratak na: [Pregled sigurnosnog modula](./README.md)
- Nastavite osnovni put: [Jednostavna autentifikacija](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->