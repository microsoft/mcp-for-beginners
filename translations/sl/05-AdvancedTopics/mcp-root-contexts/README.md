# Izrecni kontekst in ročaji, ki jih ustvari strežnik

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Primer uporablja Python **3.13.17** in uradni `mcp` SDK **2.3.0**.

**Faza 5 · Napredno · Predvideno 60–120 minut**, brez časa za nastavitev, prenose,
in zagotavljanje virov v oblaku. Dokončajte [Modul 09](../../09-CaseStudy/README.md)
in pripravite [lokalno testno okolje](../README.md#run-and-validate).
Ročica je neprosojen identifikator, ki se uporablja za sklicevanje na stanje, shranjeno na strežniku. OS pomeni
operacijski sistem.

## Učni cilji

- Kontekst izrecno posredujte prek argumentov orodij in URI-jev virov.
- Ločite izbiro konteksta od dovoljenja za dostop do podatkov.
- Ustvarite, uporabljajte, pustite, da poteče, in prekličite neprosojen ročaj konteksta.
- Oblikujte stanje med klici brez sej protokola.

## Zakaj to nadomešča Roots

Aplikacija pogosto potrebuje več klicev, ki se nanašajo na isti dokument. To
ne zahteva, da odjemalec oglašuje korene datotečnega sistema ali da si strežnik zapomni
inicializirano povezavo. Izberite enega od treh trenutno uporabljenih vzorcev:

| Zahteva | Vzorec |
| --- | --- |
| Majhen kontekst | Kot argument posredujte ime dokumenta z dovoljenega seznama |
| Vsebina, ki jo je mogoče nasloviti | Branje `lesson://documents/weather` |
| Stanje med klici | Kot argument posredujte neprosojni ročaj, ki ga je ustvaril strežnik |

Niti URI niti ročica nista odločitev o avtorizaciji. Podana pot datotečnega sistema
ne podeljuje dovoljenja za branje te poti.

## Zaženite primer

Iz `05-AdvancedTopics`, namestite [zahteve z zaklenjenimi različicami](../../../../05-AdvancedTopics/requirements.txt)
v navideznem okolju, nato zaženite:

```powershell
python samples\advanced_client.py
```

Ta [strežnik](../../../../05-AdvancedTopics/samples/advanced_server.py) uporablja majhen seznam dovoljenih javnih dokumentov
namesto da bi sprejemal poljubne poti datotečnega sistema. Ta
[odjemalec](../../../../05-AdvancedTopics/samples/advanced_client.py) odpre `weather`, posreduje vrnjeni
ročaj funkciji `read_context`, in ga zapre v `finally` bloku. Uporablja
`Client(..., mode="2026-07-28")`; ni inicializacijskega rokovanja.

Ta `ContextStore` poveže vsak ročaj z lokalnim subjektom OS in poskrbi, da poteče
po 60 sekundah ter ob vsakem branju znova preveri seznam dovoljenih dokumentov. Preklic
odstrani ročaj. Neznani, pretečeni, ročaji z napačnim lastnikom in preklicani ročaji povzročijo
isto napako, zato klicatelji ne morejo ugotoviti, ali gre za ročaj drugega uporabnika.

To je **primer konteksta, ki uporablja samo stdio**. Njegova vezava na uporabnika operacijskega sistema je ustrezna
za lokalno zagnan podproces, ne pa za skupni oddaljeni strežnik HTTP. Različica v produkciji
mora identiteto pridobiti iz preverjene vmesne programske opreme za avtentikacijo,
ne pa iz argumenta orodja, metapodatkov odjemalca ali poljubne glave zahteve.
Če jih potrebuje več replik, shranite ročice v pooblaščeno skupno zaledno shrambo.
Ohranite preverjanje poteka veljavnosti in avtorizacije pri vsakem postopku, tudi če je ročica
kriptografsko nepredvidljiva.

## Dokažite, da je klicatelju B zavrnjen dostop do ročaja klicatelja A

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` v
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) zažene dva odjemalca v istem procesu
za delo z enim skupnim `ContextStore`, s principaloma `alice` in `bob`,
ter se dogovori za `2026-07-28`. Alice odpre kontekst in dobi ročaj. Bob
ponovno uporabi točno ta ročaj in prejme isto `Context unavailable` napako kot pri
ponarejenem ročaju, zato napaka ne razkrije, da ročaj obstaja. Bobov
`close_context` prav tako ne uspe, Alice pa lahko tudi pozneje še vedno bere. Odstranite
`entry.principal != principal` preverjanje v `ContextStore.read` in ta preizkus
odpove. Ročaj označuje stanje; klicatelju nikoli ne podeljuje pooblastil.

## MRTR ni seja

Ko orodje potrebuje več neobčutljivih vhodnih podatkov, vrnite `InputRequiredResult`
in odjemalcu dovolite, da prvotno operacijo ponovi z `inputResponses`.
Ta [lekcija o protokolu](../mcp-protocol-features/README.md) ponazarja ta potek.
Če uporabite `requestState`, povežite stanje, zaščiteno pred posegi, z varnostnim subjektom,
operacijo, parametre in kratek rok veljavnosti; na strani strežnika zagotovite enkratno uporabo, kadar
operacija to zahteva. Ta primer ne potrebuje `requestState` ker njegova
izbira ciljnega občinstva vpliva samo na kratko poročilo, namenjeno samo branju.

## Vaja

Zaženite kontekstne teste, nato na seznam dovoljenih dokumentov strežnika dodajte tretji dokument.
Preverite, ali neznano ime, niz za prehajanje po imenikih, napačen lastnik, potekel ročaj,
in zaprt ročaj ne uspejo. Pojasnite, kje bi avtentikacija posredovala identiteto pri
oddaljeni uvedbi.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Zgodovina: kako je Roots deloval nekoč

> [!NOTE]
> Pred `2026-07-28`je lahko strežnik poslal nenaročeno `roots/list` zahtevo
> da bi izvedel, katere imenike je odjemalec izpostavil. Roots je zastarel v
> `2026-07-28` in ga je mogoče odstraniti 2027-07-28 ali pozneje; ta
> datum ni obljuba, da bo odstranjen. Strežnik, ki še vedno potrebuje Roots za
> združljivost, zanje zaprosi v rezultatu MRTR `input_required` in ne kot
> zahtevi, ki jo sproži strežnik. Roots nikoli niso bili meja za nadzor dostopa: odjemalec
> jih ne uveljavlja, zato strežnik še vedno odobri vsako pot.
> Naučite se uporabljati izrecne argumente, URI-je virov in ročaje, ki jih ustvari strežnik, namesto tega,
> kot kaže ta lekcija.

## Preveri in povzemi

Ali posedovanje ročaja dokazuje, da je klicatelj pooblaščen za branje dokumenta? Ne. Ta
strežnik mora pri vsakem branju preveriti klicatelja in rok veljavnosti. Ta lokalni primer poveže
ročaje z uporabnikom operacijskega sistema; storitev v skupni rabi potrebuje avtenticiranega varnostnega subjekta in
ustrezno skupno shrambo.

## Reference

- [Zastarele funkcionalnosti in njihove zamenjave](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Življenjski cikel brez stanja](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Zahteve z večkratnimi krogi izmenjave](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Kaj sledi

**Prejšnje:** [večmodalna vsebina](../mcp-multi-modality/README.md) ·
**Naslednje:** [usmerjanje](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->