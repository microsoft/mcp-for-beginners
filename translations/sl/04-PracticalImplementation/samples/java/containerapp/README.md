# Kalkulator varnosti vsebine

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2 in
LangChain4j 1.24.1. Odjemalec MCP izrecno izbere `2026-07-28`, brez
podedovanega nadomestnega načina.

To je napredna izbirna veja
[lekcije s praktično implementacijo](../../../README.md), predvidoma traja 60–120
minut brez upoštevanja namestitve, prenosov in zagotavljanja virov v oblaku. Morali bi biti
vešči uporabe Jave, zagona strežnika MCP HTTP in okoljskih spremenljivk.
Za teste brez povezave ne potrebujete virov Azure; spletna vaja zahteva uvedbo modela Microsoft
Foundry, vir Azure Content Safety in delujoč strežnik
kalkulatorja. Storitve v oblaku lahko povzročijo stroške.

Sledili boste pozivu skozi preverjanje, model in orodje kalkulatorja ter
ugotovili, katera preverjanja ne nadomeščajo preverjanja pristnosti ali avtorizacije.
LangChain4j je knjižnica za Javo, ki povezuje model z odjemalcem MCP. Končna točka
je naslov, ki ga aplikacija uporablja za dostop do storitve. Uvedba modela
je model, ki je na voljo na končni točki storitve.

## Arhitektura sistema

Ta projekt prikazuje spletno aplikacijo, ki pred posredovanjem uporabniških pozivov storitvi kalkulatorja prek protokola Model Context Protocol preveri varnost vsebine (MCP).

![Diagram zaporedja, ki prikazuje preverjanje pozivov, klice kalkulatorja in preverjanje odgovorov.](../../../../../../translated_images/sl/plant.b079fed84e945b7c.webp)

Korak »Prikaži opozorilo« na diagramu je za nevaren odgovor nepopoln:
prikazana analiza varnosti vključuje tudi označeno besedilo odgovora.

### Kako deluje

1. **Uporabniški vnos**: Uporabnik v spletnem vmesniku vnese poziv za izračun
2. **Preverjanje varnosti vsebine (vhodnega podatka)**: Poziv analizira API Azure Content Safety
3. **Odločitev o varnosti (vhodnega podatka)**:
   - Če je vsebina varna (stopnja resnosti < 2 v vseh kategorijah), se nadaljuje do kalkulatorja
   - Če je vsebina označena kot potencialno škodljiva, se postopek ustavi in prikaže opozorilo
4. **Integracija kalkulatorja**: Varno vsebino obdela LangChain4j, ki komunicira s strežnikom kalkulatorja MCP
5. **Preverjanje varnosti vsebine (izhodnega podatka)**: Odgovor bota analizira API Azure Content Safety
6. **Odločitev o varnosti (izhodnega podatka)**:
   - Če je odgovor bota varen, se prikaže uporabniku
   - Če je odgovor bota označen kot potencialno škodljiv, polje z odgovorom
     prikaže opozorilo, vendar prikazana varnostna analiza še vedno vključuje
     označeno besedilo odgovora
7. **Odgovor**: Rezultati (če so varni) se prikažejo uporabniku skupaj z obema varnostnima analizama

## Uporaba protokola Model Context Protocol s storitvami kalkulatorja

Ta projekt prikazuje, kako uporabiti protokol Model Context Protocol (MCP) za klicanje storitev kalkulatorja MCP iz LangChain4j. Implementacija uporablja lokalni strežnik MCP, ki deluje na vratih 8080 in zagotavlja operacije kalkulatorja.

### Nastavitev Azure Content Safety

Pred uporabo funkcij za preverjanje varnosti vsebine morate ustvariti vir storitve Azure Content Safety:

