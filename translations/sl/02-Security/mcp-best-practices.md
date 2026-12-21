# Hiter pregled varnosti MCP

Ta lekcija se osredotoča na [Specifikacija MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Raven:** Vmesni referenčni priročnik. **Predvideni čas:** 30 minut, brez
priprave.

**Predpogoji:** Dokončajte [varnostno lekcijo](./README.md) najprej. Pri
žetonu **občinstvo** določa storitev, za katero je namenjen; njegov **obseg**
Oglejte si [napredne izraze](./README.md#terms-for-the-advanced-references)
za terminologijo OAuth in zahtevkov.

## Cilji učenja

Po branju tega referenčnega gradiva boste znali:

- Prepoznajte preverjanja preverjanja pristnosti, pooblastil in obravnave vnosa za orodje.
- Pojasnite, zakaj oznaka stanja ali filter vsebine ne podeljuje dovoljenja.

## Kako uporabljati ta referenčni priročnik

Pri prvem pregledu se osredotočite na obvezne varnostne ukrepe, validacijo vhodnih podatkov,
preverjanje pristnosti in stanje aplikacije. Preostali razdelki so neobvezne
ideje za zahtevnejše uvedbe, ne pa seznam izdelkov, ki jih morate namestiti.
Če na primer orodje prebere datoteko, preverite, ali jo klicatelj sme prebrati
in ali razrešena pot ostane znotraj dovoljenega imenika.

**Preverjanje:** Ali nepredvidljiv ročaj datoteke zadostuje za odobritev branja?
Ne. Pri vsaki zahtevi preverite klicatelja in njegov dostop do te konkretne datoteke.
Uporabite [referenco kontrolnikov](./mcp-security-controls.md) za podrobnejši pregled.

Ta obsežen vodič predstavlja ključne varnostne najboljše prakse za
implementacijo sistemov Model Context Protocol (MCP) na podlagi
**MCP specifikacije 2026-07-28** in trenutnih industrijskih standardov. Te
prakse naslovijo tako tradicionalne varnostne izzive kot tudi grožnje, specifične za AI,
edinstvene za MCP implementacije.

Uporabite [MCP `2026-07-28` specifikacijo](https://modelcontextprotocol.io/specification/2026-07-28/),
[zahteve glede avtorizacije](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
in [uradne varnostne smernice](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
kot vir zahtev protokola.

## Trenutni model zahtev

Pošljite rezervirano različico protokola, identiteto odjemalca in zmožnosti v
`_meta` pri vsaki zahtevi. HTTP zahteva tudi `MCP-Protocol-Version`,
`Mcp-Method`, in `Mcp-Name` za poimenovane operacije. Uporabite `server/discover`;
ni rokovanja ali seje protokola. Preverite Host in Origin pred
posredovanjem. Uporabite `resultType` in zasebne namige predpomnilnika za podatke, odvisne od klicatelja.

Za dodatne vnose uporabite MRTR, pri vsakem ponovnem poskusu znova opravite avtorizacijo in zaščiteno
`requestState` povežite z njegovim principalom, operacijo in časom poteka. Izhodne podatke orodij in
besedilo virov obravnavajte kot nezaupljive podatke. Za stanje aplikacije uporabljajte izrecne argumente in ročice, vezane na principal,
ne povezave. Oglejte si
[celoten kontrolni seznam modela zahtevkov](./README.md#secure-the-current-request-model)
in [vzorec avtorizacije](./samples/cimd-dcr-auth/README.md).

## Kritične varnostne zahteve

### Obvezni varnostni ukrepi (ZAHTEVE)

1. **Preverjanje žetonov**: strežniki MCP **NE SMEJO** sprejeti nobenih žetonov, ki niso bili izrecno izdani za sam strežnik MCP
2. **Preverjanje avtorizacije**: strežniki MCP, ki izvajajo avtorizacijo **MORAJO** preveriti VSE dohodne zahteve
3. **Soglasje uporabnika**: proxy strežniki MCP, ki uporabljajo statične ID-je odjemalcev tretjih oseb **MORAJO** pridobiti izrecno soglasje za vsakega odjemalca MCP, preden posredujejo tok avtorizacije
4. **Varnost ročaja stanja**: strežniki MCP **NE SMEJO** obravnavati posedovanja
	ročaja stanja aplikacije kot avtentikacije in **MORAJO** avtorizirati vsako
	zahtevo, ki ga uporablja

## Osnovne varnostne prakse

### 1. Preverjanje in čiščenje vhodov
- **Validacija vhodnih podatkov**: Preverjajte argumente orodij glede na sheme in poslovna pravila. Pridobljeno vsebino obravnavajte kot nezaupanja vredno; samo validacija ne more preprečiti vseh vbrizgov pozivov.
- **Uveljavljanje shem parametrov**: Izvedite strogo preverjanje sheme JSON za vse parametre orodij in vhodne podatke API-ja.
- **Filtriranje vsebine**: Kjer je to primerno, uporabljajte orodja za zaznavanje, kot sta Microsoft Prompt Shields in Azure Content Safety; uspešno preverjanje ne zagotavlja, da je vsebina varna.
- **Sanitizacija izhoda**: Preverite in očistite vse izhode modela, preden jih predstavite uporabnikom ali posredujete nadaljnjim sistemom.

### 2. Odličnost avtentikacije in pooblastil  
- **Zunanji ponudniki identitete**: Preverjanje pristnosti prepustite uveljavljenim ponudnikom identitete (Microsoft Entra ID, ponudniki OAuth 2.1) namesto da preverjanje pristnosti implementirate sami
- **Registracija odjemalca**: Dajte prednost dokumentom metapodatkov ID-ja odjemalca ali vnaprejšnji registraciji; zastarelo dinamično registracijo odjemalca uporabljajte le zaradi združljivosti
- **Odkrivanje OAuth**: Objavite metapodatke vira RFC 9728 in
  `resource_metadata` izziv. Vključite RFC 8707 `resource` v obeh
  zahtevah za avtorizacijo in žeton
- **PKCE in preverjanje odziva**: Uporabite S256. Preverite prisotni parameter RFC 9207 `iss`
  z natančno primerjavo pred izmenjavo žetona, tudi če podpora ni bila oglaševana;
  zavrnite manjkajoči parameter `iss` če je bila podpora oglaševana
- **Poverilnice, vezane na izdajatelja**: Registracije in žetone povežite z izdajateljem;
  ob menjavi avtorizacijskih strežnikov se znova registrirajte
- **Pridobivanje metapodatkov**: Uveljavite identiteto CIMD/preverjanje preusmeritev in zaščito pred SSRF
  za razrešene naslove uporabite zaščitne ukrepe za preusmeritve, spremembe DNS, velikosti in časovne omejitve
- **Dovoljenja z natančnim obsegom**: Uvedite podrobna dovoljenja za posamezna orodja po načelu najmanjših pooblastil
- **Upravljanje življenjskega cikla žetonov**: Uporabljajte kratkotrajne dostopne žetone z varnim obnavljanjem in ustreznim preverjanjem ciljne publike
- **Večfaktorska avtentikacija**: Za skrbniški dostop ljudi zahtevajte MFA; za storitvene obremenitve uporabljajte ustrezne poverilnice za neinteraktivno preverjanje pristnosti

### 3. Varnostni komunikacijski protokoli
- **Varnost sloja transporta**: Uporabljajte HTTPS z ustreznim preverjanjem certifikatov
	za oddaljene HTTP MCP komunikacije; uporabite izolacijo procesov in
	okoljske poverilnice za lokalne stdio strežnike
- **Šifriranje od konca do konca**: Uvedite dodatne plasti šifriranja za zelo občutljive podatke v prenosu in na mestu shranjevanja
- **Upravljanje certifikatov**: Vzdržujte pravilen življenjski cikel certifikatov z avtomatiziranimi postopki podaljševanja
- **Izvajanje različice protokola**: Uporabite MCP `2026-07-28`, vključite zahtevane
	metapodatke o verziji pri vsakem zahtevku in zavrnite nepodprte verzije

### 4. Napredno omejevanje hitrosti in zaščita virov
- **Večplastno omejevanje hitrosti**: Implementirajte omejevanje hitrosti po uporabniku, poverilnicah,
  operacijah, orodjih in virih, da preprečite zlorabo
- **Prilagodljivo omejevanje hitrosti**: Uporabite omejevanje hitrosti, temelječe na strojno učenih vzorcih uporabe in indikatorjih groženj
- **Upravljanje kvote virov**: Nastavite ustrezne omejitve za računske vire, porabo pomnilnika in čas izvajanja
- **Zaščita pred DDoS**: Uporabite celovite zaščitne in analitične sisteme za DDoS in promet

### 5. Celovito beleženje in nadzor
- **Strukturirano revizijsko beleženje**: Implementirajte podrobne, iskane dnevnike za vse MCP operacije, izvajanje orodij in varnostne dogodke
- **Varnostni nadzor v realnem času**: Uporabite SIEM sisteme z AI-poganjano zaznavo anomalij za MCP delovne obremenitve
- **Beleženje skladno z zasebnostjo**: Beležite varnostne dogodke ob spoštovanju zahtev in predpisov varstva podatkov
- **Integracija odziva na incidente**: Povežite beleženje z avtomatiziranimi delovnimi tokovi za odziv na incidente

### 6. Izboljšane prakse varnega shranjevanja
- **Strojni varnostni moduli**: Uporabljajte HSM-podprto shranjevanje ključev (Azure Key Vault, AWS CloudHSM) za kritične kriptografske operacije
- **Upravljanje šifrirnih ključev**: Izvajajte ustrezno rotacijo, ločevanje in nadzor dostopa za šifrirne ključe
- **Upravljanje skrivnosti**: Shranjujte vse API ključe, žetone in poverilnice v namenskih sistemih za upravljanje skrivnosti
- **Klasifikacija podatkov**: Razvrščajte podatke glede na nivo občutljivosti in uporabljajte ustrezne zaščitne ukrepe

### 7. Napredno upravljanje žetonov
- **Preprečevanje posredovanja žetonov**: Izrecno prepovedujte vzorce posredovanja žetonov, ki zaobidejo varnostne ukrepe
- **Preverjanje ciljne publike**: Vedno preverite, da trditve o ciljni publiki žetona ustrezajo identiteti namenjenega MCP strežnika
- **Pooblastila na osnovi trditev**: Uvedite natančna pooblastila na podlagi trditev v žetonih in uporabniških atributov
- **Povezovanje žetonov**: Preverite, da žetoni ciljajo na namenjeni MCP vir in
	povežite upravljalnike stanja aplikacije na strani strežnika z overjenim principalom

### 8. Varnost stanja aplikacije

- **Kriptografski upravljalniki stanja**: Generirajte neprosojne, nedeterministične upravljalnike
	za stanje, ki presega posamezne zahteve
- **Povezovanje s posameznim uporabnikom**: Povežite vsak upravljalnik na strani strežnika z overjenim
	principalom; ne zaupajte uporabniškim ID-jem, ki jih posreduje odjemalec
- **Kontrole življenjskega cikla**: Potek in preklic upravljalnikov ter določite postopke,
	kako klicatelji obnovijo zastarelo stanje
- **Pooblastila za vsak zahtevek**: Preverjajte pooblastila vsakič, ko je upravljalnik
	predložen; upravljalnik je ime, ne poverilnica

### 9. AI-specifični varnostni ukrepi
- **Obramba pred injiciranjem pozivov**: Uporabite Microsoft Prompt Shields z označevanjem, ločili in tehnikami označevanja podatkov
- **Preprečevanje zastrupitve orodij**: Preverite metapodatke orodij, nadzirajte dinamične spremembe in preverjajte integriteto orodij
- **Preverjanje izhodov modela**: Preglejte izhode modela zaradi morebitnih uhajanj podatkov, škodljive vsebine ali kršitev varnostnih politik
- **Zaščita okna konteksta**: Uvedite ukrepe za preprečevanje zastrupitve in manipulacijskih napadov na okna konteksta

### 10. Varnost izvajanja orodij
- **Izvajanje v peskovniku**: Izvajanja orodij izvajajte v vsebnikih in izoliranih okoljih z omejitvami virov
- **Omejitev dostopa do datotečnega sistema**: Kanonizirajte poti in razrešite simbolne povezave, preden uveljavite
  dovoljeni imenik; parameter poti ali URI vira ne pomeni pooblastila
- **Ločevanje privilegijev**: Orodja izvajajte z najmanjšimi potrebnimi privilegiji in ločenimi servisnimi računi
- **Izolacija omrežja**: Izvajajte segmentacijo omrežja za okolja izvajanja orodij
- **Spremljanje izvajanja**: Spremljajte izvajanje orodij zaradi neobičajnega vedenja, porabe virov in kršitev varnosti

### 11. Neprekinjeno preverjanje varnosti
- **Avtomatizirano varnostno testiranje**: Integrirajte varnostno testiranje v CI/CD pipeline z orodji, kot je GitHub Advanced Security
- **Upravljanje ranljivosti**: Redno skenirajte vse odvisnosti, vključno z AI modeli in zunanjimi storitvami
- **Testiranje penetracije**: Izvajajte redne varnostne ocene, posebej osredotočene na MCP implementacije
- **Pregledi varnostne kode**: Uvedite obvezne varnostne preglede za vse spremembe kode povezane z MCP

### 12. Varnost dobavne verige za AI
- **Preverjanje komponent**: Preverite izvor, integriteto in varnost vseh AI komponent (modeli, vgradnje, API-ji)
- **Upravljanje odvisnosti**: Vzdržujte ažurne sezname vseh programske opreme in AI odvisnosti z nadzorom ranljivosti
- **Zaupanja vredni repozitoriji**: Uporabljajte preverjene, zaupanja vredne vire za vse AI modele, knjižnice in orodja
- **Nadzor dobavne verige**: Neprekinjeno spremljajte morebitne kompromitacije pri ponudnikih AI storitev in repozitorijih modelov

## Napredni varnostni vzorci

### Zastarele opombe

[Roots, Sampling, Logging in DCR so opuščeni, ne odstranjeni](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Raje uporabljajte izrecne argumente, neposredne API-je ponudnikov LLM, stderr/OpenTelemetry,
ter CIMD ali predhodno registracijo. Ohranjeno beleženje protokola uporablja za vsako zahtevo posebej
`_meta["io.modelcontextprotocol/logLevel"]`, ne `logging/setLevel`.

### Arhitektura ničelnega zaupanja za MCP
- **Nikoli ne zaupaj, vedno preverjaj**: Uvedite neprekinjeno preverjanje za vse udeležence MCP
- **Mikro-segmentacija**: Izolirajte MCP komponente z granulirano omrežno in identitetno kontrolo
- **Pogojni dostop**: Uvedite dostopne kontrole, osnovane na tveganju, ki se prilagajajo kontekstu in vedenju
- **Neprekinjena ocena tveganja**: Dinamično ocenjujte varnostno stanje na podlagi trenutnih indikatorjev groženj

### Implementacija AI, ki varuje zasebnost
- **Minimizacija podatkov**: Razkrijte le minimalno potrebno količino podatkov za vsako MCP operacijo
- **Differenčna zasebnost**: Izvajajte tehnike varovanja zasebnosti pri obdelavi občutljivih podatkov
- **Homomorfno šifriranje**: Uporabljajte napredne tehnike šifriranja za varno računanje na šifriranih podatkih
- **Federativno učenje**: Uvedite porazdeljene pristope k učenju, ki varujejo lokalnost podatkov in zasebnost

### Odziv na incidente za AI sisteme
- **Postopki za AI-specifične incidente**: Razvijte postopke odziva na incidente, prilagojene AI in grožnjam specifičnim za MCP
- **Avtomatiziran odziv**: Uvedite avtomatizirano omejitev in sanacijo za pogoste varnostne incidente AI  
- **Forenzične zmogljivosti**: Vzdržujte forenzično pripravljenost za kompromitacije AI sistemov in uhajanja podatkov
- **Postopki okrevanja**: Vzpostavite postopke za okrevanje po zastrupitvi AI modelov, napadih z injiciranjem pozivov in kompromisih storitev

## Viri in standardi za implementacijo

### 🏔️ Praktično varnostno usposabljanje
- **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** - Celovita praktična delavnica za varovanje MCP strežnikov v Azure
- **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)** - Referenčna arhitektura in vodnik za implementacijo OWASP MCP Top 10

### Uradna dokumentacija MCP
- [MCP Specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Trenutna specifikacija MCP protokola
- [MCP Security Best Practices](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Uradna varnostna priporočila
- [MCP Authorization Specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Vzorce HTTP avtentikacije
- [MCP Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Zahteve za transport

### Microsoftove varnostne rešitve
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Napredna zaščita pred injiciranjem pozivov
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Celovito filtriranje vsebine AI
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Upravljanje identitete in dostopa v podjetju
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Varnostno shranjevanje skrivnosti in poverilnic
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Varnostno skeniranje dobavne verige in kode

### Varnostni standardi in okviri
- [OAuth 2.1 Security Best Practices](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Trenutna vodila za varnost OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Tveganja spletnih aplikacij
- [OWASP Top 10 for LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI-specifična varnostna tveganja
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Celovit okvir za upravljanje tveganj AI
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sistemi upravljanja informacijske varnosti

### Vodniki za implementacijo in vadnice
- [Azure API Management kot prehod za avtentikacijo MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Vzorci avtentikacije za podjetja
- [Microsoft Entra ID s strežniki MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integracija ponudnika identitete
- [Izvedba varnega shranjevanja žetonov](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Najboljše prakse za upravljanje žetonov
- [Zaupna umetna inteligenca](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Zaščita podatkov in modelov med uporabo z zaupanja vrednim računalništvom

### Napredni varnostni viri
- [Microsoftov življenjski cikel varnega razvoja](https://www.microsoft.com/sdl) - Prakse varnega razvoja
- [Smernice za rdečo ekipo za AI](https://learn.microsoft.com/security/ai-red-team/) - Varnostno testiranje, specifično za AI
- [Modeliranje groženj za sisteme AI](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologija modeliranja groženj za AI
- [Inženiring zasebnosti za AI](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Tehnike AI, ki varujejo zasebnost

### Skladnost in upravljanje
- [Skladnost z GDPR za umetno inteligenco](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Skladnost sistemov umetne inteligence z zahtevami glede zasebnosti
- [Okvir upravljanja umetne inteligence](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Odgovorno uvajanje umetne inteligence
- [SOC 2 za storitve umetne inteligence](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Varnostni ukrepi za ponudnike storitev umetne inteligence
- [Skladnost umetne inteligence s HIPAA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Zahteve glede skladnosti za umetno inteligenco v zdravstvu

### DevSecOps in avtomatizacija
- [DevSecOpsov cevovod za umetno inteligenco](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Varni razvojni cevovodi za umetno inteligenco
- [Avtomatizirano varnostno testiranje](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Nenehno preverjanje varnosti
- [Varnost infrastrukture kot kode](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Varna uvedba infrastrukture
- [Varnost vsebnikov za umetno inteligenco](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Varnost vsebnikov za delovne obremenitve umetne inteligence

### Nadzor in odziv na incidente  
- [Azure Monitor za delovne obremenitve AI](https://learn.microsoft.com/azure/azure-monitor/overview) - Celovite rešitve za spremljanje
- [Odzivanje na varnostne incidente AI](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Postopki za odzivanje na incidente, specifični za AI
- [SIEM za sisteme AI](https://learn.microsoft.com/azure/sentinel/overview) - Upravljanje varnostnih informacij in dogodkov
- [Obveščevalni podatki o grožnjah v storitvi Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Vključite vire obveščevalnih podatkov o grožnjah v varnostno spremljanje

## 🔄 Nenehno Izboljševanje

### Ostani na tekočem z razvijajočimi se standardi
- **Posodobitve specifikacij MCP**: Spremljajte uradne spremembe specifikacij MCP in varnostna obvestila
- **Obveščanje o grožnjah**: Naročite se na vire varnostnih groženj in baze ranljivosti za AI  
- **Sodelovanje v skupnosti**: Sodelujte v razpravah in delovnih skupinah varnostne skupnosti MCP
- **Redna ocena**: Izvajajte četrtletne ocene varnostnega stanja in posodabljajte prakse

### Prispevanje k varnosti MCP
- **Varnostne raziskave**: Prispevajte k varnostnim raziskavam MCP in programom razkrivanja ranljivosti
- **Deljenje najboljših praks**: Delite varnostne implementacije in pridobljene izkušnje s skupnostjo
- **Razvoj standardov**: Sodelujte pri razvoju specifikacij MCP in ustvarjanju varnostnih standardov
- **Razvoj orodij**: Razvijajte in delite varnostna orodja in knjižnice za ekosistem MCP

---

*Ta dokument odraža najboljše varnostne prakse MCP z dne 9. septembra 2026,
na podlagi specifikacije MCP `2026-07-28`. Varnostne prakse je treba redno
pregledovati, saj se protokol in grožnje spreminjajo.*

## Ključna ugotovitev

Vsako operacijo avtorizirajte neodvisno, z zunanjo vsebino ravnajte kot z nezaupanja vredno,
in zaščitite stanje, ne da bi se zanašali na posedovanje ročaja.

## Kaj sledi

- Prejšnje: [Varnostna lekcija](./README.md)
- Neobvezno naslednje: [Najboljše prakse za varnost MCP](./mcp-security-best-practices.md)
- Nazaj na: [Pregled varnostnega modula](./README.md)
- Nadaljujte osnovno pot: [Preprosta avtentikacija](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->