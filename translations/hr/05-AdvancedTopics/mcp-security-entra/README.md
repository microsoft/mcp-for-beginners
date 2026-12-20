# Microsoft Entra ID i autorizacija MCP-a

Ova je lekcija namijenjena za [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Lokalne vježbe u Pythonu koriste Python **3.13.17**, `mcp` **2.3.0**, i
`azure-identity` **1.27.0**. Zaštićeni
[primjer u Javi](../mcp-oauth2-demo/README.md) koristi Javu **25.0.5.1+2**,
Spring AI **2.1.0**, i MCP Java SDK **2.2.0**.

**Faza 3 · Srednja razina · Procijenjeno trajanje 60–120 minuta**, bez postavljanja,
preuzimanja i dodjele resursa u oblaku. Najprije dovršite [Sigurnost modula 02](../../02-Security/README.md),
[jednostavnu autentifikaciju](../../03-GettingStarted/11-simple-auth/README.md),
i [lokalnu lekciju o OAuthu](../mcp-oauth2-demo/README.md).

Microsoft Entra ID davatelj je identiteta. Izdaje tokene koje zasebno
konfigurirani MCP poslužitelj može provjeriti; samo registriranje aplikacije ne
štiti krajnju točku.

U nastavku se upotrebljavaju ovi pojmovi:

| Pojam | Značenje |
| --- | --- |
| Izdavatelj | Autorizacijski poslužitelj koji je izdao token |
| Publika | Resurs kojem je token namijenjen |
| Opseg ili uloga | Dopuštenje zatraženo ili dodijeljeno za neku operaciju |
| JWT | JSON Web Token koji sadržava potpisane zahtjeve, kao što su izdavatelj i publika |
| OIDC | OpenID Connect, identitetski sloj izgrađen na OAuthu |
| SSRF | Krivotvorenje zahtjeva na strani poslužitelja, pri kojem se poslužitelj navede da dohvaća nepredviđeno odredište |
| PKCE | Proof Key for Code Exchange, mehanizam koji povezuje autorizacijski kod s klijentom koji ga je zatražio |
| CIMD | Client ID Metadata Documents, način objavljivanja podataka o registraciji klijenta |
| DCR | Dynamic Client Registration, zastarjeli mehanizam registracije u trenutačnoj specifikaciji MCP-a |

## Ciljevi učenja

- Razlikovati javne i povjerljive OAuth klijente od MCP poslužitelja.
- Isplanirati registracije u Entri za udaljeni MCP resurs.
- Provjeravati publiku, izdavatelja, opsege i uloge aplikacije pri svakoj operaciji.
- Odvojiti autorizaciju MCP-a od vjerodajnica za Foundry nizvodno.
- Ispitati granice lokalne autorizacije prije implementacije koja ovisi o vjerodajnicama.

## Uloge i tijek

MCP poslužitelj zaštićeni je resurs. MCP klijent pribavlja pristupni token
za taj resurs. Entra ID vanjski je davatelj identiteta i
autorizacije; model nije nijedna od tih komponenti.

Aplikacija za stolno računalo ili preglednik obično je **javni klijent**, bez obzira na to je li njezin
MCP poslužitelj lokalni ili udaljeni. Ne može sigurno pohraniti tajnu klijenta.
Daemon sa zaštićenim vjerodajnicama **povjerljivi je klijent**. Sama lokacija poslužitelja ne određuje vrstu klijenta.
Za interaktivni HTTP klijent:

Pročitajte izazov 401 poslužitelja i metapodatke zaštićenog resursa iz RFC-a 9728.

1. Otkrijte odabrani autorizacijski poslužitelj putem provjerenih OAuth
2. i OIDC metapodataka./Upotrijebite unaprijed registriranog klijenta ili CIMD ako ih davatelj podržava.
3. Zatražite autorizacijski kod uz PKCE S256, zaštitu parametra state i
4. indikator RFC-a 8707
   za ovaj MCP resurs. `resource` Prije zamjene koda usporedite eventualno prisutni izdavatelj u autorizacijskom odgovoru
5. točno sa zabilježenim izdavateljem. Ako metapodaci navode podršku za izdavatelja,
   `iss` odbacite i odgovor u kojem izdavatelj nedostaje
   također. `iss` Uključite isti indikator resursa i u zahtjev za token.
6. Šaljite pristupni token vezan uz publiku u svakom HTTP zahtjevu MCP-a.
7. Nemojte normalizirati izdavatelja iz autorizacijskog odgovora prije usporedbe.

Pohranite vjerodajnice pod nazivom autorizacijskog poslužitelja koji ih je izdao, a ne samo pod
nazivom za prikaz poslužitelja. DCR je zastario; ako ga održavate radi kompatibilnosti,
upotrijebite ispravan
i registraciju povezanu s izdavateljem. `application_type` Registracije aplikacija Entra i podržani parametri tokena ovise o vašem

stanaru i odabranom tijeku. Provjerite integraciju prema aktualnim smjernicama
za Entru i MCP; nemojte tvrditi da je protokol usklađen samo zato što
funkcionira generički OAuth token nositelj.
Promišljeno konfigurirajte udaljeni resurs

## Registrirajte aplikaciju resursa i izložite usko definirana delegirana

dopuštenja i
ili uloge aplikacije. Zasebno registrirajte klijenta s/odgovarajućom vrstom javnog
ili povjerljivog klijenta te točnim URI-jima za preusmjeravanje. Upotrijebite/pouzdanog izdavatelja specifičnog za stanara, osim ako niste izričito implementirali i
testirali pravila povjerenja za više stanara.
Poslužitelj resursa mora provjeriti potpis JWT-a pomoću pouzdanih ključeva izdavatelja,

izdavatelja, očekivane publike, vremenskih zahtjeva te opsega ili uloga
potrebnih za svaki alat. Nije dovoljno prihvatiti bilo koji token poznatog stanara.
Sigurno pohranjujte ključeve i podržite njihovu rotaciju; nemojte isključivati provjeru potpisa
ni valjanosti tokena ako dohvat metapodataka ne uspije.
Objavite točne metapodatke zaštićenog resursa i koristan izazov putem

svoje MCP aplikacije ili pristupnika. Sama registracija aplikacije Entra
ne objavljuje metapodatke iz RFC-a 9728 za vašu MCP krajnju točku.
Kontrole transporta i aplikacije

## Udaljene krajnje točke posluživajte putem HTTPS-a. Za lokalni HTTP povežite se na

i `127.0.0.1` provjeravajte Host i Origin prema izričitim popisima dopuštenih vrijednosti radi ublažavanja napada
ponovnim povezivanjem DNS-a. Dohvaćanje metapodataka OAuth-a putem
CIMD-a tretirajte kao granicu izloženu SSRF-u, uključujući provjere/preusmjeravanja i ponovnog razrješavanja DNS-a.
Nemojte prosljeđivati ulazni token Foundryja ili Grapha MCP-u niti neizmijenjeni MCP token

nizvodnom resursu. Nabavite zasebnu autoriziranu vjerodajnicu za nizvodni resurs.
Ako djelujete kao OAuth proxy, prije uzvodnog tijeka provedite privolu korisnika
za svakog klijenta; postojeći kolačić privole za uzvodni sustav nije dovoljan.
MCP je bez stanja: metapodaci klijenta nisu identitet. Kada aplikacija pohranjuje

stanje između zahtjeva, povežite pristup s provjerenim pozivateljem i ponovno provjerite
autorizaciju pri svakoj upotrebi. Kontrolni popis za sigurnost u fazi 5
detaljnije obrađuje identifikatore i zahtjeve s više razmjena. [Vježbajte granicu autorizacije](../mcp-security/README.md)
Upotrijebite

## MCP pozdrav zaštićen OAuthom

kako biste naučili o metapodacima, [tokenima vezanim uz resurs, provjeri izdavatelja](../mcp-oauth2-demo/README.md) i provjeri publike te modernim pozivima alata.
Njegov autorizacijski poslužitelj u procesu lokalni je testni sklop za komunikaciju između strojeva,/a ne Entra ID
i ne implementira PKCE za preglednik ni CIMD.
**Most**, Foundry

koristi [za zasebnu vezu s oblakom i](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
službeni moderni MCP klijent za lokalni podproces. Testovi lažiraju Foundry `DefaultAzureCredential` i ispituju granice odobravanja i čišćenja bez vjerodajnica.
Lokalna vježba ne obuhvaća prijavu uživo u Entru, privolu stanara, otkrivanje vanjskog
autorizacijskog poslužitelja ni implementaciju u Azure. Za to su potrebni

konfigurirani stanar i resursi. Dovršite te testove prije nego što implementaciju opišete kao
zaštićenu Entra ID-jem.
Vježba
Zabilježite planiranog izdavatelja, URI MCP resursa

## i publiku, delegirane opsege ili

uloge aplikacije, URI za preusmjeravanje i vrstu klijenta. Ispitajte pogrešnog izdavatelja, pogrešnu/publiku, istekli token, nedostajući opseg, izmijenjene metapodatke i odbijenu privolu.
Nikad nemojte lijepiti stvarne tokene u izvorni kod, bilježnice, testne podatke ni tekst prijave problema.
Za lokalnu provjeru ponovno pogledajte naredbu u primjeru OAutha
.

Testovi bi trebali završiti s `mvn clean verify` i pokazati autorizaciju vezanu uz resurs
bez stanara Entra. Ako lokalna provjera ne uspije, prije nastavka upotrijebite Mavenovu `BUILD SUCCESS` poruku o pogrešci i korake za otklanjanje poteškoća iz lekcije o OAuthu.
Provjerite svoje razumijevanje
Ovlašćuje li valjan token iz vašeg stanara automatski pristup svakom MCP alatu?

## Ne. Poslužitelj mora provjeriti i namijenjenu publiku te provjeriti opsege

ili uloge potrebne za svaku operaciju. Lokalna vježba ne provjerava
implementaciju Entra uživo.
Reference
Autorizacija MCP-a

## Najbolje sigurnosne prakse za MCP

- [Microsoftova platforma za identitete](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Autentifikacija Entra u Foundryju](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Što slijedi](https://learn.microsoft.com/entra/identity-platform/)
- [Prethodno](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## OAuth

**Sljedeće:** [testiranje implementacija MCP-a](../mcp-oauth2-demo/README.md) ·
**pa implementacija.:** [Ponovno pogledajte](../../03-GettingStarted/08-testing/README.md),
integraciju agenta Foundry
u fazi 5. [Ponovno pogledajte integraciju agenta Foundry](../mcp-foundry-agent-integration/README.md)
u fazi 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->