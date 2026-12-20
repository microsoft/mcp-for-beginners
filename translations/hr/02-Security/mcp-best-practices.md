# Brzi vodič za sigurnost MCP-a

Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Razina:** Referenca za srednju razinu. **Procijenjeno vrijeme:** 30 minuta, ne uključujući
pripremu.

**Preduvjeti:** Najprije dovršite [lekciju o sigurnosti](./README.md) najprije.
Tokenova **publika** određuje uslugu kojoj je namijenjen; njegov **opseg**
imenuje dopuštenu operaciju. Pogledajte [napredne pojmove](./README.md#terms-for-the-advanced-references)
za terminologiju o OAuthu i zahtjevima.

## Ishodi učenja

Nakon što pročitate ovaj referentni materijal, moći ćete:

- Prepoznajte provjere autentifikacije, autorizacije i obrade unosa za alat.
- Objasnite zašto ručka stanja ili filtar sadržaja ne daju ovlaštenje.

## Kako koristiti ovaj priručnik

Za prvi pregled usredotočite se na obvezne kontrole, provjeru valjanosti unosa,
autentifikaciju i stanje aplikacije. Preostali odjeljci neobavezne su
ideje za složenije implementacije, a ne popis proizvoda koje morate instalirati.
Na primjer, ako alat čita datoteku, provjerite smije li pozivatelj čitati tu datoteku
i ostaje li razriješena putanja unutar dopuštenog direktorija.

**Provjera:** Je li nepredvidiv identifikator datoteke dovoljan za odobravanje čitanja?
Ne. Pri svakom zahtjevu provjerite pozivatelja i njegov pristup toj određenoj datoteci.
Koristite [referencu kontrola](./mcp-security-controls.md) za detaljniju provjeru.

Ovaj sveobuhvatni vodič prikazuje ključne sigurnosne najbolje prakse za
implementaciju Model Context Protocol (MCP) sustava temeljenih na
**MCP specifikaciji 2026-07-28** i trenutačnim industrijskim standardima. Ove
prakse adresiraju tradicionalne sigurnosne prijetnje kao i specifične prijetnje umjetne inteligencije
jedinstvene za MCP implementacije.

Upotrijebite [MCP `2026-07-28` specifikaciju](https://modelcontextprotocol.io/specification/2026-07-28/),
[zahtjeve za autorizaciju](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
i [službene sigurnosne smjernice](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
kao izvor zahtjeva protokola.

## Trenutačni model zahtjeva

Pošaljite rezerviranu verziju protokola, identitet klijenta i mogućnosti u
`_meta` pri svakom zahtjevu. HTTP također zahtijeva `MCP-Protocol-Version`,
`Mcp-Method`, i `Mcp-Name` za imenovane operacije. Upotrijebite `server/discover`;
nema rukovanja ni sesije protokola. Provjerite Host i Origin prije
obrade zahtjeva. Upotrijebite `resultType` i privatne naznake predmemorije za podatke ovisne o pozivatelju.

Upotrijebite MRTR za dodatni unos, ponovno autorizirajte svaki pokušaj i povežite zaštićeni
`requestState` s pripadajućim sigurnosnim subjektom, operacijom i rokom isteka. Tretirajte izlaz alata i
tekst resursa kao nepouzdane podatke. Za stanje aplikacije upotrebljavajte eksplicitne argumente i ručke povezane sa sigurnosnim subjektom
umjesto veze. Pogledajte
[cjelovit popis za provjeru modela zahtjeva](./README.md#secure-the-current-request-model)
i [primjer autorizacije](./samples/cimd-dcr-auth/README.md).

## Kritični sigurnosni zahtjevi

### Obavezne sigurnosne kontrole (ZAHTJEVI KOJI SE MORAJU ISPUNITI)

1. **Provjera valjanosti tokena**: MCP poslužitelji **NE SMIJU** prihvaćati tokene koji nisu izričito izdani za sam MCP poslužitelj
2. **Provjera autorizacije**: MCP poslužitelji koji implementiraju autorizaciju **MORAJU** provjeriti SVE dolazne zahtjeve
3. **Pristanak korisnika**: MCP proxy poslužitelji koji upotrebljavaju statičke ID-ove klijenata trećih strana **MORAJU** pribaviti izričit pristanak za svakog MCP klijenta prije prosljeđivanja tijeka autorizacije
4. **Sigurnost identifikatora stanja**: MCP poslužitelji **NE SMIJU** smatrati posjedovanje
	identifikatora stanja aplikacije autentifikacijom i **MORAJU** autorizirati svaki
	zahtjev koji ga upotrebljava

## Temeljne sigurnosne prakse

### 1. Validacija i sanitacija unosa
- **Provjera valjanosti unosa**: Provjeravajte argumente alata prema shemama i poslovnim pravilima. Preuzeti sadržaj smatrajte nepouzdanim; sama provjera valjanosti ne može spriječiti svako ubrizgavanje prompta.
- **Provedba sheme parametara**: Primijenite strogu provjeru valjanosti JSON sheme za sve parametre alata i API ulaze
- **Filtriranje sadržaja**: Prema potrebi upotrijebite alate za otkrivanje, kao što su Microsoft Prompt Shields i Azure Content Safety; uspješan rezultat ne jamči da je sadržaj siguran
- **Sanitizacija izlaza**: Provjerite valjanost i sanitizirajte sve izlaze modela prije nego što ih prikažete korisnicima ili proslijedite nizvodnim sustavima

### 2. Izvrsnost u autentifikaciji i autorizaciji  
- **Vanjski davatelji identiteta**: Prepustite autentifikaciju etabliranim davateljima identiteta (Microsoft Entra ID, davatelji OAuth 2.1) umjesto implementacije prilagođene autentifikacije
- **Registracija klijenta**: Dajte prednost dokumentima metapodataka ID-a klijenta ili prethodnoj registraciji; zastarjelu dinamičku registraciju klijenta koristite samo radi kompatibilnosti
- **Otkrivanje OAuth-a**: Objavite metapodatke resursa RFC 9728 i
  `resource_metadata` izazov. Uključite RFC 8707 `resource` u oba
  zahtjeva za autorizaciju i token
- **PKCE i provjera valjanosti odgovora**: Upotrijebite S256. Provjerite prisutni RFC 9207 `iss`
  točnom usporedbom prije razmjene tokena, čak i bez najave;
  odbacite nedostajući `iss` ako je podrška najavljena
- **Vjerodajnice vezane uz izdavatelja**: Vežite registracije i tokene uz izdavatelja;
  ponovno se registrirajte pri promjeni autorizacijskog poslužitelja
- **Dohvaćanje metapodataka**: Primijenite identitet CIMD-a/provjeru valjanosti preusmjeravanja i zaštitu od SSRF-a
  kontrole za razriješene adrese, preusmjeravanja, promjene DNS-a, veličine i vremenska ograničenja
- **Precizno definirane dozvole**: Implementirajte granularne dozvole specifične za alate, slijedeći načelo najmanjih ovlasti
- **Upravljanje životnim ciklusom tokena**: Upotrebljavajte kratkotrajne pristupne tokene uz sigurnu rotaciju i pravilnu provjeru valjanosti publike
- **Višefaktorska autentifikacija**: Zahtijevajte MFA za ljudski administrativni pristup; za servisna radna opterećenja upotrebljavajte odgovarajuće neinteraktivne vjerodajnice

### 3. Sigurni komunikacijski protokoli
- **Sigurnost transportnog sloja**: Koristiti HTTPS s ispravnom validacijom certifikata
	za udaljene HTTP MCP komunikacije; koristiti izolaciju procesa i vjerodajnice okruženja
	za lokalne stdio servere
- **End-to-End enkripcija**: Implementirati dodatne slojeve enkripcije za vrlo osjetljive podatke u prijenosu i mirovanju
- **Upravljanje certifikatima**: Održavati ispravan životni ciklus certifikata s automatiziranim procesima obnove
- **Nametanje verzije protokola**: Koristiti MCP `2026-07-28`, uključiti potrebne
	verzijske metapodatke pri svakom zahtjevu i odbiti nepodržane verzije

### 4. Napredno ograničavanje brzine i zaštita resursa
- **Višeslojno ograničavanje brzine**: Implementirati ograničenje brzine po korisniku, vjerodajnici,
  operaciji, alatu i resursu kako bi se spriječila zloupotreba
- **Adaptivno ograničavanje brzine**: Koristiti ograničavanje brzine temeljeno na strojnome učenju koje se prilagođava obrascima korištenja i pokazateljima prijetnji
- **Upravljanje kvotama resursa**: Postaviti odgovarajuće limitacije za računalne resurse, korištenje memorije i vrijeme izvršavanja
- **Zaštita od DDoS napada**: Implementirati sveobuhvatne sustave zaštite od DDoS-a i analize prometa

### 5. Sveobuhvatno evidentiranje i nadzor
- **Strukturirano auditiranje**: Implementirati detaljno, pretraživo evidentiranje svih MCP operacija, izvršenja alata i sigurnosnih događaja
- **Nadzor sigurnosti u stvarnom vremenu**: Postaviti SIEM sustave s AI-pokretanom detekcijom anomalija za MCP opterećenja
- **Evidentiranje u skladu s privatnošću**: Evidentirati sigurnosne događaje poštujući zahtjeve i propise o privatnosti podataka
- **Integracija odgovora na incidente**: Povezati sustave evidentiranja sa automatiziranim tijekovima odgovora na incidente

### 6. Poboljšane prakse sigurnog pohranjivanja
- **Hardverski sigurnosni moduli**: Koristiti pohranu ključeva podržanu HSM-om (Azure Key Vault, AWS CloudHSM) za kritične kriptografske operacije
- **Upravljanje ključevima za enkripciju**: Implementirati odgovarajuću rotaciju, segregaciju i kontrole pristupa za enkripcijske ključeve
- **Upravljanje tajnama**: Pohraniti sve API ključeve, tokene i vjerodajnice u posvećene sustave za upravljanje tajnama
- **Klasifikacija podataka**: Klasificirati podatke prema razinama osjetljivosti i primijeniti odgovarajuće mjere zaštite

### 7. Napredno upravljanje tokenima
- **Sprečavanje prosljeđivanja tokena**: Izričito zabraniti obrasce prosljeđivanja tokena koji zaobilaze sigurnosne kontrole
- **Validacija publike**: Uvijek provjeriti podudarnost publike tokena s identitetom MCP servera za koji je namijenjen
- **Autorizacija temeljena na tvrdnjama**: Implementirati fino usklađenu autorizaciju na temelju tvrdnji tokena i atributa korisnika
- **Povezivanje tokena**: Validirati da tokeni ciljaju namijenjeni MCP resurs i
	vežu upravljačke oznake stanja aplikacije na strani servera uz autentificirani subjekt

### 8. Sigurno stanje aplikacije

- **Kriptografske upravljačke oznake stanja**: Generirati neprozirne, nedeterminističke oznake
	za stanje koje obuhvaća više zahtjeva
- **Povezivanje s korisnikom**: Svaku oznaku s vezati na strani servera uz autentificirani
	subjekt; ne vjerovati korisničkom ID-ju dobivenom od klijenta
- **Kontrole životnog ciklusa**: Istjecati i opozvati oznake te definirati načine na koje pozivatelji
	oporavljaju zastarjelo stanje
- **Autorizacija po zahtjevu**: Ponovno provjeriti autorizaciju kad god se prikaže oznaka;
	oznaka je naziv, a ne vjerodajnica

### 9. Specifične sigurnosne kontrole za umjetnu inteligenciju
- **Obrana od ubrizgavanja upita**: Primijeniti Microsoft Prompt Shields s osvjetljavanjem, delimiterima i tehnikama označavanja podataka
- **Sprečavanje trovanja alata**: Validirati metapodatke alata, nadzirati dinamičke promjene i provjeravati integritet alata
- **Validacija izlaza modela**: Skenirati izlaze modela na potencijalno curenje podataka, štetni sadržaj ili kršenja sigurnosnih pravila
- **Zaštita kontekstnog prozora**: Implementirati kontrole za sprječavanje trovanja i manipulacije kontekstnim prozorom

### 10. Sigurnost izvršenja alata
- **Sandboxiranje izvršavanja**: Pokrećite izvršavanje alata u kontejneriziranim, izoliranim okruženjima s ograničenjima resursa
- **Ograničenje datotečnog sustava**: Kanonizirajte putanje i razriješite simboličke poveznice prije nametanja ograničenja na
  dopušteni direktorij; parametar putanje ili URI resursa nije ovlaštenje
- **Razdvajanje privilegija**: Izvršavajte alate s minimalnim potrebnim privilegijama i zasebnim servisnim računima
- **Mrežna izolacija**: Implementirajte segmentaciju mreže za okruženja u kojima se izvršavaju alati
- **Nadzor izvršavanja**: Nadzirite izvršavanje alata kako biste otkrili anomalno ponašanje, potrošnju resursa i kršenja sigurnosnih pravila

### 11. Kontinuirana sigurnosna validacija
- **Automatizirano sigurnosno testiranje**: Integrirati sigurnosno testiranje u CI/CD procese korištenjem alata poput GitHub Advanced Security
- **Upravljanje ranjivostima**: Redovito skenirati sve ovisnosti, uključujući AI modele i vanjske usluge
- **Penetracijsko testiranje**: Provoditi redovite sigurnosne procjene usmjerene na MCP implementacije
- **Pregled sigurnosnog koda**: Provoditi obavezne sigurnosne preglede za sve promjene koda vezanog uz MCP

### 12. Sigurnost opskrbnog lanca za umjetnu inteligenciju
- **Verifikacija komponenti**: Provjeravati podrijetlo, integritet i sigurnost svih AI komponenti (modeli, ubacivanja, API-ji)
- **Upravljanje ovisnostima**: Održavati aktualni inventar svih softverskih i AI ovisnosti s praćenjem ranjivosti
- **Pouzdani repozitoriji**: Koristiti provjerene, pouzdane izvore za sve AI modele, biblioteke i alate
- **Nadzor opskrbnog lanca**: Kontinuirano nadzirati kompromitacije u pružateljima AI usluga i repozitorijima modela

## Napredni sigurnosni obrasci

### Naslijeđene bilješke

[Roots, Sampling, Logging i DCR označeni su kao zastarjeli, nisu uklonjeni](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Dajte prednost eksplicitnim argumentima, izravnim API-jima pružatelja LLM-ova, stderr/OpenTelemetry,
i CIMD-u ili prethodnoj registraciji. Zadržano zapisivanje protokola koristi se po zahtjevu
`_meta["io.modelcontextprotocol/logLevel"]`, a ne `logging/setLevel`.

### Arhitektura nulte povjerenja za MCP
- **Nikad ne vjeruj, uvijek provjeri**: Implementirati kontinuiranu provjeru za sve MCP sudionike
- **Mikrosegmentacija**: Izolirati MCP komponente uz granularne mrežne i identitetske kontrole
- **Uvjetni pristup**: Implementirati kontrolu pristupa temeljenu na riziku koja se prilagođava kontekstu i ponašanju
- **Kontinuirana procjena rizika**: Dinamički vrednovati sigurnosni položaj temeljem trenutačnih pokazatelja prijetnji

### Implementacija AI koja štiti privatnost
- **Minimizacija podataka**: Izlagati samo minimalno potrebne podatke za svaku MCP operaciju
- **Diferencijalna privatnost**: Implementirati tehnike očuvanja privatnosti pri obradi osjetljivih podataka
- **Homomorfna enkripcija**: Koristiti napredne enkripcijske tehnike za sigurno izvođenje računa nad šifriranim podacima
- **Federirano učenje**: Implementirati distribuirane pristupe učenju koji očuvaju lokalitet i privatnost podataka

### Odgovor na incidente za AI sustave
- **Postupci za incidente specifične za AI**: Razviti procedure odgovora na incidente prilagođene prijetnjama specifičnim za AI i MCP
- **Automatizirani odgovor**: Implementirati automatizirano zadržavanje i sanaciju za uobičajene sigurnosne incidente AI-a  
- **Forenzičke sposobnosti**: Održavati spremnost za forenzičku analizu kompromisa AI sustava i proboja podataka
- **Postupci oporavka**: Uspostaviti postupke za oporavak od trovanja AI modela, napada ubrizgavanjem upita i kompromisa usluga

## Resursi i standardi za implementaciju

### 🏔️ Praktična sigurnosna edukacija
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Sveobuhvatna praktična radionica za zaštitu MCP servera u Azureu
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Referentna arhitektura i upute za implementaciju OWASP MCP Top 10

### Službena MCP dokumentacija
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Trenutačna MCP specifikacija protokola
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Službene sigurnosne smjernice
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Obrasci autorizacije preko HTTP-a
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Zahtjevi za prijenos podataka

### Microsoft sigurnosna rješenja
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Napredna zaštita od ubrizgavanja upita
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Sveobuhvatno filtriranje AI sadržaja
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Upravljanje identitetom i pristupom za poduzeća
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Sigurno upravljanje tajnama i vjerodajnicama
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Skeniranje sigurnosti lanca opskrbe i koda

### Sigurnosni standardi i okviri
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Trenutačne sigurnosne smjernice za OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Rizici sigurnosti web aplikacija
- [OWASP Top 10 za LLM-ove](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Sigurnosni rizici specifični za umjetnu inteligenciju
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Sveobuhvatan okvir upravljanja rizicima za AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sustavi upravljanja informacijskom sigurnošću

### Vodiči za implementaciju i tutorijali
- [Azure API Management kao MCP pristupnik za autentifikaciju](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Obrasci autentifikacije za poduzeća
- [Microsoft Entra ID s MCP poslužiteljima](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integracija davatelja identiteta
- [Implementacija sigurnog pohranjivanja tokena](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Najbolje prakse upravljanja tokenima
- [Povjerljiva umjetna inteligencija](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Zaštitite podatke i modele tijekom upotrebe povjerljivim računalstvom

### Napredni sigurnosni resursi
- [Microsoftov životni ciklus razvoja sigurnosti](https://www.microsoft.com/sdl) - Sigurne razvojne prakse
- [Smjernice za AI red teaming](https://learn.microsoft.com/security/ai-red-team/) - Sigurnosno testiranje specifično za AI
- [Modeliranje prijetnji za AI sustave](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologija modeliranja prijetnji za AI
- [Inženjerstvo privatnosti za AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Tehnike AI-ja koje čuvaju privatnost

### Usklađenost i upravljanje
- [Usklađenost AI-ja s GDPR-om](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Usklađenost sustava umjetne inteligencije s propisima o privatnosti
- [Okvir upravljanja umjetnom inteligencijom](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Odgovorna provedba umjetne inteligencije
- [SOC 2 za AI usluge](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Sigurnosne kontrole za pružatelje AI usluga
- [Usklađenost AI-ja s HIPAA-om](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Zahtjevi za usklađenost umjetne inteligencije u zdravstvu

### DevSecOps i automatizacija
- [DevSecOps cjevovod za AI](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Sigurni razvojni cjevovodi za AI
- [Automatizirano sigurnosno testiranje](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Kontinuirana sigurnosna provjera
- [Sigurnost infrastrukture kao koda](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Sigurna implementacija infrastrukture
- [Sigurnost kontejnera za AI](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Sigurnost kontejnerizacije AI radnih opterećenja

### Nadzor i odgovor na incidente  
- [Azure Monitor za AI radna opterećenja](https://learn.microsoft.com/azure/azure-monitor/overview) - Sveobuhvatna rješenja za nadzor
- [Odgovor na sigurnosne incidente u AI sustavima](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Postupci za incidente specifični za AI
- [SIEM za AI sustave](https://learn.microsoft.com/azure/sentinel/overview) - Upravljanje sigurnosnim informacijama i događajima
- [Obavještajni podaci o prijetnjama u Microsoft Sentinelu](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integrirajte izvore obavještajnih podataka o prijetnjama u sigurnosni nadzor

## 🔄 Kontinuirano unapređenje

### Budite u toku s razvijajućim standardima
- **Ažuriranja MCP specifikacija**: Pratite službene promjene MCP specifikacija i sigurnosne savjete
- **Obavještajni podaci o prijetnjama**: Pretplatite se na sigurnosne feedove prijetnji AI i baze podataka ranjivosti  
- **Sudjelovanje zajednice**: Sudjelujte u MCP sigurnosnim diskusijama i radnim skupinama zajednice
- **Redovita procjena**: Provedite tromjesečne procjene sigurnosnog stanja i prema tome ažurirajte prakse

### Doprinoseći sigurnosti MCP-a
- **Sigurnosna istraživanja**: Doprinesite MCP sigurnosnim istraživanjima i programima otkrivanja ranjivosti
- **Dijeljenje najboljih praksi**: Dijelite sigurnosne implementacije i naučene lekcije sa zajednicom
- **Razvoj standarda**: Sudjelujte u razvoju MCP specifikacije i stvaranju sigurnosnih standarda
- **Razvoj alata**: Razvijajte i dijelite sigurnosne alate i knjižnice za MCP ekosustav

---

*Ovaj dokument odražava najbolje sigurnosne prakse MCP-a od 9. rujna 2026.,
na temelju MCP specifikacije `2026-07-28`. Sigurnosne prakse trebaju se redovito
pregledavati kako se protokol i prijeteći krajolik razvijaju.*

## Zaključak

Autorizirajte svaku operaciju neovisno, tretirajte vanjski sadržaj kao nepouzdan,
i zaštitite stanje bez oslanjanja na posjedovanje ručke.

## Što slijedi

- Prethodno: [Sigurnosna lekcija](./README.md)
- Sljedeće (neobavezno): [Najbolje sigurnosne prakse za MCP](./mcp-security-best-practices.md)
- Povratak na: [Pregled sigurnosnog modula](./README.md)
- Nastavite glavnim putem: [Jednostavna autentifikacija](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->