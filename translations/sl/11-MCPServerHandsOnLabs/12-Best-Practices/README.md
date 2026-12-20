# Najboljše prakse in optimizacija

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Dokončajte [skupno rešitev](../solution/README.md) pred zaključno nalogo.
Predvidite 45–90 minut, brez časa za nastavitev in zagotavljanje virov. Najprej preglejte predhodne
vaje. Naloge za sprotno pridobivanje, podatkovne zbirke, pakiranje in oblak zahtevajo
ustrezne izbirne odvisnosti.

## Učni cilji

- Uveljavite optimizacije zmogljivosti na podlagi meritev.
- Varnostno utrdite meje aplikacije, identitete, omrežja in podatkovne baze.
- Načrtujte razširljive vzorce uvajanja.
- Vzpostavite postopke za spremljanje, vzdrževanje in obnovitev.
- Nadzorujte stroške, ne da bi prikrivali napake.
- Prispevajte ponovljive izboljšave skupnosti MCP.

## Optimizirajte na podlagi dokazov

Med prilagajanjem ohranite meje poimenovanih poizvedb in najemnikov. Začnite z
načrti poizvedb, čakalnim časom v naboru povezav in zakasnitvijo ponudnika na znanem naboru podatkov. Ohranite natančne
rezultate in izolacijo najemnikov pri primerjavi spremembe indeksa, predpomnilnika ali razvrščanja.

Ne onemogočajte sekvenčnih pregledov globalno, ne nastavljajte privilegiranih nastavitev strežnika pri
običajnih prevzemih povezav iz bazena ali povečujte omejitev bazena zgolj na podlagi števila jeder. Upoštevajte
vsako repliko, proces za vnos podatkov, vzdrževalno opravilo in kvoto nadaljnjih sistemov.
Časovne omejitve in preklici morajo povrniti transakcije in sprostiti povezave.

Predpomnjenje ustvari novo mejo podatkov. Rezultate ključite po najemniku in po avtorizacijsko pomembni
identiteti/različici pravilnika, argumentih poizvedbe in različici korpusa modela/kjer je to primerno.
Omejite velikost in življenjsko dobo predpomnilnika. Preklici dovoljenj in posodobitve podatkov zahtevajo razveljavitev predpomnilnika.
Učna aplikacija se namenoma izogiba globalnemu procesnemu predpomnilniku rezultatov/vdelav,
zato noben skriti predpomnilnik ne more prenesti rezultatov ene shrambe v drugo.

## Ohranite varnostni model nedotaknjen

Preglejte [varnostni laboratorij](../02-Security/README.md) preden izpostavite katero koli omrežno
končno točko. Proizvodni kontrolni seznam vključuje aktualne metapodatke OAuth/PKCE/resursne
kazalnike, natančno preverjanje odgovorov izdajatelja, preverjanje občinstva, brez žetonskega
posredovanja, Host/Origin/zaščita DNS, najmanjši privilegiji, parametrizirani SQL,
ključi, varni za posamezne najemnike, in dejanski negativni preizkusi RLS.

Noben model/argument orodja ne podeljuje dostopa do shrambe. Žeton za nadaljevanje mora biti
izrecen, vezan na klicatelja, omejen na določen obseg, z rokom veljavnosti in preklicljiv, pri čemer je treba pooblastila
znova preveriti ob vsaki uporabi. requestState, odkrivanja, nastavitve zbirke podatkov
ali trajne povezave nikoli ne spremenite v poverilnico za identiteto.

Identitete za izvajanje, zajemanje, migracijo, varnostno kopiranje in uvajanje naj bodo ločene.
Zamenjajte poverilnice po odobrenem postopku za operaterje in preverite, ali stari
poverilnični/ročaji ne delujejo več. Ne menjajte resničnih poverilnic in ne oslabite
varnostnih nastavitev v okviru privzetega testnega ukaza vadnice.

## Načrtujte zanesljivo delovanje

Promovirajte nespremenljive artefakte skupaj z njihovo izvorno revizijo in razrešitvijo odvisnosti,
dokazi o izvedenih testih in znanimi vrzelmi. Po nadgradnjah SDK znova preverite vedenje protokola:
odkrivanje, zahtevane vrste rezultatov, napake različic, MRTR in metapodatki zahtev
so navzven opazno vedenje, ne zgolj kljukica pri različici paketa.

Vzdržujte preizkušen priročnik za varnostno kopiranje/obnovitev, načrt za preklop ob odpovedi, artefakt za povrnitev,
dežurnega skrbnika, pravilnik o hrambi in omejeno politiko ponovnih poskusov. Predvidite sredstva za dnevnike,
shrambo podatkovne baze/indekse, vektorske predstavitve, omrežje in neizkoriščene zmogljivosti. Ponudnik
napaka ni dovoljenje za vračanje izmišljenih vektorskih predstavitev ali za trditev, da gre za prazen
uspešen rezultat.

Namestitev v oblaku, interoperabilnost gostiteljev in cilji ravni storitev zahtevajo
preverjanja v ustreznem okolju.

## Zaključna ocena

| Naloga | Dokazila o sprejemu |
| --- | --- |
| Zaženite uradnega odjemalca | Trenutno odkrivanje in strukturirano poročilo s pričakovanimi skupnimi števili začetnih podatkov |
| Predstavite MRTR | Krog vprašanj brez dela z DB; izida sprejetja in preklica |
| Zavrnite nepooblaščeno shrambo | Brez/klica ponudnika repozitorija in izrecne napake |
| Preverite vezavo SQL/konteksta | Pogodbeni testi brez povezave in preizkus RLS z enim samim resničnim povezovalnim bazenom |
| Primerjajte pridobivanje | Pooblaščeni semantični/hibridni rezultati in izmerjen nabor relevantnosti z uporabo resničnih vdelav |
| Prilagodite poizvedbo | Pred/načrti po spremembi, enaka pravilnost, realistični podatki o zakasnitvi |
| Zapakirajte aplikacijo | Pregledana vsebina slike, izvajanje brez korenskih pravic, brez vdelanih poverilnic |
| Načrtujte oddaljeno uvajanje | Preizkušen žeton/Origin/meja najemnika pred izpostavitvijo ingressu |
| Vadite operacije | Rezultat obnovitve, merila za povrnitev, odgovorna oseba za opozorila in anonimizirana telemetrija |

Preden zaključni projekt šteješ za dokončan, opravi vse ustrezne preverbe.
Samo uspešno opravljena zbirka testov brez povezave ne dokazuje delovanja podatkovne zbirke v živo/delovanja v oblaku
ali pripravljenosti za produkcijsko okolje.

## Prispevajte odgovorno

Spremembe odprite z minimalnim primerom za reprodukcijo, trenutno različico SDK-ja/specifikacije, izrecne
ukaze za preizkuse in vir vsakega vzorca. Uporabite repozitorijev
[vodnik za prispevke](../../CONTRIBUTING.md) in
[varnostno politiko](../../SECURITY.md) za ustrezen kanal za prijavo.

Za nadaljnje delo dodajte eno omejeno poslovno poročilo ali ovrednotite drugačno
strategijo pridobivanja. Strežnika ne razširite na poljuben SQL samo zato, da bi
bil prikaz bolj prilagodljiv.

## Kaj ste se naučili

Celotna pot združuje trenutne mehanizme MCP, izrecno pooblastilo, skladen
model baze podatkov, dejanske adapterje za pridobivanje in operacije, temelječe na dokazih.
[Prejšnje: spremljanje](../11-Monitoring/README.md) |
[Naslednje: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->