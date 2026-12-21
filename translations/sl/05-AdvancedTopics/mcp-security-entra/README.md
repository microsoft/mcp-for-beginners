# Avtorizacija Microsoft Entra ID in MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Lokalne vaje Python uporabljajo Python **3.13.17**, `mcp` **2.3.0**, in
`azure-identity` **1.27.0**. Zaščiteni
[primer Java](../mcp-oauth2-demo/README.md) uporablja Javo **25.0.5.1+2**,
Spring AI **2.1.0**, in MCP Java SDK **2.2.0**.

**Stopnja 3 · Srednja · Ocenjeno 60–120 minut**, brez namestitve,
prenosov in zagotavljanja virov v oblaku. Najprej dokončajte [Varnostni modul 02](../../02-Security/README.md),
[preprosto preverjanje pristnosti](../../03-GettingStarted/11-simple-auth/README.md),
in [lokalno lekcijo OAuth](../mcp-oauth2-demo/README.md).

Microsoft Entra ID je ponudnik identitete. Izdaja žetone, ki jih lahko ločeno
konfiguriran strežnik MCP preveri; sama registracija aplikacije ne
zaščiti končne točke.

V spodnjem postopku so uporabljeni ti izrazi:

| Izraz | Pomen |
| --- | --- |
| Izdajatelj | Avtorizacijski strežnik, ki je izdal žeton |
| Ciljna skupina | Vir, za katerega je žeton namenjen |
| Obseg ali vloga | Dovoljenje, zahtevano ali podeljeno za operacijo |
| JWT | Spletni žeton JSON, ki vsebuje podpisane zahtevke, kot sta izdajatelj in ciljna skupina |
| OIDC | OpenID Connect, identitetna plast, zgrajena na OAuth |
| SSRF | Ponarejanje zahtevkov na strani strežnika, pri katerem strežnik pripravijo do pridobivanja nenamernega cilja |
| PKCE | Dokaz s ključem za izmenjavo kode, ki avtorizacijsko kodo poveže s klientom, ki jo je zahteval |
| CIMD | Dokumenti metapodatkov ID-ja klienta, način objavljanja podatkov o registraciji klienta |
| DCR | Dinamična registracija klienta, zastarel mehanizem registracije v trenutni specifikaciji MCP |

## Cilji učenja

- Razlikujte javne in zaupne odjemalce OAuth od strežnikov MCP.
- Načrtujte registracije Entra za oddaljeni vir MCP.
- Pri vsaki operaciji preverite ciljno skupino, izdajatelja, obsege in vloge aplikacije.
- Ločite avtorizacijo MCP od poverilnic za Foundry v nadaljnjem sistemu.
- Pred uvedbo, ki je odvisna od poverilnic, preizkusite lokalne meje avtorizacije.

## Vloge in potek

Strežnik MCP je zaščiten vir. Odjemalec MCP pridobi žeton za dostop
do tega vira. Entra ID je zunanji ponudnik identitete in avtorizacije;
model ni nobena od teh komponent.

Namizna ali brskalniška aplikacija je običajno **javni odjemalec**, ne glede na to, ali je njen
strežnik MCP lokalen ali oddaljen. Skrivnosti odjemalca ne more varno hraniti.
Demon z zaščitenimi poverilnicami je **zaupni odjemalec**. Sama
lokacija strežnika ne določa vrste odjemalca.

Za interaktivnega odjemalca HTTP:

1. Preberite izziv strežnika 401 in metapodatke zaščitenega vira po RFC 9728.
2. Odkrijte izbrani avtorizacijski strežnik prek preverjenih metapodatkov OAuth// OIDC.
3. Uporabite vnaprej registriranega odjemalca ali CIMD, če ju ponudnik podpira.
4. Zahtevajte avtorizacijsko kodo in PKCE S256 z zaščito state ter
   RFC 8707 `resource` indikator za ta vir MCP.
5. Pred unovčenjem kode primerjajte morebitni parameter izdajatelja v odzivu za avtorizacijo
   `iss` natančno z zabeleženim izdajateljem. Če metapodatki oglašujejo podporo
   izdajatelju, zavrnite tudi manjkajoči `iss` parameter.
6. V zahtevo za žeton vključite isti indikator vira.
7. Žeton za dostop, vezan na ciljno skupino, pošljite pri vsaki zahtevi HTTP MCP.

Pred primerjavo ne normalizirajte izdajatelja v odzivu za avtorizacijo.
Poverilnice shranite pod avtorizacijski strežnik, ki jih je izdal, ne zgolj pod
prikazno ime strežnika. DCR je zastarel; če ga zaradi združljivosti še vzdržujete,
uporabite ustrezen `application_type` in na izdajatelja vezan postopek registracije.

Registracije aplikacij Entra in podprti parametri žetonov so odvisni od vašega
najemnika in izbranega poteka. Integracijo preverite glede na aktualna
navodila za Entra in MCP; skladnosti s protokolom ne zatrjujte zgolj zato, ker
deluje splošen nosilni žeton OAuth.

## Premišljena konfiguracija oddaljenega vira

Registrirajte aplikacijo vira in izpostavite ozko omejena delegirana
dovoljenja ter/ali vloge aplikacije. Odjemalca registrirajte ločeno kot ustrezno
javno ali/zaupno vrsto, z natančnimi URI-ji za preusmeritev. Uporabite zaupanja vrednega
izdajatelja, specifičnega za najemnika, razen če ste izrecno uvedli in
preizkusili pravilnik zaupanja za več najemnikov.

