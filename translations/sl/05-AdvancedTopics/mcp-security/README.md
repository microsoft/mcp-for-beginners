# Zagotovite si napredno aplikacijo MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Primeri v Pythonu uporabljajo **3.13.17** in `mcp` **2.3.0**. Zaščiteni primer v Javi
uporablja Javo **25.0.5.1+2**, Spring AI **2.1.0**, in MCP Java SDK **2.2.0**.
Glejte [zaklenjene različice za Python](../../../../05-AdvancedTopics/requirements.txt) in
[primer OAuth](../mcp-oauth2-demo/README.md) za celotno nastavitev.

**Stopnja 5 · Napredno · Ocenjeno 60–120 minut**, brez nastavitve, prenosov,
ter zagotavljanja virov v oblaku. Najprej dokončajte [varnostni modul 02](../../02-Security/README.md),
[preprosto preverjanje pristnosti](../../03-GettingStarted/11-simple-auth/README.md),
ter [OAuth](../mcp-oauth2-demo/README.md) in
[Entra ID](../mcp-security-entra/README.md) lekcije v 3. stopnji.

Odločitev o avtorizaciji preverja, ali lahko avtenticirani klicatelj izvede
operacijo. Privolitev beleži dovoljenje osebe; ne nadomešča
strežniškega preverjanja avtorizacije. Ponarejanje zahtev na strani strežnika (SSRF) se zgodi
ko napadalec povzroči, da strežnik pošlje zahtevo na nenamerni omrežni cilj.
Ponarejanje zahtev med spletnimi mesti (CSRF) pretenta brskalnik, da pošlje neželeno
zahtevo z uporabo obstoječih poverilnic uporabnika.
Zahteva z več krogi komunikacije (MRTR) omogoča strežniku, da zaprosi za vnos, preden odjemalec
ponovi operacijo z odgovorom.

## Učni cilji

- Ločite avtentikacijo, avtorizacijo, soglasje in varnost modela.
- Upoštevajte aktualne zahteve za odkrivanje OAuth in žetone, vezane na vire.
- Preprečite napake zmedenega namestnika, neposredno posredovanje žetonov, SSRF in zlorabo ročajev.
- Omejite izvajanje orodij in pridobljena navodila obravnavajte kot nezaupanja vredne podatke.
- Načrtujte operativno spremljanje in varnostne ukrepe v dobavni verigi, ne da bi pretiravali glede pokritosti.

## Prepoznajte meje zaupanja

Gostitelj MCP vsebuje odjemalske komponente, ki komunicirajo s strežniki. Model lahko
predlaga klic orodja, vendar za politiko še vedno odgovarjata gostitelj in strežnik.
Opisi orodij, pozivi in opombe izhoda niso mehanizem za avtorizacijo.
Preverite pristnost klicatelja, preverite dovoljenja za operacijo in veljavnost njenih
argumentov, pridobite zahtevano soglasje in šele nato izvedite operacijo.

Za stdio gostitelj zažene lokalni proces in posreduje poverilnice prek
svojega okolja ali mehanizma za skrivnosti. Tokovi OAuth HTTP niso mehanizem za
avtentikacijo stdio. Lokalni proces še vedno potrebuje izolacijo datotečnega sistema,
najmanjše potrebne pravice in pregledano konfiguracijo zagona.

## Kontrolni seznam za avtorizacijo HTTP

