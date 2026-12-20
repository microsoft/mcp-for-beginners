# Adverzarialno sklepanje več agentov z MCP

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17**, `mcp` **2.3.0**, in `openai` **3.44.0**, zaklenjeno v
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stopnja 5 · Napredno · Predviden čas 60–120 minut**, brez časa za nastavitev, prenose
in zagotavljanje virov v oblaku. Dokončajte [modul 09](../../09-CaseStudy/README.md)
in pripravite [lokalno testno okolje](../README.md#run-and-validate).
Tu adverzarialno pomeni, da agenti namerno preučijo nasprotne argumente;
to jim ne dovoljuje zaobiti zaščitnih ukrepov orodij.
Izhodišče je primerjalni pristop, na primer odgovarjanje na ista vprašanja
z enim agentom, s katerim ovrednotite razpravo.

## Cilji učenja

- Neodvisnim agentom dodelite nasprotni vlogi sklepanja na podlagi skupnih dokazov MCP.
- Ohranite izvor dokazov, hkrati pa pogovor vsakega agenta ločite.
- Dodajte omejen korak presojevalca, ki poroča o negotovosti.
- Razlikujte med soglasjem v razpravi in pravilnostjo ter centralno uveljavljajte pravilnike za orodja.

## Preizkus primera

Funkcija [debate](../../../../05-AdvancedTopics/samples/debate.py) uporablja trenutni ponudnikov SDK in
uradni MCP `Client`. Iste dokaze samo za branje pridobi prek
`route_query`, nato pa jih pošlje dvema neodvisnima klicema Responses:

| Vloga | Navodilo |
| --- | --- |
| Za | Utemelji trditev ter navedi vir in negotovost |
| Proti | Ugovarjaj trditvi na podlagi istih dokazov |
| Presojevalec | Primerjaj oba argumenta z dokazi; soglasje ni dokaz |

`asyncio.TaskGroup` omeji obe vzporedni nalogi argumentiranja in prekliče
vzporedno nalogo, če ena ne uspe. Rezultate oceni tretji, ločeni klic ponudnika.
Izhod vsakega argumenta je omejen na 400 žetonov, izhod presojevalca pa na 500 žetonov.
Ni rekurzivnega zaganjanja agentov ali neomejene zanke razprave.

Dokazi izvirajo iz izrecno določene sintetične testne zbirke v datoteki
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ne predstavljajo
dejanskih vremenskih podatkov in niso nadomestilo ob izpadu ponudnika. Za praktično vajo
z raziskovanjem v živo jih namerno zamenjajte s
[preizkušenim iskalnim strežnikom](../web-search-mcp/README.md)ter ohranite URL-je in datume.

## Zagon in testiranje

V imeniku `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

test kliče `debate` z dejanskim sodobnim odjemalcem MCP in ponarejenim
ponudnikom. Preveri skupne dokaze, nasprotni vlogi, ločene klice,
vhod presojevalca, omejitve izhodov in obravnavo napak. Most
[Foundry](../mcp-foundry-agent-integration/README.md) zagotavlja vzorec za
uvajanje in poverilnice za gostiteljsko aplikacijo v živo.

Če želite iz gostitelja priklicati razpravo, podajte njegovo konfigurirano odjemalsko knjižnico ponudnika,
`Client(..., mode="2026-07-28")`, ime uvajanja in omejeno trditev.
Poverilnice ponudnika hranite zunaj pozivov in argumentov orodij.
Lokalni testi ne preverjajo razprav z živimi modeli in ne potrjujejo izboljšanja
kakovosti ali načina obračunavanja v oblaku. Za njihovo ovrednotenje so potrebni poverilnice
in nabor podatkov za vrednotenje.

## Omejitve in varnost

Dva agenta lahko izhajata iz iste napačne predpostavke. Presojevalec lahko daje prednost tekočemu besedilu
pred dokazi. Ta vzorec ovrednotite v primerjavi z izhodiščem z enim agentom, tako da uporabite
vprašanja z znanimi odgovori, preverjanje navedb virov in človeški pregled. Merite tudi dodatno
zakasnitev in stroške, ne le stopnje napak.

Dostop do orodij ostaja odločitev pravilnika gostiteljskega/strežnika. Nasprotni vlogi ne dajeta
dovoljenja za izvajanje kode, brskanje po zasebnih virih ali zaobidenje odobritev.
Ta primer namerno ne omogoča poljubnega orodja za izvajanje kode.
Pridobljeno besedilo ostane nezaupanja vreden podatek, tudi če ga citirata oba agenta.

MCP nima protokolarne seje, ki bi samodejno delila zgodovino agentov. Ta
funkcija pošlje izrecen sveženj dokazov v ločene klice ponudnika.
Če shranjujete artefakte razprave, povežite identifikatorje z overjeno identiteto,
omejite čas hranjenja in ob branju znova preverite pooblastila.

## Vaja

Ustvarite majhen nabor za vrednotenje, ki vsebuje dvoumne in napačne trditve. Primerjajte rezultate
z enim agentom, z razpravo in po človeškem pregledu. Dodajte primer neuspeha ponudnika
in preverite, ali aplikacija sporoči napako, namesto da si izmisli
argument ali razglasi soglasje.

## Preverjanje in povzetek

Če se oba agenta strinjata, ali je trditev dokazana? Ne. Lahko izhajata iz iste napačne predpostavke
ali zavajajočih dokazov. Neodvisno preverite vire in primerjajte razpravo
z izhodiščem; gostitelj še vedno uveljavlja ista dovoljenja za orodja.

## Kaj sledi

**Prejšnja tema:** [funkcije protokola](../mcp-protocol-features/README.md) ·
**Naslednja tema:** vrnite se na [kazalo naprednih tem](../README.md) in izberite drugo temo.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->