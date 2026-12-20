# „Azure Content Safety“ įgyvendinimas naudojant MCP

Ši pamoka skirta [MCP specifikacijai 2026-07-28][mcp-spec].
Taikykite galiojančius [autorizacijos reikalavimus](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
ir [oficialiąsias geriausias saugos praktikas](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).
Čia aprašomas integravimo šablonas, o ne paleidžiama „Azure“ SDK realizacija.
Kartu pateikiamas vietinis autorizacijos pavyzdys neįdiegia jokių „Azure“ išteklių.

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Lygis:** Vidutinio sudėtingumo projektavimo nuoroda. **Numatoma trukmė:** 20 minučių,
neįskaitant parengimo.

**Būtinosios žinios:** Perskaitykite [„Azure Content Safety“ sąvokų aprašą](./azure-content-safety.md)
ir užbaikite [saugos pamoką](./README.md). **Tarpinė programinė įranga** yra kodas, kuris
vykdomas apdorojant užklausas; o **klasifikatorius** analizuoja turinį, ieškodamas
galimų pavojų. Klasifikatoriaus rezultatas nesuteikia autorizacijos. Žr.
[išplėstines sąvokas](./README.md#terms-for-the-advanced-references) OAuth
užklausų sąvokas. Šiame puslapyje aprašoma, kur turi būti atliekami patikrinimai; tai nėra paleidžiama
„Azure“ SDK realizacija. Paslaugai nustatyti naudokite pateiktą „Azure“ trumpąją instrukciją.

## Mokymosi tikslai

Perskaitę šią projektavimo nuorodą galėsite:

- Įterpti turinio tikrinimą ir autorizaciją į užklausų apdorojimo eigą.
- Apibūdinti, ką daryti, jei būtinas tikrinimas baigiasi skirtajam laikui pasibaigus.

> **Nagrinėjama OWASP MCP rizika**: [MCP06 – ketinimų srauto nukreipimas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)

Siekiant sustiprinti MCP saugą nuo komandų injekcijos, įrankių užnuodijimo ir kitų su DI susijusių pažeidžiamumų, labai rekomenduojama integruoti „Azure Content Safety“. Šis įgyvendinimo vadovas atitinka [MCP saugos aukščiausiojo lygio susitikimo seminaro (Sherpa)](https://azure-samples.github.io/sherpa/) 3 stovyklos: I/O saugos.

## Integravimas su MCP serveriu

Norėdami integruoti „Azure Content Safety“ su MCP serveriu, įtraukite turinio saugos filtrą kaip tarpinę programinę įrangą į užklausų apdorojimo grandinę:

1. Paleisdami serverį inicijuokite filtrą.
2. Autentifikuokite kiekvieną užklausą, patikrinkite aprėptis ir argumentus bei patikrinkite jos
   `Host`, `Origin`, rezervuotus `_meta`ir atspindėtas HTTP antraštes.
3. Prieš vykdydami įrankį patikrinkite nepatikimą turinį. Operacijų leidimus laikykite
   nepriklausomus nuo turinio klasifikatoriaus sprendimo.
4. Prieš grąžindami patikrinkite siunčiamą turinį, įskaitant turinį, gautą
   iš tolesnių įrankių. Išsaugokite protokolo `resultType` voką.
5. Registruokite nuasmenintus saugos įvykius ir įspėkite apie politikos pažeidimus, bet
   neregistruokite žetonų, asmens duomenų ar neapdoroto jautraus turinio.
6. Jei tikrinimas nepavyksta, sustabdykite apsaugotą veiksmą ir pateikite aiškią
   klaidą. Niekada netęskite taip, tarsi saugos patikrinimas būtų sėkmingas.

MCP `2026-07-28` neturi inicijavimo rankos paspaudimo ar protokolo seanso. Naudokite
`server/discover` ir aiškius argumentus arba su pagrindiniu subjektu susietas nuorodas. Jei naudojate
MRTR, iš naujo autorizuokite ir tikrinkite turinį kiekvieno bandymo metu; prieš naudodami patikrinkite apsaugotą
`requestState` . Žr.
[užklausų modelio kontrolinį sąrašą](./README.md#secure-the-current-request-model).

Turinio tikrinimas gali padėti aptikti nesaugų ar priešišką tekstą, tačiau negali
garantuoti, kad bus aptiktas įrankių užnuodijimas, duomenų išfiltravimas ar žalingas turinys.
Naudokite įrankių vientisumo patikras, prieigos valdiklius ir išvesties tvarkymą kaip atskiras
apsaugos priemones.

## Patikrinkite nesėkmės atvejį

Tarkime, tikrinimo paslaugos užklausa baigia galioti prieš įrankiui atliekant veiksmą,
kurį pagal jūsų politiką būtina patikrinti. Sustabdykite tą veiksmą ir pateikite
aiškią klaidą, užuot laikę, kad laiko limitas reiškia sėkmingą patikrinimą. Kartokite tik
gavę naują autorizuotą užklausą ir sėkmingai patikrinę turinį.

## Geriausia „Azure Content Safety“ integravimo praktika

1. **Tinkintos blokavimo sąrašų taisyklės**: Sukurkite tinkintas blokavimo sąrašų taisykles, skirtas konkrečiai MCP injekcijos šablonams
2. **Rimties lygio derinimas**: Nustatykite rimties slenksčius pagal konkretų naudojimo atvejį ir rizikos toleranciją
3. **Išsami aprėptis**: Taikykite turinio saugos patikras visoms įvestims ir išvestims
4. **Podėliavimas**: Tikrinimo rezultatus susiekite su turiniu, politika,/modelio versija ir
   nuomininko riba. Laikykitės `ttlMs`/`cacheScope` MCP rezultatams; nenaudokite pakartotinai
   kito pagrindinio subjekto podėlyje esančio turinio ar autorizacijos sprendimų.
5. **Veiksmai nesėkmės atveju**: Operacijoms, kurioms būtinas tikrinimas, taikykite uždarąją nesėkmės būseną
   paslaugai pasibaigus skirtajam laikui arba jai nepasiekiamai esant; pateikite aiškią klaidą
6. **Naudotojų informavimas**: Aiškiai informuokite naudotojus, kai turinys blokuojamas dėl saugos problemų
7. **Nuolatinis tobulinimas**: Reguliariai atnaujinkite blokavimo sąrašus ir šablonus, atsižvelgdami į naujas grėsmes

Klasifikatoriai patikimai neapsaugo nuo kiekvienos komandų injekcijos. Laikykite priimtą
turinį nepatikimu, taikykite mažiausiųjų teisių principą, išsprendę simbolines nuorodas
apribokite prieigą prie failų sistemos ir jautriems veiksmams reikalaukite žmogaus patvirtinimo.

## Papildomi ištekliai

### OWASP MCP saugos gairės
- [OWASP MCP „Azure“ saugos vadovas](https://microsoft.github.io/mcp-azure-security-guide/) – išsami OWASP MCP Top 10 apžvalga su „Azure“ įgyvendinimo pavyzdžiais
- [MCP06 – komandų injekcija](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/) – išsamūs komandų injekcijos mažinimo šablonai
- [MCP saugos aukščiausiojo lygio susitikimo seminaras](https://azure-samples.github.io/sherpa/) – praktinėje 3 stovykloje: I/O sauga aptariama turinio sauga

### „Azure“ dokumentacija
- [„Azure Content Safety“ apžvalga](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [„Prompt Shields“ dokumentacija](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [„Azure AI Content Safety“ trumpoji instrukcija](https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-text)

## Svarbiausia mintis

Tikrinkite turinį kaip atskirą sluoksnį ir sustabdykite apsaugotus veiksmus, jei būtinas
tikrinimas nepavyksta. Toliau autorizuokite užklausas ir ribokite prieigą prie įrankių.

## Kas toliau

- Ankstesnė tema: [„Azure Content Safety“ sąvokų aprašas](./azure-content-safety.md)
- Grįžti į: [Saugos pamoką](./README.md)
- Tęsti pagrindinį kelią: [Paprastas autentifikavimas](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->