1. Prijavite se v [Azure Portal](https://portal.azure.com)
2. Kliknite »Create a resource« in poiščite »Content Safety«
3. Izberite »Content Safety« in kliknite »Create«
4. Vnesite enolično ime za vir
5. Izberite naročnino in skupino virov (ali ustvarite novo)
6. Izberite podprto regijo (preverite [Razpoložljivost regij](https://azure.microsoft.com/en-us/global-infrastructure/services/?products=cognitive-services) za podrobnosti)
7. Izberite ustrezno cenovno raven
8. Kliknite »Create«, da uvedete vir
9. Ko je uvedba končana, kliknite »Go to resource«
10. V levem podoknu v razdelku »Resource Management« izberite »Keys and Endpoint«
11. Kopirajte enega od ključev in URL končne točke za uporabo v naslednjem koraku

### Konfiguracija okoljskih spremenljivk

V terminalu, iz katerega boste zagnali aplikacijo, nastavite končno točko modela Microsoft Foundry, ključ API-ja in ime obstoječe
uvedbe. Naslednji
primer je za PowerShell; nadomestne vrednosti zamenjajte lokalno in nikoli ne potrdite ključev v repozitorij:

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "<deployment-name>"
$env:CONTENT_SAFETY_ENDPOINT = "<content-safety-endpoint>"
$env:CONTENT_SAFETY_KEY = "<content-safety-key>"
```

V lupini POSIX uporabite `export` namesto tega:

```sh
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="<deployment-name>"
```

Za funkcije varnosti vsebine nastavite:
```sh
export CONTENT_SAFETY_ENDPOINT="<your_content_safety_endpoint>"
export CONTENT_SAFETY_KEY="<your_content_safety_key>"
```

Aplikacija potrebuje veljavne poverilnice. Če nastavitve Content Safety manjkajo,
se uporabijo nadomestne vrednosti, s katerimi se ni mogoče avtenticirati; manjkajoča
končna točka modela prav tako prepreči zagon. Skrivnosti ne prilepite v pozive in ne
delite izpisa terminala, ki jih vsebuje.

### Zagon strežnika kalkulatorja MCP

V ločenem terminalu upoštevajte
[navodila za strežnik kalkulatorja Java](../../../../03-GettingStarted/01-first-server/solution/java/README.md)
za izdelavo in zagon strežnika na localhost:8080. Med uporabo aplikacije naj strežnik
deluje. Odjemalec se poveže prek `http://127.0.0.1:8080/mcp` protokola Streamable
HTTP.

## Opis projekta

Ta projekt prikazuje integracijo protokola Model Context Protocol (MCP) z LangChain4j za klicanje storitev kalkulatorja. Glavne funkcije vključujejo:

- Uporabo MCP za povezavo s storitvijo kalkulatorja za osnovne matematične operacije
- Dvoslojno preverjanje varnosti vsebine tako uporabniških pozivov kot odgovorov bota
- Integracijo z uvedenim modelom Microsoft Foundry prek LangChain4j
- Uporabo prenosa Streamable HTTP za MCP (LangChain4j `StreamableHttpMcpTransport`)
- Izdelano z Java 25 LTS, Spring Boot 4.1.2 in LangChain4j 1.24.1

## Izdelava in testiranje

```powershell
mvn clean verify
```

To zaženite iz `04-PracticalImplementation/samples/java/containerapp` in
pričakujte Mavenov `BUILD SUCCESS`. Če Maven ali Java nista najdena, preverite
nameščene različice in terminal `PATH`; če prenosi odvisnosti ne uspejo, preverite
povezavo z registrom in po ugotovitvi vzroka napake poskusite znova.

Testi brez povezave zaženejo lokalni testni strežnik in preverijo, ali lahko odjemalec MCP
odkrije, prikaže in pokliče orodja z zahtevano različico in glavami HTTP.
Drugi testi nadomestijo model in storitve Content Safety s testnimi dvojniki,
zato lahko preverijo vhodne in izhodne podatke brez Azure. Seznam orodij kalkulatorja
je določen; odjemalec se ne naroči na spremembe seznama orodij.

Microsoft Entra ID je Microsoftova storitev za upravljanje identitete in dostopa.
Klici storitve Content Safety v živo, klici modela Microsoft Foundry, Entra ID in uvedba v Azure
zahtevajo ločene poverilnice in jih je treba preveriti posebej.
Spletna aplikacija privzeto posluša na `127.0.0.1` ; pred izpostavitvijo zunaj svojega računalnika preverite avtentikacijo in
zaščite HTTP.

## Integracija Content Safety

Projekt preverja tako uporabniške vnose kot sistemske odgovore:

1. **Preverjanje vhodnih podatkov**: Vse uporabniške pozive se pred obdelavo analizirajo glede kategorij škodljive vsebine, kot so sovražni govor, nasilje, samopoškodovanje in spolna vsebina.

2. **Preverjanje izhodnih podatkov**: Sistem preverja ustvarjene odgovore z uporabo
   istih filtrov za varnost vsebine. Analiza prikaže preverjeno besedilo,
   vključno z označenimi odgovori.

Preverjanje zmanjša tveganje, vendar ne zagotavlja, da bo zaznana vsa škodljiva vsebina.
Preglejte kategorije in pragove storitve glede na svoj primer uporabe.

## Spletni odjemalec

Aplikacija vključuje uporabniku prijazen spletni vmesnik, ki uporabnikom omogoča interakcijo s sistemom Content Safety Calculator:

### Funkcije spletnega vmesnika

- Preprost in intuitiven obrazec za vnos pozivov za izračun
- Dvoslojno preverjanje varnosti vsebine (vhodnih in izhodnih podatkov)
- Povratne informacije o varnosti poziva in odgovora v realnem času
- Barvno označeni kazalniki varnosti za lažjo razlago
- Čista, odzivna zasnova, ki deluje v različnih napravah
- Primeri varnih pozivov za usmerjanje uporabnikov

### Uporaba spletnega odjemalca

1. Zaženite aplikacijo:
   ```sh
   mvn spring-boot:run
   ```

2. Odprite brskalnik in pojdite na `http://localhost:8087`

3. V predvideno besedilno polje vnesite poziv za izračun (npr. »Izračunaj vsoto 24,5 in 17,3«)

4. Kliknite »Submit«, da obdelate zahtevo

5. Oglejte si rezultate, ki bodo vključevali:
   - analizo varnosti vsebine vašega poziva
   - izračunani rezultat (če je bil poziv varen)
   - analizo varnosti vsebine odgovora bota
   - morebitna varnostna opozorila, če je bil označen vhodni ali izhodni podatek

Pri zgornjem primeru bi moral uspešen odgovor prikazati rezultat `41.8`
in obe varnostni analizi. Besedilo modela se lahko razlikuje. Če se aplikacija ne zažene,
preverite okoljske spremenljivke in se prepričajte, da kalkulator posluša na
vratih 8080. Če preverjanje ali klici modela ne uspejo, preverite ustrezno končno točko,
uvedbo, poverilnice in dostop do storitve; pri deljenju napak ne objavite poverilnic.
Pritisnite Ctrl+C v vsakem terminalu, da ustavite oba lokalna procesa.
Ko končate, izbrišite vse vire v oblaku, ustvarjene samo za to vajo.

## Preverite in nadaljujte

**Preverite:** Ali uspešno preverjanje vhodnih podatkov pomeni, da je ustvarjeni odgovor varen
ali da je uporabnik pooblaščen za klic orodja? Ne. Aplikacija odgovor
preveri posebej, preverjanje pa ne podeljuje dovoljenj in ne zagotavlja
varnosti.

Aplikacija preveri poziv, pri sprejetem vnosu pokliče model in kalkulator
ter preveri odgovor. Ta primer je lokalna predstavitev, ne
varnostna meja za produkcijsko okolje.
Vrnite se na [vajo v lekciji](../../../README.md#exercise) ali nadaljujte na
[najboljše prakse](../../../../08-BestPractices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->