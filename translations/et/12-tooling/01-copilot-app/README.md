# MCP-serverite kasutamine GitHub Copiloti rakenduses

See õppetund põhineb spetsifikatsioonil [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Eelmine:** [12. mooduli ülevaade](../README.md)

**Tase:** Kesktase. **Aeg:** 45–90 minutit, paigalduseta,
sõltuvuste allalaadimiseta ja pilveressursside ettevalmistamiseta.

Ühenda dokumentatsiooniserver ja kohalik kalkulaator
[GitHub Copiloti rakendusega](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Rakendus on **host**: selle MCP-klient loob ühenduse iga serveriga ja teeb valitud
tööriistad agendile kättesaadavaks. A **tööriist** on serveri pakutav toiming, näiteks
kahe arvu liitmine. Üksnes viip ei tõesta, et tööriista kasutati; vaata üle
tööriistakutse ja selle tulemus.

Harjutustes kasutatakse kahte suhtlusviisi ehk **transpordiviisi**. HTTP loob ühenduse
võrgu lõpp-punktiga ehk URL-iga. Kasutades **stdio-t**, käivitab rakendus kohaliku serveri
protsessi ning vahetab sõnumeid selle standardse sisendi ja väljundi kaudu.

## Õpieesmärgid

- Leia ja halda rakenduses MCP-servereid.
- Loo ühendus majutatud dokumentatsiooniserveriga ja kontrolli selle tööriistade tulemusi.
- Registreeri kohalik stdio-server koos käivitatava faili ja argumentidega.
- Erista transpordisätteid, autentimist ja protokolliühilduvust.

## Enne alustamist

Vaja läheb [GitHub Copiloti rakendust](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
sisselogitud kontot, millel on selle kasutamiseks õigus, ning luba MCP-servereid lisada.
Microsoft Learniga seotud harjutuseks on vaja internetiühendust. Kalkulaatori harjutuseks
on vaja kohalikku seanssi, selle hoidla klooni ja CPython 3.13.17.
Pilve ressursse ega API-võtmeid pole vaja.

Kohaliku harjutuse jaoks loo virtuaalkeskkond ja paigalda
[kalkulaatori näite sõltuvused](../../03-GettingStarted/samples/python/README.md).
Rakendus ei pruugi pärida terminalis aktiveeritud keskkonda ega töökataloogi,
seega pane kirja Pythoni käivitatava faili ja skripti absoluutsed asukohad.
`mcp_calculator_server.py`.

Sammud järgivad [rakenduse kohandamise juhiseid](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Ekraanipiltidel on näha vanem paigutus. Rakenduse praegust liidest ega selle ühendust nende serveritega
pole siin katsetatud, seega võivad nimetused ja viibad erineda.
Kui organisatsiooni eeskirjad takistavad jätkamist, pöördu administraatori poole.

## 1. samm: leia MCP juhtelemendid

1. Vali rakenduse külgribal **Kohanda**, ja seejärel **MCP**.
2. Sirvi saadaolevaid servereid või vali kohandatud serveri lisamise võimalus.
3. Juba paigaldatud serveri haldamiseks ava **Paigaldatud**.

Ametlike juhiste kohaselt on rakenduses saadaval ka hoidla- ja CLI-sätetega
konfigureeritud MCP-serverid. Enne muutmist kontrolli konfiguratsiooni ulatust:
isiklik paigaldus ja hoidlas määratletud server pole üks ja sama
säte. Ära kopeeri VS Code'i sätteid rakendusse ega eelda, et kõik kliendid
kasutavad sama konfiguratsiooniskeemi.

Enne paigaldamist vaata üle serveri avaldaja, allikas, küsitavad õigused ja käivituskäsk.
Kohalik server käivitab koodi selle käivitavas arvutis.
Luba ainult harjutuseks vajalikud tööriistad ja vaata enne käivitamist nende õigused üle.
Ära eelda, et serveri lisamine annab piiramatu juurdepääsu
või et iga rakenduse versioon nõuab taaskäivitamist; kontrolli selle olekut ja laadimisjuhiseid.
juhiseid.

## 2. samm: loo ühendus Microsoft Learniga

Server [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
otsib ametlikust dokumentatsioonist ning toob artikleid ja koodinäiteid. Selle
avaldatud lõpp-punkt kasutab Streamable HTTP-d ega vaja autentimist.
Streamable HTTP võib tagastada vastuse sündmuste voona. Server-sent events
((SSE)) on sellise voo jaoks kasutatav vorming; vanem SSE-transport on
eraldi valik.

1. Jaotises **Kohanda** > **MCP**, otsi Microsoft Learni. Kui see on loendis, vali
   see ja vaata paigaldusviibad üle. Kui seda pole loendis, lisa kohandatud
   server järgmiste väärtustega:

   | Säte | Väärtus |
   | --- | --- |
   | Nimi | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), mitte pärand-SSE-transport |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentimine | Puudub; ära lisa mandaate |

2. Kinnita lõpp-punkt ja vii paigaldamine lõpule. Jaotises **Paigaldatud**, vaata üle
   ühenduse olek ja kõik teatatud vead.
3. Esita vestluses, kus server on saadaval, järgmine päring:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Kontrolli tööriista käivitamist, selle argumente ja tagastatud dokumentatsiooni
   linke. Mudeli vastus ilma tööriista tulemuseta ei tõenda, et
   ühendus toimis. Kui tööriist pole saadaval, kontrolli serveri olekut,
   piiranguid ja vigu, selle asemel et pidada vastust eduks.

Lõpp-punkt on tagastanud tulemusi pärand- `2025-03-26` versiooniga.
Selle tuge `2026-07-28` pole kindlaks tehtud; edukas otsing
ei näita, millist versiooni sinu rakendus kasutas.

Lõpp-punkti avamine brauseris ei ole MCP-test. Learn'i dokumentatsioon
märgib, et brauseri kaudu võib vastuseks olla HTTP 405. Ebaõnnestunud ühendus pole samuti põhjus
TLS-i kontrolli väljalülitamiseks või sellele avalikule lõpp-punktile mandaatide lisamiseks.

## 3. samm: loo ühendus enda stdio-serveriga

Kasuta [Pythoni kalkulaatorit](../../03-GettingStarted/samples/python/README.md).
See pakub tööriistu `add`, `subtract`, `multiply`ja `divide`ning ei vaja API-võtit
ega andmebaasi.

1. Liigu terminalis kataloogi `03-GettingStarted/samples/python` oma hoidla kloonis,
   aktiveeri näite README-s kirjeldatud virtuaalkeskkond ja käivita:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Pärast keskkonna aktiveerimist töötavad samad käsud macOS-is ja Linuxis.
   Eeldatav väljund on `1 passed`. Test käivitab kalkulaatori Pythoni `-u` valikuga
   puhverdamata väljundi jaoks. See kontrollib kalkulaatorit stdio kaudu, mitte selle ühendust
   rakendusega. Enne jätkamist lahenda sõltuvuste või testidega seotud tõrked.
2. Jaotises **Kohanda** > **MCP**, lisa kohandatud server järgmiste sätetega.
   Väljade täpsed nimetused sõltuvad rakenduse versioonist; alloleval vanemal ekraanipildil
   on stdio-transporti nimetatud **Local**.

   | Säte | Väärtus |
   | --- | --- |
   | Nimi | `Calculator` |
   | Transport | stdio (Local), mitte HTTP ega pärand-SSE |
   | Käsk | Virtuaalkeskkonna Pythoni käivitatava faili absoluutne asukoht |
   | Argumendid | `-u`ning seejärel faili `mcp_calculator_server.py`absoluutne asukoht kahe eraldi argumendina |
   | Keskkonnamuutujad | See näide ei vaja ühtegi |

   Näiteks Windowsis võib käsuks olla
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   ja skripti argumendiks
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Asenda mõlemad tegelike asukohtadega. Kui asukohas on tühikuid, hoia
   käivitatav fail argumentidest eraldi. Sisesta `-u` skripti asukoha ette
   ning jäta skripti asukoht üheks argumendiks, järgides vormi argumentide sisestamise
   reegleid. Nii konfigureeritakse rakenduse serveriprotsess testist eraldi.

   ![Ekraanipilt vanemast kohandatud serveri vormist, kus on näidatud transpordiviis Local, käsk, argumendid ja keskkonnamuutujad.](../../../../translated_images/et/config-stdio.7f605ca4d41a23a1.webp)

   Ekraanipildil olevad failisüsteemiserveri näidisväärtused ei sobi selle
   kalkulaatori harjutuse jaoks. Host käivitab stdio-protsessi; ära käivita
   eraldi HTTP-kuularit ega sisesta URL-i. Muus kui Windowsi keskkonnas vali oma
   operatsioonisüsteemi virtuaalkeskkonna Pythoni käivitatav fail.

3. Salvesta konfiguratsioon ning vaata üle serveri olek ja avaldatud tööriistad.
4. Esita vestluses, kus server on saadaval, järgmine päring:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Kinnita, et `add` kutse nende argumentidega päriselt käivitati ja
   tagastas `8`. Soovi korral korda päringut kasutades `divide`, koos `a=10` ja `b=0`ga, et
   uurida tööriista viga, mitte pidada seda õigeks tulemuseks.

stdio puhul edastab stdout MCP-sõnumeid. Serveri diagnostikateave tuleb suunata stderr-i.
Terminalis MCP-sisendit ootav protsess ei tõenda ei tõrget ega õnnestumist;
kasuta MCP-klienti avastamise, loendi ja käivitamise kontrollimiseks.

Rakenduse ja kalkulaatori vahelist ühendust ega selle veateadete kuvamist pole siin
katsetatud. Eraldiseisev test ei näita, millist versiooni sinu
paigaldatud rakendus kasutab.

## 4. samm: konfigureeri autentimine ja keskkonnamuutujad

Autentimist nõudva HTTP-serveri puhul järgi teenusepakkuja
juhiseid. Kui teenusepakkuja nõuab OAuthi, eelista hosti toetatud OAuthi sisselogimisvoogu. OAuth on
protokoll, mis võimaldab anda teenusele piiratud juurdepääsu. OAuthi
kliendi ID tuvastab kliendi; see pole juurdepääsu
luba ning üksnes selle sisestamine ei lõpeta autoriseerimist.

Kui teenusepakkuja nõuab sõnaselgelt API-võtme päist, sisesta võti ainult
ettenähtud serverikonfiguratsiooni ja kontrolli, kuidas host seda talletab. Ära kleebi
tokeneid viipadesse, ekraanipiltidele, lähtekoodi ega jagatud konfiguratsiooni. Kasuta
kauglõpp-punktide puhul HTTPS-i; seo arenduse HTTP-kuular
kliendi käitavas arvutis loopback-liidesega.

![Ekraanipilt vanemast HTTP-serveri vormist, kus on URL, päised ja valikuline OAuthi kliendi ID väli.](../../../../translated_images/et/config-http.b30537274d2c549a.webp)

See vanem vorm näitlikustab transpordipõhiseid välju, mitte kõigi teenusepakkujate OAuthi voo
toetuse kontrollimist. Mandaatide talletamist, OAuthi registreerimist,
tokenite värskendamist ega autentitud ühendusi pole siin katsetatud.

stdio puhul anna vajalikud keskkonnamuutujad edasi alamprotsessile, mitte
serveri käsuargumentides. Ära eelda, et suvalised interaktiivse kesta muutujad päranduvad. Kalkulaator ei vaja saladusi.
Vaata serveri õigused üle ka siis, kui mandaate pole vaja.
Kontrolli protokolliühilduvust eraldi

## Kontrolli protokolliühilduvust eraldi

Spetsifikatsioon [MCP 2026-07-28 specification](https://modelcontextprotocol.io/specification/2026-07-28/)
on lähtealus, mitte üldine väide iga hosti ja välise teenuse kohta.

- [Versioonimine](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  iga tänapäevane päring sisaldab protokolli metaandmeid; eraldi `initialize`
  käepigistust pole. Serverid rakendavad `server/discover`, mida kliendid võivad kasutada
  toetatud versioonide ja võimaluste väljaselgitamiseks.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  päringutes kasutatakse POST-i, versiooni- ja meetodipäiseid ning vastavat päringu metaandmestikku.
  `tools/call` nõuab samuti `Mcp-Name`. Protokolliseansid ja vana GET-i kaudu toimiv SSE
  voog on eemaldatud. Päringu vastus võib siiski olla SSE-voog.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  kohalik alamprotsess suhtleb standardse sisendi ja väljundi kaudu. stdio valimine
  ei tähenda iseenesest tänapäevase protokolli valimist.

Pärand- **SSE** transpordivalik pole sama mis SSE-vastus
Streamable HTTP päringule. Kasuta seda ainult siis, kui lood teadlikult ühenduse pärandteenusega
ja ühilduva kliendiga. Märgi pärandühendus pärandühendusena,
mitte tõendina tänapäevase protokolliga ühilduvuse kohta.

Kalkulaatori eraldiseisev test kontrollib tänapäevast avastamist ja tööriistakutseid; see ei
tõenda, millise versiooni rakendus valis. Oma ühenduse puhul pane kirja hosti
järk, serveri versioon, transpordiviis, tuvastatud protokolliversioon, tööriista argumendid,
ning tulemus või viga. SDK versioonid ja roheline ühenduseindikaator pole traadi
tasemel tõendid.

## Tõrkeotsing

| Sümptom | Mida kontrollida |
| --- | --- |
| Microsoft Learn pole loendis | Lisa see ülaltoodud URL-iga kohandatud HTTP-serverina; kontrolli organisatsiooni eeskirju ja võrguühendust. |
| Kalkulaator ei käivitu | Kontrolli Pythoni ja skripti absoluutseid asukohti, valitud stdio-transporti ning seda, kas sõltuvused on sellesse Pythoni keskkonda paigaldatud. Käivita pytest-käsk uuesti. |
| Kalkulaatori test aegub käsu `server/discover` | puhul. Kontrolli Pythoni ja SDK versioone ning korda testi. Test käivitab serveri käsuga `-u`; kui see ikka nurjub, pane viga kirja, selle asemel et eeldada ühenduse toimimist. |
| Rakenduse ühendus kalkulaatoriga aegub | Kontrolli, et `-u` oleks rakenduse serveri argumentides enne skripti asukohta. Kui ühendus ikka ebaõnnestub, vaata serveri olekut ja viga. |
| Tööriist pole vestluses saadaval | Kontrolli serveri olekut ja lubatud tööriistu jaotises **Paigaldatud**, ning vaata üle kõik õiguste küsimised ja veateated. Kinnita, et vestlus kasutab keskkonda, kus server on saadaval. |
| Vastusele ei eelne tööriistakutset | Palu sõnaselgelt nimetatud tööriista kasutada ja vaata kutse üle. Ära pea ilma tööriista abita antud vastust eduka ühenduse tõendiks. |
| Jagamine nulliga tagastab vea | See on ootuspärane: näide lükkab nulliga jagaja tagasi. Eduka tulemuse saamiseks proovi nullist erinevat jagajat. |

Ära lülita vea lahendamiseks TLS-i kontrolli välja ega jaga mandaate.

## Kokkuvõte

Oled õppinud konfigureerima majutatud HTTP-serverit ja kohalikku stdio-serverit
ning eristama päriselt käivitatud tööriista kasutamist kontrollimata vastusest. Hoia
autentimine, tööriistaõigused ja protokolliühilduvus enda teenuste ühendamisel eraldi kontrollidena.
teenuste ühendamisel.

Lõpuks selgita, miks edukas `add` tulemus ei tõenda, et rakendus
kasutas `2026-07-28`t: sama tulemuse võib anda ka ühilduv pärandühendus.
Kui oled lõpetanud, keela kalkulaatoriserver või eemalda see jaotisest **Kohanda** >
**Paigaldatud** kui sul pole seda enam vaja.

Naase [mooduli ülevaate juurde](../README.md#finish-the-journey) ja vali
järgmine projekt või jaga õpitut.

## Lisamaterjalid

- [GitHub Copiloti rakenduse kohandamine](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Rakenduse hoidla konfiguratsiooni viide](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Kasutab `.github/github-app.yml` rakenduse hoidla sätete jaoks; ära eelda, et see on
  MCP-serveri konfiguratsiooniskeem.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [MCP kogukonna suhtluskanalid](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->