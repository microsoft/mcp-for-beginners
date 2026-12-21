# Usmerjanje zahtev orodij MCP

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Uporabite Python **3.13.17** in `mcp` **2.3.0** iz zahtev
[modula](../../../../05-AdvancedTopics/requirements.txt).

**5. stopnja · Napredno · Ocenjeno 60–120 minut**, brez priprave okolja, prenosov
in zagotavljanja virov v oblaku. Dokončajte [Modul 09](../../09-CaseStudy/README.md)
ter pripravite [lokalno testno okolje](../README.md#run-and-validate).
Usmerjanje izbere cilj, ki obdela zahtevo.
Nadzor pretoka upočasni ali zavrne novo delo, ko storitev doseže svojo zmogljivost.
Idempotentno operacijo je mogoče ponoviti, ne da bi povzročila dodaten učinek.

## Cilji učenja

- Izvedite usmerjanje na podlagi vsebine do znanih storitev.
- Razlikujte med usmerjanjem na ravni aplikacije in usmerjanjem po metodi HTTP/po imenu.
- Načrtujte uravnoteževanje obremenitve z roki, preverjanji stanja in nadzorom pretoka.
- Pred izbiro zalednega sistema uporabite avtorizacijo.

## Zaženite primer

Napredni [strežnik](../../../../05-AdvancedTopics/samples/advanced_server.py) izpostavi
`route_query` orodje prek uradnega SDK-ja MCP. Njegova naštevna vrednost za temo izbere
eno od dveh znanih zalednih storitev, `weather` ali `security`, ter vrne tako besedilo kot
identifikator vira. Nepodprti cilji ne prestanejo preverjanja sheme.

Iz `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Odjemalec izpiše odkrivanje protokola in dokumente iz testnih podatkov; ne
pokliče `route_query`. Test to orodje pokliče z `security` in preveri, ali je
rezultatov `source` enak `security`; preveri tudi, ali je poljuben URL
zavrnjena. Pričakujte povzetek uspešno opravljenih/neuspešnih testov pytest. Če `mcp` ni mogoče uvoziti,
aktivirajte okolje, pripravljeno v [nastavitvah modula](../README.md#run-and-validate).

Most [Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
prikazuje model, ki izbere to orodje, z izrecnim seznamom dovoljenih orodij in odobritvijo
preden gostitelj izvede klic. Model ne more podati poljubnega
ciljnega URL-ja ali spremeniti, katera orodja so dovoljena.

## Plasti usmerjanja

| Plast | Odgovornost |
| --- | --- |
| Prenos HTTP MCP | Ujemanje `Mcp-Method`/`Mcp-Name` z operacijo |
| Pravilnik aplikacije | Preverjanje identitete, dovoljenj, vhodnih podatkov in ciljev |
| Usmerjevalnik vsebine | Izbira ustreznega zalednega sistema za zahtevano temo |
| Uravnoteževalnik obremenitve | Izbira zdrave replike znotraj avtoriziranega zalednega sistema |
| Odjemalec ponudnika | Omejevanje zahtev; uporaba poverilnic, specifičnih za storitev |

Glave za usmerjanje niso dokaz identitete. Glav, ki jih ustvari model, ne uporabljajte
za obid pravilnika. Tema ali ime dokumenta izbere kontekst, ne pa privilegijev.

## Varno razširite odločanje

Pred uvedbo klasifikatorja, ki temelji na modelu, uporabite izrecna pravila usmerjanja.
Napake, zakasnitev in stroške klasifikatorja primerjajte z označenimi poizvedbami. Če
klasifikator ne more zanesljivo izbrati, vrnite izrecno sporočilo, da zahteva ni podprta,
ali zaprosite za pojasnilo prek
[zahteve z več izmenjavami (MRTR)](../mcp-protocol-features/README.md). Pri
MRTR strežnik zaprosi za vhodne podatke, odjemalec pa zahtevo ponovi z odgovorom.
Občutljivih podatkov ne pošiljajte tiho drugemu ponudniku.

Znotraj avtoriziranega zalednega sistema pri uravnoteževanju uporabite izmerjeno dolžino čakalne vrste, zakasnitev in stanje.
Omejite sočasnost in število ponovnih poskusov; za priklic orodja z zunanjimi
stranskimi učinki je pred preklopom potrebno zagotavljanje idempotentnosti. Odklopniki morajo sporočiti
nedosegljivo storitev, ne pa vrniti izmišljenih rezultatov.

MCP ne zagotavlja več seje protokola za ohranjanje pripadnosti. Zahtevano
stanje med klici shranite v avtoriziranem skupnem zalednem sistemu in posredujte
[ročico, ki jo ustvari strežnik](../mcp-root-contexts/README.md). Odkrivanje in katalogi
orodij se ne smejo razlikovati glede na povezavo.

## Preizkusite

Dodajte tretjo temo na seznam dovoljenih, nato preizkusite njeno pot usmerjanja in zavrnitev
poljubnega URL-ja. Načrtujte zaledni sistem z dvema replikama in določite njegov rok,
omejitev sočasnosti, pravilnik preverjanja stanja in pravila ponovnih poskusov. Lokalni primer ne
meri obremenitve in ne preizkuša porazdeljenega preklopa; pred zanašanjem nanju to preizkusite v svoji
postavitvi.

## Preverjanje in povzetek

Ali lahko model v tem primeru izbere poljuben URL zalednega sistema? Ne. Orodje
sprejema samo temi `weather` in `security` . Usmerjanje izbere cilj po preverjanju pravilnika; sama izbira poti usmerjanja ni avtorizacija.
Z izbiro poti usmerjanja se po preverjanju pravilnika določi cilj; sama izbira poti usmerjanja ni avtorizacija.

## Kaj sledi

**Prejšnje:** [izrecni kontekst](../mcp-root-contexts/README.md) ·
**Naslednje:** [neposredno poklicati model](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->