Uporabite normativno
[specifikacijo za avtorizacijo](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
skupaj z
[najboljšimi varnostnimi praksami](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Meja | Zahtevano vedenje implementacije |
| --- | --- |
| Odkrivanje virov | Metapodatki RFC 9728 in javni izziv 401 |
| Odkrivanje izdajatelja | Preverite RFC 8414/metapodatke izdajatelja OpenID Connect |
| Tok v brskalniku | PKCE S256, state in natančno registrirani URI-ji za preusmeritev |
| Ciljanje žetona | RFC 8707 `resource` za kanonični vir MCP |
| Odgovor za avtorizacijo | Povežite pričakovanega izdajatelja; preverite prisotnost `iss` |
| Oglaševana `iss` podpora | Zavrnite manjkajoči `iss` če je podpora oglaševana |
| Preverjanje žetona | Podpis, izdajatelj, ciljna skupina, potek veljavnosti, obsegi ali vloge |
| Shranjevanje poverilnic | Izolirajte poverilnice glede na izdajatelja avtorizacijskega strežnika |
| Registracija odjemalca | CIMD ali predhodna registracija; DCR je opuščen |

Za interaktivne odjemalce uporabite avtorizacijski tok s kodo in PKCE S256. Pošljite
RFC 8707 `resource` v zahtevkih za avtorizacijo in žeton. Zabeležite
pričakovanega izdajatelja skupaj s transakcijo PKCE in primerjajte vsak prisotni odzivni
`iss` z natančno primerjavo nizov, preden zamenjate kodo. Če metapodatki določajo
`authorization_response_iss_parameter_supported: true`, zavrnite tudi manjkajoči
`iss` prav tako. Žeton in dovoljenja, specifična za operacijo, preverite pri vsaki
zahtevi za vir, ne le med odkrivanjem.

Dajte prednost dokumentom metapodatkov ID-ja odjemalca (CIMD) če so podprti, ali
predhodni registraciji. Po spremembi izdajatelja ne uporabite znova poverilnic odjemalca.

CIMD poljubnih metapodatkov HTTPS ne naredi varnih. Omejite velikost in čas prenosa,
preverite preusmeritve, razrešite in znova preverite ciljne naslove ter blokirajte
zasebne, povratne, lokalne omrežne in oblačne metapodatkovne cilje, razen če so izrecno
dovoljeni z ločenim pravilnikom za lokalni razvoj. Enake zaščitne ukrepe pred SSRF uporabite za
metapodatke virov, metapodatke izdajatelja in pridobivanje URL-jev, ki ga sprožijo orodja.

Javni odjemalci ne morejo hraniti skrivnosti odjemalca. Zaupni odjemalci morajo zaščititi
svoje poverilnice, po možnosti z upravljano identiteto ali varno shrambo poverilnic.
Ne uporabljajte zmožnosti modela, da ponovi skrivnost, za preverjanje pristnosti.

## Brez posredovanja žetonov

Strežnik MCP mora zavrniti žetone, ki niso bili izdani za ciljno občinstvo njegovega lastnega vira.
Ne sprejmite žetona, namenjenega za Microsoft Graph ali Foundry, in ga posredujte
nespremenjenega. Pridobite ločeno poverilnico za nadaljnjo storitev prek izrecno
odobrene izmenjave, delegiranega toka ali identitete delovne obremenitve. Uveljavite tako
avtorizacijo operacije MCP in avtorizacijo nadaljnjega API-ja.

Ko delujete kot posrednik OAuth, pridobite **soglasje za posameznega odjemalca pred** začetkom
poteka na višji ravni. Soglasje povežite z uporabnikom, ID-jem odjemalca, obsegi in natančnim
preusmeritvenim URI-jem. Obstoječi piškotek soglasja ponudnika na višji ravni ne pooblašča
na novo registriranega odjemalca MCP. Uporabite zaščito pred CSRF, stanje za enkratno uporabo, varne
piškotke in ukrepe proti uokvirjanju za soglasje v brskalniku.

## Brezstanjskost ne pomeni, da ni potrebno dovoljenje.

V trenutnem jedru ni seje protokola ali inicializacijskega rokovanja.
Vsaka zahteva vsebuje različico in zmogljivosti v `_meta`; usmerjanje HTTP uporablja
`Mcp-Method` in `Mcp-Name` kjer je to potrebno. Ta polja so nezaupanja vredni metapodatki,
ne pa identiteta. Nikoli ne odobrite dostopa na podlagi imena odjemalca, ID-ja povezave ali zapomnjene
seje.

Ta [primer konteksta](../../../../05-AdvancedTopics/samples/advanced_server.py) izrecno prikazuje
ročaje, ki jih izda strežnik, z omejenim rokom veljavnosti, možnostjo preklica in preverjanjem lastnika. Njegova vezava na uporabnika operacijskega sistema
je namenjena samo lokalnemu stdio. Oddaljeni strežnik mora ročaje vezati na
preverjeno identiteto in ob vsaki uporabi znova preveriti pooblastila v skupni shrambi. Ugibanje
samo po sebi ni avtorizacija.

MRTR `requestState` je pod nadzorom napadalca, ko ga vrne odjemalec.
Zaščitite stanje, ki vpliva na poslovno logiko, z vezavo na celovitost, varnostni subjekt, operacijo,
parameter in rok veljavnosti. Za enkratna dejanja uvedite strežniško uveljavljanje enkratne uporabe.
Zbiranja podatkov prek obrazca ne obravnavajte kot nadomestila za
avtentikacijo ali odobritev stranskega učinka.

## Lokalni krmilniki prenosa

Strežnik [preizkusni strežnik HTTP](../../../../05-AdvancedTopics/samples/http_server.py) se veže na `127.0.0.1`
ter omogoča izrecne sezname dovoljenih vrednosti Host in Origin. Izpostavlja samo aritmetične operacije
in velja za **nezavarovano** produkcijsko končno točko. Preverjanja povratne zanke in Origin
preprečujejo ponovno vezavo DNS; ne nadomeščajo preverjanja pristnosti.

Uporabite [pozdrav OAuth](../mcp-oauth2-demo/README.md) za zaščiteni lokalni tok komunikacije med stroji
Njegovi testi preverjajo dejansko izdajanje žetonov, zavrnitev napačnega
vira, preverjanje izdajatelja in občinstva ter klice orodij uradnega SDK-ja.
To ni produkcijski avtorizacijski strežnik ali izvedba prijave prek brskalnika.

## Varnost modelov in orodij

Izseke rezultatov iskanja, dokumente, izhod orodij in argumente agentov obravnavajte kot
nezaupanja vredne podatke. Navodila hranite ločeno, ohranite izvor ter dovolite samo
orodja in cilje z dovoljenega seznama, za občutljiva dejanja pa zahtevajte izrecno odobritev.
Omejite velikost vhoda in izhoda, sočasnost, čas izvajanja ter stroške ponudnika.
Uporabite izolacijo procesov/vsebnikov za izvršljive obremenitve; ne izpostavljajte neomejene lupine ali orodja za pisanje datotek kot primera za začetnike.
Neomejene lupine ali orodja za pisanje datotek ne uporabljajte kot primera za začetnike.

Microsoft Prompt Shields in Azure AI Content Safety lahko dodajo signale za zaznavanje
; niso dokaz zaščite pred vbrizgavanjem pozivov ali meje
pooblastil. Preden jih omogočite, preizkusite lažno pozitivne in lažno negativne rezultate, izpade ter zahteve glede hrambe
podatkov. Nobena integracija Content Safety v živo ni
navedena tukaj.

## Spremljanje in dobavna veriga

Zapisujte dnevnike stdio v stderr in za uvajanja uporabljajte OpenTelemetry ali odobren telemetrijski
cevovod za uvajanja. Redigirajte žetone, ključe API-ja v nizu poizvedbe, osebno
vsebino in neobdelane izjeme ponudnikov. Beležite imena operacij, varne
kode stanja, trajanja, identifikatorje korelacije in odločitve glede pravil. Omejite
dostop do telemetrije in premišljeno določite obdobje hranjenja.

Natančno določite različice odvisnosti, spremljajte izdaje v izvornem projektu, izvajajte vgrajeno pregledovanje odvisnosti,
in ohranjajte preizkušene datoteke lock, kadar jih ekosistem uporablja. Uspešno opravljen test enot
ne dokazuje obsega pregledovanja odvisnosti. Preglejte prijavljene
varnostne ugotovitve v skladu z zasebnim varnostnim postopkom repozitorija.

## Vaja in dokazi

V `05-AdvancedTopics`, zaženite:

```powershell
python -m pytest tests -q
```

Preglejte ciljno usmerjene teste za napačnega lastnika/potekle ročaje, neveljaven Host in
Origin, napake različice protokola, napake ponudnika in izrecno odobritev Foundry.
Ločene vzorčne teste Java zaženite iz njegovega imenika, kot je dokumentirano.
Ti pregledi preverjajo delovanje, niso penetracijski test ali varnostno preverjanje.
Ti pregledi ne preizkušajo delujočega Entra, zunanjega OAuth, uvajanja v Azure ali
klicev varnostnih storitev; ti zahtevajo konfigurirane vire in poverilnice.

## Preverjanje in povzetek

Ali za klic tega vira MCP zadostuje žeton OAuth za drug API? Ne.
Preverite predvideno ciljno občinstvo žetona in dovoljenje za vsako operacijo.
Metapodatki za odkrivanje in identifikator, ki ga poda odjemalec, niso dokaz identitete.

## Kaj sledi

**Prejšnje:** [skaliranje](../mcp-scaling/README.md) ·
**Naslednje:** [spletno iskanje](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->