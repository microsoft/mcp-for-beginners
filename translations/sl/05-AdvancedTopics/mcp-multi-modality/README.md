# Vrni večmodalno vsebino MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabi Python **3.13.17** in `mcp` **2.3.0**, določeno v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Faza 5 · Napredno · Predvideno trajanje 60–120 minut**, brez upoštevanja nastavitve, prenosov
in zagotavljanja virov v oblaku. Dokončaj [Modul 09](../../09-CaseStudy/README.md),
nato pripravi [lokalno preskusno okolje](../README.md#run-and-validate).
Večmodalna vsebina združuje formate, kot so besedilo, slike in zvok.
Vrsta MIME določa obliko vsebine, na primer `image/png`.
Ponarejanje zahtev na strani strežnika (SSRF) povzroči, da strežnik pridobi nenameren
omrežni cilj.
Pulzno-kodna modulacija (PCM) predstavlja zvok kot zaporedje digitalnih vzorcev.

## Učni cilji

- Razlikuj prenos slik/in zvoka od analize ali generiranja z modelom.
- Vrni več tipiziranih vsebinskih blokov iz enega orodja.
- Ohrani vrste MIME ter preveri velikost in izvor koristnega tovora.
- Oblikuj dostopno besedilno alternativo za nebesedilni izhod.

## Zaženi primer

Orodje `media_preview` v [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
vrne dejanski `CallToolResult` ki vsebuje besedilo, PNG, kodiran v base64, in
kratek PCM WAV. SDK serializira `mimeType` in zahtevano
`resultType: "complete"` polje.

Predstavnostna vsebina je izrecno **sintetična**: slika z eno slikovno piko in 0,1 sekunde
tišine. To ne pomeni, da gre za razumevanje slik, prepoznavanje govora ali sprotno
generiranje pri ponudniku. Priloženo besedilo natančno opisuje vrnjeno vsebino.

V `05-AdvancedTopics`, zaženi:

```powershell
python -m pytest tests\test_advanced.py -q
```

Uradni odjemalec SDK pokliče orodje; preskus dekodira vrnjeno sliko
in WAV, preveri podpis PNG in prebere število zvočnih sličic. Za interaktivno
preizkušanje strežnika konfiguriraj gostitelja MCP, da zažene
`samples\advanced_server.py` z istim okoljem Python.
Pričakuj povzetek uspešnih in neuspešnih preskusov pytest; uspešen preskus potrjuje/pričakovano stanje uspeha ali neuspeha; uspešen preskus potrjuje
koristne tovore, ne pa tega, da jih model razume. Če `mcp` ni mogoče uvoziti,
aktiviraj okolje, pripravljeno v razdelku za nastavitev [modula](../README.md#run-and-validate).

## Meje analize in generiranja

Vsebinski bloki MCP prenašajo tipizirane podatke. Ponudnik mora še vedno izvesti analizo slike,
prepis govora ali sintezo. Uporabi konfigurirano namestitev, ki
podpira ta način in njegov dokumentirani API. Ne predpostavljaj, da kateri koli klepetalni model ali model
Responses podpira generiranje zvoka ali slik.

Lekcija o [neposrednem ponudniku](../mcp-sampling/README.md) prikazuje izolacijo poverilnic
in vstavljanje ponudnika s preskušenim orodjem za generiranje besedila. Te
meje upoštevaj pri dodajanju ponudnika predstavnostnih vsebin: preskusi natančno obliko zahteve,
zmožnosti/namestitve modela, pretvorbo odgovora in pot ob napaki. Lokalni
primer ne preizkuša sprotne analize in generiranja slik ali zvoka; za to
je potreben konfiguriran ponudnik.

## Varnost in uporabnost

Dovoli samo podprte vrste MIME in pred obdelavo dekodiraj ter/preveri koristne tovore.
Določi omejitve kodirane velikosti, dekodiranih dimenzij, trajanja zvoka in stroškov ponudnika. Ne nalagaj poljubnih poti ali
ne sledi URL-jem predstavnostnih vsebin, ki jih posreduje model, brez
pooblastil in zaščite pred SSRF. Po potrebi preglej nezaupanja vredne kodeke ali jih
izoliraj glede na zahteve svoje namestitve.

Vdelano besedilo in prepisani govor obravnavaj kot nezaupanja vreden vhod. Lahko vsebujeta
navodila, vendar ta ne preglasijo pravilnikov aplikacije.
Občutljive predstavnostne vsebine ne zapisuj v dnevnike in pred pošiljanjem zunanjemu ponudniku pridobi soglasje. Vrni smiselno besedilno alternativo ter po potrebi ohrani
atribucijo vira in časovne žige.
kjer je to primerno.

## Vaja

Zamenjaj sintetično sliko z lokalnim primerom, ki je na seznamu dovoljenih. Dodaj omejitev velikosti
in preskuse za neveljaven koristni tovor in vrsto MIME. Nato zasnuj orodje za prepis, ki uporablja ponudnika, z izrecno določenimi zahtevami glede
hrambe podatkov in odobritve
ter ga ne označi kot preverjenega, dokler ne preizkusiš delujočega API-ja.

## Preveri in ponovi

Ali prejem vsebinskega bloka PNG pomeni, da je model interpretiral sliko? Ne.
MCP prenaša tipizirano vsebino; analizo izvede ločen model ali ponudnik.
Primer vsebuje eno sintetično slikovno piko, tišino in besedilno
alternativo, ki ju opisuje.

## Kaj sledi

**Prejšnja lekcija:** [integracija](../mcp-integration/README.md) ·
**Naslednja lekcija:** [izrecni kontekst](../mcp-root-contexts/README.md).
Za osvežitev znanja o avtorizaciji ponovno obišči lekcijo o [OAuth v 3. fazi](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->