Strežnik vira mora preveriti podpis JWT s pomočjo zaupanja vrednih ključev
izdajatelja, izdajatelja samega, pričakovano ciljno skupino, časovne zahtevke ter obsege ali vloge,
zahtevane za posamezno orodje. Sprejemanje katerega koli žetona iz znanega najemnika ni
dovolj. Varno predpomnite ključe in podprite njihovo rotacijo; ob neuspešnem pridobivanju metapodatkov ne onemogočite preverjanja
podpisa ali veljavnosti žetona.

Prek aplikacije MCP ali prehoda objavite pravilne metapodatke zaščitenega vira in uporaben izziv.
Sama registracija aplikacije Entra ne objavi metapodatkov po RFC 9728 za vašo končno točko MCP.
Sama po sebi ne zagotavlja tega.

## Nadzor transporta in aplikacije

Oddaljene končne točke strežite prek HTTPS. Za lokalni HTTP se vežite na `127.0.0.1` in
preverjajte Host in Origin glede na izrecne sezname dovoljenih vrednosti, da omejite ponovno vezavo DNS. Pridobivanje metapodatkov OAuth
obravnavajte kot mejo za SSRF; pri pridobivanju metapodatkov/CIMD upoštevajte tudi preverjanje preusmeritev in ponovno razreševanje DNS.
Vhodnega žetona Foundry ali Graph ne posredujte nespremenjenega MCP-ju, prav tako ne posredujte žetona MCP

nespremenjenega viru v nadaljnjem sistemu. Pridobite ločeno avtorizirano
poverilnico za nadaljnji sistem. Če delujete kot posrednik OAuth, pred nadaljnjim postopkom uveljavite soglasje uporabnika za posameznega odjemalca;
obstoječi piškotek soglasja za nadaljnji sistem ne zadostuje.
To velja tudi za posrednika.

MCP nima stanja: metapodatki odjemalca niso identiteta. Ko aplikacija shranjuje
stanje med zahtevami, dostop povežite s preverjenim klicateljem in znova preverite
avtorizacijo ob vsaki uporabi. Varnostni kontrolni seznam za 5. stopnjo [varnostni kontrolni seznam](../mcp-security/README.md)
podrobneje obravnava ročice in zahteve z več izmenjavami.

## Vadite meje avtorizacije

Uporabite [pozdrav MCP, zaščiten z OAuth,](../mcp-oauth2-demo/README.md) da spoznate metapodatke,
žetone, vezane na vir, uveljavljanje izdajatelja/in ciljne skupine ter sodobne klice orodij.
Njegov avtorizacijski strežnik v istem procesu je lokalni preizkusni primer komunikacije med stroji,
**ne pa Entra ID**, in ne podpira PKCE v brskalniku ali CIMD.

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
uporablja `DefaultAzureCredential` za ločeno povezavo z oblakom ter uradnega sodobnega odjemalca MCP za lokalni podproces. Njegovi preizkusi ponarejajo Foundry
in preverjajo meje odobritve ter čiščenja brez poverilnic.
Tako je.

Lokalna vaja ne zajema dejanske prijave v Entra, soglasja najemnika, odkrivanja zunanjega
avtorizacijskega strežnika ali uvedbe v Azure. Za to potrebujete
konfiguriranega najemnika in vire. Te preizkuse opravite, preden uvedbo
opišete kot zaščiteno z Entra ID.

## Vaja

Zapišite načrtovanega izdajatelja, URI vira MCP/in ciljno skupino, delegirane obsege ali
vloge aplikacije, URI za preusmeritev in vrsto odjemalca. Preizkusite napačnega izdajatelja, napačno
ciljno skupino, potekel žeton, manjkajoč obseg, spremenjene metapodatke in zavrnjeno soglasje.
Pravih žetonov nikoli ne prilepite v izvorno kodo, beležnice, preizkusne podatke ali besedilo prijave težave.

Za lokalno preverjanje znova poglejte ukaz v vzorcu OAuth `mvn clean verify` za preverjanje.
Njegovi preizkusi se morajo končati z `BUILD SUCCESS` in prikazati avtorizacijo, vezano na vir,
brez najemnika Entra. Če lokalno preverjanje ne uspe, pred nadaljevanjem uporabite Mavenovo
sporočilo o napaki in korake za odpravljanje težav iz lekcije OAuth.

## Preverite svoje razumevanje

Ali veljaven žeton iz vašega najemnika samodejno dovoljuje uporabo vseh orodij MCP?
Ne. Strežnik mora preveriti tudi predvideno ciljno skupino in preveriti obsege
ali vloge, zahtevane za posamezno operacijo. Lokalna vaja ne preverja
dejanske uvedbe Entra.

## Viri

- [Avtorizacija MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Najboljše prakse za varnost MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Microsoftova platforma identitete](https://learn.microsoft.com/entra/identity-platform/)
- [Preverjanje pristnosti Entra v Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Kaj sledi

**Prejšnje:** [OAuth](../mcp-oauth2-demo/README.md) ·
**Naslednje:** [preizkušanje implementacij MCP](../../03-GettingStarted/08-testing/README.md),
in nato uvedba.
Ponovno si oglejte [integracijo agenta Foundry](../mcp-foundry-agent-integration/README.md)
v 5. stopnji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->