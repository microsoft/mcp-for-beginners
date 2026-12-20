# Skaliranje aplikacije MCP brez stanja

Ta lekcija temelji na [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Primeri, ki jih je mogoče zagnati, uporabljajo Python **3.13.17**, `mcp` **2.3.0**, in
[fiksirane odvisnosti modula](../../../../05-AdvancedTopics/requirements.txt).

**5. stopnja · Napredno · Predvidoma 60–120 minut**, brez nastavitve, prenosov
in zagotavljanja virov v oblaku. Zaključite [modul 09](../../09-CaseStudy/README.md)
in pripravite [lokalno testno okolje](../README.md#run-and-validate).
Skaliranje povečuje zmogljivost z dodajanjem virov ali kopij storitve (replik).
Latenca p95 je na primer odzivni čas, v katerem je bilo zaključenih 95 %
izmerjenih zahtevkov.
Čas veljavnosti (TTL) je obdobje, v katerem je mogoče znova uporabiti predpomnjeni rezultat.
Idempotentno operacijo je mogoče ponoviti brez dodatnih učinkov.
Dogodki, ki jih pošilja strežnik (SSE) prenašajo strežniške dogodke prek HTTP. JSON-RPC je
format sporočil za zahtevke in odgovore.

## Učni cilji

- Skalirajte replike brez zanašanja na stanje povezave MCP.
- Omejite porabo procesorja, I/O, sočasnost in stroške ponudnikov.
- Uporabljajte namige za predpomnjenje brez prečkanja avtorizacijskih meja.
- Zasnovajte obravnavo napak ter merite prepustnost in latenco v repu porazdelitve.

## Začnite z dejanskim protokolom

Uporabite [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Izpostavlja aritmetično
orodje, uporablja Streamable HTTP in
se veže samo na povratni vmesnik s preverjanjem Host in Origin.

V imeniku `05-AdvancedTopics`:

```powershell
python samples\http_server.py
```

Strežnik posluša na `http://127.0.0.1:8000` in deluje, dokler
ne pritisnete Ctrl+C. Sam delujoč proces še ne prikazuje skaliranja. Če so
vrata že zasedena, pred ponovnim poskusom ustavite drugo lokalno storitev ali izberite prosta vrata
v kopiji primera.

To je **lokalni testni primer**, z javnimi podatki, ne postavitev s preverjanjem pristnosti.
Za zaščitene delovne obremenitve pred izpostavitvijo storitve začnite s
[primerom OAuth](../mcp-oauth2-demo/README.md) in
[varnostnimi zahtevami](../mcp-security/README.md) .

## Horizontalno in vertikalno skaliranje

Vsak trenutni zahtevek vsebuje različico protokola in zmožnosti odjemalca;
inicializacijskega rokovanja ali `Mcp-Session-Id`ni. Brezstančne
replike lahko obravnavajo neodvisne zahtevke. Odkrivanje ne ustvari
seje, vezane na strežnik, seznami kataloga pa se ne razlikujejo glede na povezavo.

Stanje aplikacije hranite v avtorizirani skupni storitvi in se nanj sklicujte z
izrecnimi ročicami, ki jih ustvari strežnik.
[Testni primer za kontekst](../../../../05-AdvancedTopics/samples/advanced_server.py) svoje
kratkožive ročice namenoma hrani v enem procesu: prikazuje lastništvo in potek veljavnosti,
**ne** pa porazdeljene shrambe. Če bi ga postavili za izravnalnik obremenitve, ne da bi
zamenjali to shrambo, ročice na drugih replikah ne bi bile na voljo.

Pri vertikalnem skaliranju znova uporabljajte povezave s ponudniki, poskrbite, da I/O podpira preklic,
ne blokirajte zanke dogodkov in omejite delo na posamezen klic. Iskalni strežnik
znova uporablja enega odjemalca HTTP; `stream_observations` sprejme le 1–10 zapisov.
Za procesorsko zahtevno delo uporabite omejen nabor delavcev, namesto da ustvarjate neomejeno število
opravil.

## Predpomnjenje

Odkrivanje, seznami in branje virov vključujejo `ttlMs` in `cacheScope`.
Upoštevajte ničelni TTL in razliko med javnimi in zasebnimi podatki v predpomnilniku.
Ključi predpomnilnika za zaščiteno vsebino morajo vključevati avtorizacijski kontekst in
ustrezne parametre; sam skupni URI ni dovolj.

Orodja vračajte v stabilnem vrstnem redu in podatke v predpomnilniku načrtno razveljavljajte.
Časovne prekoračitve pri ponudniku ali neuspele avtorizacije nikoli ne predpomnite kot praznega
uspešnega rezultata. Upoštevajte omejitve ponudnika glede svežine podatkov in licenciranja.

## Zanesljivost in opazljivost

Nastavite celovite časovne roke in časovne omejitve za posamezne ponudnike. Omejite ponovne poskuse, po potrebi dodajte naključni zamik
in za ponavljanje operacij s stranskimi učinki zahtevajte
idempotentnost na ravni aplikacije. Prekinitev povezave pred odgovorom ni dokaz, da se operacija ni izvedla.
ID-ji dogodkov SSE in `Last-Event-ID` ponovno pošiljanje niso del trenutnega
prenosa; znova pošljite ustrezen zahtevek z novim ID-jem JSON-RPC.

Merite pogostost zahtevkov, stopnjo napak, dolžino čakalne vrste, porabo virov in latenco p50/p95/p99
. Žetonov in zasebnih podatkov orodij ne vključujte v telemetrijo. Ločeno beležite
zavrnitve ob sprejemu, napake ponudnikov in napake protokola.

## Vaja in dokazila

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

To so funkcionalna preverjanja, ne primerjalni preizkus zmogljivosti. Zasnujte obremenitveni test
s fiksno delovno obremenitvijo, omejitvijo sočasnosti, ciljno latenco in dovoljeno stopnjo napak.
Izvedite ga na dveh zaščitenih replikah in skupni shrambi konteksta. Lokalna
preverjanja ne dokazujejo porazdeljene obremenitve, samodejnega skaliranja ali preklopa ob odpovedi v oblaku; za to
so potrebni vzpostavljena postavitev in meritve.

## Preverjanje in povzetek

Ali lahko dve repliki varno delita kontekstne ročice tega testnega primera v njegovi trenutni obliki? Ne.
Ročice obstajajo v enem procesu. Postavitev z več replikami potrebuje
avtorizirano skupno shrambo, preverjanja ob vsaki uporabi in izmerjeno zmogljivost, namesto
predpostavke, da funkcionalni testi dokazujejo doseganje ciljne prepustnosti.

## Kaj sledi

**Prejšnje:** [neposredni klic modela](../mcp-sampling/README.md) ·
**Naslednje:** [varnost](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->