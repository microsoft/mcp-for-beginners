# Spremljanje in opazljivost

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Začnite s telemetrijo, ki jo že oddajata
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) in [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Za to namenite 45–90 minut, brez časa za namestitev in pripravo virov. Opravite
[testiranje](../08-Testing/README.md); izbirna vaja v oblaku zahteva tudi
odobren vir Azure Monitor in ločeno konfiguriran izvoznik.

## Učni cilji

- Načrtujte integracijo z Application Insights.
- Oblikujte strukturirane dnevnike, ki upoštevajo zasebnost.
- Zbirajte smiselne meritve učinkovitosti.
- Konfigurirajte uporabna opozorila.
- Izdelajte nadzorne plošče za operativno spremljanje.
- Pripravite postopke za odpravljanje težav ob incidentih.

## Spremljajte izvedeno lokalno pot

Ovojnica operacije orodja meri pretečeni čas z monotono uro in
beleži stabilno ime orodja ter trajanje v stderr. Pričakovane napake zabeležijo vrsto
napake; adapterji ponudnika/baze podatkov v podrobnostih zasebnega odgovora zakrijejo
napaki, prikazani orodju. Proces nikoli ne izpisuje diagnostičnih podatkov v kanal MCP stdout
.

`tool_finished` pomeni, da se je operacija končala, **ne pa** da je bila uspešna. Povežite
z `tool_failed` in rezultatom orodja; števila zaključenih dogodkov ne uporabljajte
kot metrike uspešnosti. Izvoznik za produkcijsko okolje mora zabeležiti izrecno omejeno oznako
izida in korelacijo zahtevka v enem dogodku oziroma sponki./sponki.

Orodje za poročila prav tako zapiše prečiščeno število vrstic (`sales_summary row_count=N`)
v stderr prek istega dnevnika za operaterje. Ne pošilja obvestil dnevnika protokola,
ker je zmožnost beleženja MCP zastarela od različice 2026-07-28.
Zahteva, ki vsebuje `io.modelcontextprotocol/logLevel` ključ metapodatkov
še vedno ne prejme ničesar, prav tako pa se ne spremeni beleženje za operaterje in ne vzpostavi
trajnega stanja beleženja.

Zaženite preizkus prenosa, da opazujete takšno vedenje. Zajame stderr strežnika
in preveri, da stdout vsebuje samo JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

To so operativni signali, ne pa trajna shramba dogodkov za revizijsko rabo ali
neodvisen dokaz avtorizacije. V telemetrijo nikoli ne vključujte vrednosti SQL, surovih pozivov,
vektorjev, žetonov, nizov DSN, podatkov strank ali občutljivih rezultatov orodij.

## Dodajte Application Insights kot izrecno vajo

An **izvoznik** pošilja telemetrijo iz aplikacije v storitev za opazljivost.
Application Insights je storitev Azure, uporabljena pri tej izbirni vaji.
A **histogram** združuje meritve v intervale in tako pomaga prikazati njihovo porazdelitev.

Za odobreno okolje Azure upoštevajte aktualna navodila za
[Azure Monitor OpenTelemetry za Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
V ločeni, pregledani spremembi odvisnosti izberite in zaklenite združljivo distribucijo Azure Monitor,
nato pa jo enkrat konfigurirajte ob zagonu procesa. Ta lokalna aplikacija
ne namesti izvoznik v oblak in se ne pretvarja, da je poslala telemetrijo.

1. Ugotovite, kateri vir Application Insights je odobren, in preverite pravilnik/dostopa
   do hrambe. Konfiguracijo izvoznika posredujte prek zaščitenih nastavitev procesa.
1. Instrumentirajte vstop/in izhod iz orodja, pridobivanje povezave iz nabora, izvajanje SQL in klice ponudnika
   z nadrejenimi in/podrejenimi sponkami. Ne beležite stavkov baze podatkov ali teles zahtevkov,
   ki vsebujejo občutljive vrednosti.
1. Lokalne dogodke izida/in trajanja preslikajte v števce in histograme z omejenimi oznakami
   orodja/in stanja. Iz oznak meritev izpustite/ID-je strank/in izdelkov v trgovini.
1. Preverite prenos konteksta pri sočasnih zahtevkih in preklicih; kontekst uporabnika
   ali najemnika ne sme ostati pripet na ponovno uporabljeni povezavi ali opravilu/.
1. Ustvarite sintetičen primer uspeha, zavrnjeno trgovino, časovno omejitev in napako ponudnika.
   Preverite prejem, zakrivanje podatkov, vzorčenje in vedenje/ob praznjenju med zaustavitvijo.

Ta vaja zahteva, da namestite in konfigurirate izvoznik ter potrdite,
da Application Insights prejema dogodke. Upoštevajte aktualne API-je
SDK-ja/nameščenega izvoznika, namesto da bi prepisovali špekulativno instrumentacijo.

## Izberite meritve, ki odgovarjajo na operativna vprašanja

| Vprašanje | Signal | Preverjanje pred sprožitvijo opozorila |
| --- | --- | --- |
| Ali uporabniki prejemajo poročila? | Število klicev po orodju/izid in delež napak | Najmanjše število zahtevkov in manjkajoča telemetrija |
| Ali je baza podatkov preobremenjena? | Čakanje na povezavo iz nabora in trajanje ukaza | Število replik, največja velikost nabora in omejitev povezav z bazo podatkov |
| Ali se iskanje upočasnjuje? | Zakasnitev ponudnika/Napake 429 in trajanje poizvedbe | Kvota, velikost vektorskega korpusa in načrt indeksa |
| Ali kdo preizkuša meje dostopa? | Dogodki zavrnitve dostopa do trgovine/žetoni/in izvorni dogodki | Korelacija in lažno pozitivni zadetki brez razkrivanja skrivnosti |
| Ali je izdaja povzročila regresijo? | Primerjava zakasnitev/in napak po reviziji | Podobna kombinacija zahtevkov, časovno okno in velikost vzorca |

Nadzorna plošča naj prikazuje količino zahtevkov, napake, percentile zakasnitev,
čakanje na povezavo z bazo podatkov, omejevanje zahtevkov pri ponudniku in revizijo uvedbe. Razlikujte med nič aktivnosti
in manjkajočo telemetrijo. Uporabite izmerjene osnovne vrednosti in cilje ravni storitve,
ne pa izmišljenih odstotkov ali/pragov zakasnitve, prepisanih iz vzorca.

## Pripravite uporaben postopek za ukrepanje

Za vsako opozorilo zabeležite prizadeto storitev, resnost, odgovorno osebo, poizvedbo za triažo,
varen ukrep za ublažitev, pot eskalacije in preverjanje obnovitve.

Pri povečanem številu napak orodij primerjajte izide orodij z napakami povezave iz nabora in/napakami ponudnika.
Pri počasnih odzivih ločite pridobivanje povezave iz nabora, čas baze podatkov, čas ustvarjanja vdelav
in čas prehoda skozi prehod/. Pri pomislekih glede izolacije omejite dostop prek
odobrenega procesa in shranite prečiščene dokaze; nikoli ne onemogočite RLS, da bi obnovili
razpoložljivost.

Napaka izvoznika ne sme biti videti kot zdrava nedejavnost. Neodvisno spremljajte
izvoz in/napake pri praznjenju ter določite omejen pravilnik za/opuščanje podatkov.
Poverilnice za revizijo in spremljanje morajo imeti najmanjše potrebne pravice in omejeno obdobje hrambe.

## Vaja

Zabeležite lokalno uspešno poročilo, zavrnjeno trgovino in napako odvisnosti,
ne da bi beležili zasebne argumente. Na podlagi teh polj dogodkov pripravite osnutek nadzorne plošče in pravila za opozarjanje.
Pri vaji v oblaku opazujte iste sintetične primere
v predvidenem viru.

Preverite svoje razumevanje: `tool_finished` vključuje tako uspešne kot neuspešne
operacije. Samo po sebi ne more služiti kot števec uspešnosti.

## Kaj ste se naučili

Telemetrija je uporabna, kadar ohranja meje zahtevkov, zasebnost in pomen
izidov. [Prejšnje: uvajanje](../10-Deployment/README.md) |
[Naprej: najboljše prakse](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->