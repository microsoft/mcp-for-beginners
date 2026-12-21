# Najboljše prakse za varnost MCP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Raven:** Referenčni priročnik za srednje in napredne uporabnike. **Predvideni čas:** 30 minut,
brez časa za nastavitev.

**Predpogoji:** Najprej dokončajte [lekcijo o varnosti](./README.md) .
**JWT** je oblika žetona, ki vsebuje trditve; njegova ciljna skupina določa predvideni
servis, njegov obseg pa dovoljena opravila. V
[naprednih izrazih](./README.md#terms-for-the-advanced-references) so pojasnjeni MRTR,
PKCE in registracija odjemalca.

## Učni cilji

Po branju tega priročnika boste znali:

- razlikovati med preverjanjem žetonov, lastništvom stanja in preverjanjem vsebine orodij.
- izbrati razdelke varnostnega kontrolnega seznama, ki so primerni za pregled strežnika.

## Izberite pot pregleda

Začnite z varnostjo žetonov, ročicami stanja, grožnjami, značilnimi za UI, in dovoljenji
(razdelki 1–4). Razdelki 5–12 obravnavajo neobvezne operativne in poslovne
prakse. Za vsak nadzor določite komponento, ki ga uveljavlja, in
dokaze, ki bi jih pregledali; sam kontrolni seznam ne zavaruje strežnika.

**Preverjanje:** Če klicatelj predloži veljaven žeton za drug strežnik, ali naj ga
ta strežnik sprejme? Ne. Žeton mora biti izdan za ta strežnik in izpolnjevati njegove
zahteve glede avtorizacije, vključno z morebitnim zahtevanim obsegom.

> **Pomembno:** Ta dokument odraža
> [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> in uradne
> [najboljše prakse za varnost MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Upoštevajte [specifikacijo avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
in [trenutni kontrolni seznam za model zahtev](./README.md#secure-the-current-request-model).
Za [izvedljiv primer avtorizacije](./samples/cimd-dcr-auth/README.md) vadite
preverjanje JWT pri vsaki zahtevi in obsege, določene za posamezno opravilo.

## Trenutne meje protokola

MCP `2026-07-28` je brez stanja: ni `initialize`, glav zaglavij protokolarne seje ali
samostojnega toka GET. Zmogljivosti odkrijte z `server/discover` in pošljite
rezervirana `_meta` polja pri vsaki zahtevi. Pri HTTP zrcalite različico,
metodo in poimenovano operacijo v `MCP-Protocol-Version`, `Mcp-Method`, in
`Mcp-Name`. Preverite `Host` in morebitni `Origin`.

Rezultati vsebujejo `resultType`; namige za predpomnjenje, odvisne od klicatelja, ohranite zasebne in
znova avtorizirajte predpomnjene bralne operacije. Dodatni vhod uporablja MRTR, ne neodvisnih
zahtev, ki jih sproži strežnik. Celovitostno zaščiteno vezavo `requestState` privežite na
klicatelja, izvirno operacijo in čas poteka; pri ponovnih poskusih znova izvedite avtorizacijo in po potrebi uveljavite
enkratno uporabo.

## 🏔️ Praktično usposabljanje za varnost

Za praktične izkušnje z implementacijo priporočamo delavnico **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** – celovito vodeno odpravo za zaščito strežnikov MCP v Azure. Delavnica obravnava vsa tveganja OWASP MCP Top 10 po metodologiji »ranljivo → izkoriščanje → popravek → preverjanje«.

Vse prakse v tem dokumentu so skladne z **[vodnikom OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** za smernice glede implementacije, specifične za Azure.

## Temeljne varnostne prakse za implementacije MCP

Protokol Model Context prinaša edinstvene varnostne izzive, ki presegajo
tradicionalno varnost programske opreme. Te prakse obravnavajo temeljne
zahteve in grožnje, značilne za MCP, vključno z vbrizgavanjem pozivov, zastrupljanjem orodij,
ugrabitvijo ročic stanja, težavami zmede namestnika in ranljivostmi
posredovanja žetonov.

### **OBVEZNE varnostne zahteve** 

**Ključne zahteve iz specifikacije MCP:**

> **NE SMEJO**: strežniki MCP **NE SMEJO** sprejemati žetonov, ki niso bili izrecno izdani za strežnik MCP
> 
> **MORAJO**: strežniki MCP, ki izvajajo avtorizacijo, **MORAJO** preveriti VSE dohodne zahteve
>  
> **NE SMEJO**: strežniki MCP **NE SMEJO** obravnavati posedovanja ročice stanja kot preverjanja pristnosti
>
> **MORAJO**: proxy strežniki MCP, ki uporabljajo statični ID odjemalca tretje osebe, **MORAJO**
> pridobiti soglasje za vsakega odjemalca MCP, preden posredujejo avtorizacijo

---

## 1. **Varnost žetonov in preverjanje pristnosti**

**Nadzori preverjanja pristnosti in avtorizacije:**
   - **Temeljit pregled avtorizacije**: Izvedite celovite preglede logike avtorizacije strežnika MCP in zagotovite, da lahko do virov dostopajo samo predvideni uporabniki in odjemalci
   - **Vključitev zunanjega ponudnika identitete**: Namesto lastne implementacije preverjanja pristnosti uporabite uveljavljene ponudnike identitete, kot je Microsoft Entra ID
   - **Preverjanje ciljne skupine žetona**: Vedno preverite, ali so bili žetoni izrecno izdani za vaš strežnik MCP – nikoli ne sprejmite žetonov nadaljnjih ponudnikov
   - **Ustrezno upravljanje življenjskega cikla žetonov**: Uvedite varno rotacijo žetonov in pravilnike poteka ter preprečite napade s ponovnim predvajanjem žetonov
   - **Odkrivanje virov**: Objavite metapodatke RFC 9728 in `resource_metadata`
     izziv; vključite RFC 8707 `resource` v zahteve za avtorizacijo in žeton
   - **Vezava na izdajatelja**: Registracije in žetone shranjujte s ključem izdajatelja ter
     se znova registrirajte pri novo izbranem avtorizacijskem strežniku

**Zaščiteno shranjevanje žetonov:**
   - Za vse skrivnosti uporabite Azure Key Vault ali podobno varno shrambo poverilnic
   - Uvedite šifriranje žetonov v mirovanju in med prenosom
   - Redno menjavanje poverilnic in spremljanje nepooblaščenega dostopa

## 2. **Varnost ročic stanja in prenosa**

**Prakse varnega stanja aplikacije:**

- **Neprosojne ročice stanja**: Za stanje aplikacije, ki se ohranja
   med zahtevami, uporabite varne, nedeterministične ročice
- **Vezava na posameznega uporabnika**: Ročice na strani strežnika povežite s preverjenim
   glavnim uporabnikom in zavrnite njihovo ponovno uporabo med uporabniki
- **Upravljanje življenjskega cikla**: Ročice potečejo in prekličite, da omejite obdobja
   ranljivosti
- **Avtorizacija vsake zahteve**: Ročice stanja nikoli ne obravnavajte kot preverjanje pristnosti;
   avtorizirajte vsako zahtevo, ki jo vsebuje

**Varnost transportne plasti:**

- Za oddaljene prenose HTTP v produkciji zahtevajte HTTPS
- Za lokalne strežnike stdio uporabite izolacijo procesov in poverilnice okolja
- Nastavite sodoben TLS z ustrezno rotacijo in preverjanjem potrdil

## 3. **Zaščita pred grožnjami, značilnimi za UI** 🤖

**Obramba pred vbrizgavanjem pozivov:**
   - **Microsoft Prompt Shields**: Uvedite AI Prompt Shields za napredno odkrivanje in filtriranje zlonamernih navodil
   - **Preverjanje vhodnih podatkov**: Preverite argumente in uveljavite avtorizacijo; samo preverjanje vhodnih podatkov ne prepreči vseh napadov z vbrizgavanjem pozivov ali zmedo namestnika
   - **Meje vsebine**: Izhod orodij, besedilo virov in metapodatke obravnavajte kot
     nezaupanja vredne podatke. Ločila in klasifikatorji niso nadzori avtorizacije

**Preprečevanje zastrupljanja orodij:**
   - **Preverjanje metapodatkov orodij**: Uvedite preverjanje celovitosti definicij orodij in spremljajte nepričakovane spremembe
   - **Spremljanje dinamičnih orodij**: Spremljajte izvajanje med delovanjem in nastavite opozarjanje na nepričakovane vzorce izvajanja
   - **Poteki odobritev**: Za spremembe orodij in zmožnosti zahtevajte izrecno odobritev uporabnika

## 4. **Nadzor dostopa in dovoljenja**

**Načelo najmanjših pravic:**
   - Strežnikom MCP podelite samo najmanjša dovoljenja, potrebna za predvideno delovanje
   - Uvedite nadzor dostopa na podlagi vlog (RBAC) z natančno določenimi dovoljenji
   - Redno pregledujte dovoljenja in nenehno spremljajte stopnjevanje privilegijev

**Nadzor dovoljenj med izvajanjem:**
   - Uporabite omejitve virov za preprečevanje napadov z izčrpavanjem virov
   - Za okolja izvajanja orodij uporabite izolacijo vsebnikov  
   - Po kanonizaciji in razrešitvi simbolnih povezav omejite dostop do datotečnega sistema;
     izrecni argumenti poti in URI-ji virov ne podeljujejo dovoljenj
   - Za skrbniške funkcije uvedite dostop po potrebi

## 5. **Varnost vsebine in spremljanje**

**Uvajanje varnosti vsebine:**
   - **Vključitev Azure Content Safety**: Uporabite Azure Content Safety za odkrivanje škodljive vsebine, poskusov pobega iz omejitev in kršitev pravilnikov
   - **Vedenjska analiza**: Uvedite spremljanje vedenja med izvajanjem za odkrivanje nepravilnosti pri izvajanju strežnika MCP in orodij
   - **Celovito beleženje**: Zabeležite vse poskuse preverjanja pristnosti, klice orodij in varnostne dogodke v varno shrambo, odporno proti nedovoljenim spremembam

**Nenehno spremljanje:**
   - Opozorila v realnem času za sumljive vzorce in poskuse nepooblaščenega dostopa  
   - Vključitev v sisteme SIEM za centralizirano upravljanje varnostnih dogodkov
   - Redni varnostni pregledi in penetracijsko testiranje implementacij MCP

## 6. **Varnost dobavne verige**

**Preverjanje komponent:**
   - **Pregledovanje odvisnosti**: Uporabite samodejno pregledovanje ranljivosti za vse odvisnosti programske opreme in komponente UI
   - **Preverjanje izvora**: Preverite izvor, licenciranje in celovitost modelov, virov podatkov in zunanjih storitev
   - **Podpisani paketi**: Uporabljajte kriptografsko podpisane pakete in pred namestitvijo preverite podpise

**Varni razvojni cevovod:**
   - **GitHub Advanced Security**: Uvedite pregledovanje skrivnosti, analizo odvisnosti in statično analizo CodeQL
   - **CI/Varnost CD**: Vključite preverjanje varnosti v celotne avtomatizirane namestitvene cevovode
   - **Celovitost artefaktov**: Uvedite kriptografsko preverjanje nameščenih artefaktov in konfiguracij

## 7. **Varnost OAuth in preprečevanje zmede namestnika**

**Implementacija OAuth 2.1:**

- **PKCE**: Uporabite tok avtorizacijske kode z metodo **S256**
- **Registracija odjemalca**: Dajte prednost dokumentom metapodatkov ID-ja odjemalca ali
  predhodni registraciji; zastarelo dinamično registracijo odjemalcev uporabite samo kot
  rezervno možnost za združljivost
- **Izrecno soglasje**: Proxyji MCP, ki uporabljajo statični ID odjemalca tretje osebe, morajo
  pridobiti soglasje za vsakega odjemalca MCP, preden posredujejo avtorizacijo
- **Preverjanje URI-ja za preusmeritev**: Zahtevajte natančno preverjanje URI-ja za preusmeritev in ID-ja odjemalca
- **Izdajatelj odgovora**: Primerjajte morebitni RFC 9207 `iss` natančno z
  preverjenim izdajateljem, zabeleženim pred preusmeritvijo, tudi če ni bil oglaševan.
  Če je bila podpora oglaševana, pred izmenjavo kode zavrnite manjkajoči `iss` parameter
- **CIMD in SSRF pri odkrivanju**: Preverite identiteto metapodatkov in URI-je za preusmeritev.
  Omejite odhodne povezave, razrešene naslove IP, preusmeritve, spremembe DNS, velikosti odgovorov in
  časovne omejitve; ne predpostavljajte, da je URL HTTPS varen za pridobivanje

### Opombe o starejših možnostih

[Roots, Sampling, Logging in DCR so zastareli,](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
v tej izdaji pa niso odstranjeni. Dajte prednost izrecnim argumentom poti z omejenim dostopom,
neposrednim API-jem ponudnikov, stderr,/OpenTelemetry ter CIMD ali predhodni registraciji.
Če ohranite beleženje protokola, nastavite `io.modelcontextprotocol/logLevel` v
vsaki zahtevi `_meta`; ne uporabljajte trajne nastavitve ravni beleženja.

**Varnost proxyja:**

- Preprečite obid avtorizacije z izkoriščanjem statičnega ID-ja odjemalca
- Uvedite ustrezne postopke soglasja za dostop do API-jev tretjih oseb
- Spremljajte krajo avtorizacijskih kod in nepooblaščen dostop do API-jev

## 8. **Odziv na incidente in obnovitev**

**Zmogljivosti za hiter odziv:**
   - **Samodejni odziv**: Uvedite samodejne sisteme za rotacijo poverilnic in omejevanje groženj
   - **Postopki povrnitve**: Možnost hitre povrnitve na znane dobre konfiguracije in komponente
   - **Forenzične zmogljivosti**: Podrobne revizijske sledi in dnevniki za preiskovanje incidentov

**Komunikacija in usklajevanje:**
   - Jasni postopki stopnjevanja za varnostne incidente
   - Vključitev v organizacijske ekipe za odziv na incidente
   - Redne simulacije varnostnih incidentov in namizne vaje

## 9. **Skladnost in upravljanje**

**Skladnost s predpisi:**
   - Zagotovite, da implementacije MCP izpolnjujejo zahteve, specifične za panogo (GDPR, HIPAA, SOC 2)
   - Uvedite razvrščanje podatkov in nadzore zasebnosti za obdelavo podatkov z UI
   - Vzdržujte celovito dokumentacijo za revizije skladnosti

**Upravljanje sprememb:**
   - Formalni postopki varnostnega pregleda za vse spremembe sistemov MCP
   - Nadzor različic in postopki odobritve sprememb konfiguracije
   - Redne ocene skladnosti in analiza vrzeli

## 10. **Napredni varnostni nadzori**

**Arhitektura ničelnega zaupanja:**
   - **Nikoli ne zaupajte, vedno preverjajte**: Nenehno preverjanje uporabnikov, naprav in povezav
   - **Mikrosegmentacija**: Podrobni omrežni nadzori, ki izolirajo posamezne komponente MCP
   - **Pogojni dostop**: Nadzori dostopa na podlagi tveganja, ki se prilagajajo trenutnemu kontekstu in vedenju

**Zaščita aplikacij med izvajanjem:**
   - **Samozaščita aplikacij med izvajanjem (RASP)**: Uvedite tehnike RASP za zaznavanje groženj v realnem času
   - **Spremljanje delovanja aplikacij**: Spremljajte nepravilnosti v delovanju, ki lahko kažejo na napade
   - **Dinamični varnostni pravilniki**: Uvedite varnostne pravilnike, ki se prilagajajo trenutni pokrajini groženj

## 11. **Vključitev v varnostni ekosistem Microsoft**

**Celovita varnost Microsoft:**
   - **Microsoft Defender for Cloud**: Upravljanje varnostne drže v oblaku za delovne obremenitve MCP
   - **Azure Sentinel**: Zmogljivosti SIEM in SOAR, zasnovane za oblak, za napredno zaznavanje groženj
   - **Microsoft Purview**: Upravljanje podatkov in skladnost za delovne tokove UI in vire podatkov

**Upravljanje identitet in dostopa:**
   - **Microsoft Entra ID**: Upravljanje identitet v podjetju s pravilniki pogojnega dostopa
   - **Upravljanje privilegiranih identitet (PIM)**: Dostop po potrebi in postopki odobritve za skrbniške funkcije
   - **Zaščita identitete**: Pogojni dostop na podlagi tveganja in samodejni odziv na grožnje

## 12. **Nenehen razvoj varnosti**

**Ohranjanje aktualnosti:**
   - **Spremljanje specifikacij**: Redno pregledujte posodobitve specifikacije MCP in spremembe varnostnih smernic
   - **Obveščevalni podatki o grožnjah**: Vključitev virov podatkov o grožnjah, specifičnih za UI, in kazalnikov ogroženosti
   - **Sodelovanje v varnostni skupnosti**: Aktivno sodelujte v varnostni skupnosti MCP in programih za razkrivanje ranljivosti

**Prilagodljiva varnost:**
   - **Varnost strojnega učenja**: Uporabite zaznavanje nepravilnosti na podlagi strojnega učenja za prepoznavanje novih vzorcev napadov
   - **Napovedna varnostna analitika**: Uvedite napovedne modele za proaktivno prepoznavanje groženj
   - **Avtomatizacija varnosti**: Samodejno posodabljajte varnostne pravilnike na podlagi obveščevalnih podatkov o grožnjah in sprememb specifikacij

---

## **Ključni varnostni viri**

### **Uradna dokumentacija MCP**
- [Specifikacija MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Najboljše varnostne prakse za MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Specifikacija avtorizacije MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Varnostni viri OWASP za MCP**
- [Varnostni vodnik OWASP za MCP v Azure](https://microsoft.github.io/mcp-azure-security-guide/) - Obsežen seznam desetih najpomembnejših varnostnih tveganj MCP po OWASP z izvedbo v Azure
- [Deset najpomembnejših varnostnih tveganj MCP po OWASP](https://owasp.org/www-project-mcp-top-10/) - Uradna varnostna tveganja MCP po OWASP
- [Delavnica na vrhu o varnosti MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Praktično varnostno usposabljanje za MCP v Azure

### **Microsoftove varnostne rešitve**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Varnost Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Varnostni standardi**
- [Najboljše prakse za varnost OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [Deset najpomembnejših tveganj za velike jezikovne modele po OWASP](https://genai.owasp.org/)
- [Okvir NIST za obvladovanje tveganj umetne inteligence](https://www.nist.gov/itl/ai-risk-management-framework)

### **Vodniki za izvedbo**
- [Prehod za preverjanje pristnosti MCP v Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID s strežniki MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Varnostno obvestilo:** Varnostne prakse MCP se hitro razvijajo. Vedno preverite
> glede na trenutno [specifikacijo MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> in [uradno varnostno dokumentacijo](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> pred izvedbo.

## Ključna ugotovitev

Preverjanje žetonov, odločitve o dostopu, preverjanja lastništva stanja in pregledovanje vsebine
ščitijo različne meje. Nobeno od teh ne nadomešča drugih.

## Kaj sledi

- Prejšnje: [Varnostni hitri pregled](./mcp-best-practices.md)
- Izbirno naslednje: [Varnostni kontrolniki MCP](./mcp-security-controls.md)
- Nazaj na: [Pregled varnostnega modula](./README.md)
- Nadaljujte po osnovni poti: [Preprosto preverjanje pristnosti](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->