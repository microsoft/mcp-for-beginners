# Opazujte gostovano končno točko, ne da bi predpostavljali njeno različico

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lokalni laboratorij za migracijo dokazuje julijsko vedenje tečaja. Gostovana storitev je
ločeno opazovanje, ne jamstvo. Ti datirani zajemi prikazujejo javno
[končno točko MCP Microsoft Learn](https://github.com/MicrosoftDocs/mcp) ki odgovarja
odjemalca SDK. Nobeno orodje ni bilo klicano, poverilnice niso bile posredovane in noben plačljiv
vir ni bil uporabljen.

## Opaženo 5. decembra 2026

Odjemalec: Python 3.13.14, `mcp==2.3.0`, Windows. Končna točka:
`https://learn.microsoft.com/api/mcp`.

| Začetek UTC | Način in dokazi | Rezultat | Kaj to dokazuje |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Sodoben obvezni način](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), ena `server/discover` zahteva z julijsko `_meta` | HTTP 200 z vsebino JSON-RPC `-32601`: `Method 'server/discover' is not available.` Odjemalec se konča z izhodno kodo 1 in ne pošlje nobenega `initialize`. | Ta preizkus ni dokazal podpore za julijsko različico. Uspeh HTTP sam po sebi ne pomeni uspeha RPC. Sama napaka ne določa starejše različice. |
| 01:47:56.823829 | [Izrecni starejši način](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), ločena povezava z `initialize`, `notifications/initialized`, in `tools/list` | Pri rokovanju je bila zahtevana različica 2025-11-25, strežnik pa je izbral **2025-06-18**. Na edini strani kataloga je bilo navedenih `microsoft_docs_search`, `microsoft_code_sample_search`, in `microsoft_docs_fetch`, brez naslednjega kazalca. | Zajeta povezava je uporabila različico 2025-06-18. Seznam orodij ne dokazuje njihovega izvajanja, julijskega vedenja, dostave naročniških obvestil ali podpore razširitvam. |

Sodobni neuspeh je pričakovan primer nepodpore za to datirano opazovanje,
ne pa dovoljenje za tiho znižanje različice. Spodnji drugi ukaz je ločena,
izrecna izbira združljivosti. Napaka HTTP 401 ali 403 je napaka pooblastitve,
ne dokaz starejšega protokola; opazovalnik namesto beleženja
uspešnega opazovanja s starejšo različico sproži izjemo.

To so dekodirani okviri JSON-RPC in opažanja statusov HTTP, ne
zajem paketov. `event` zapisi so opombe zapisovalnika. SDK s starejšo različico je poskusil tudi svoje
vzdrževalne zahteve transporta; dva zapisa statusa HTTP 405 nimata metode RPC in
ne določata različice protokola. Nobena sled ne beleži poverilnic HTTP,
piškotkov ali identifikatorjev sej.
Navodila strežnika in opisi orodij v zajemu so nezaupanja vredni podatki,
ne pa navodila bralcu ali dovoljenje za klicanje orodij.

## Namerno ponovite

Običajni laboratorij in CI ostajata brez povezave. Po
[nastavitvi Pythona](../solution/python/README.md#prerequisites-and-setup), zaženite iz
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Pri zgornjem opazovanju pričakujte izhodno kodo **1**, `Wire evidence: unproven`,
in napako pri odkrivanju. Ne poskušajte samodejno znova v starejšem načinu. Če želite namerno izvesti neodvisno opazovanje s starejšo različico:
namerno:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Pričakujte izhodno kodo **0** in
`Wire evidence: legacy (initialize negotiated 2025-06-18)` za zajeto
različico storitve. Prihodnji odgovori se lahko razlikujejo. Oba ukaza imata skupno časovno omejitev 45 sekund ter shranita časovne žige UTC, različice odjemalca in okvire. Opazovalnik
ima fiksno javno končno točko, nima možnosti za poverilnice in nima
poti. `tools/call` poti.
Brez `--live`se ne poveže in ne zapiše opazovanja.

Pri ponovnem preverjanju shranite novo datoteko z datumom; zgodovinskih zajemov ne prepisujte, da bi test uspel. Spremenjeni rezultat razvrstite na podlagi dokazov iz komunikacije.
na žici.

## Preverjanje brez povezave

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` uporablja povratne vrstnike za preverjanje zavrnitve, izrecnega seznama v starejšem načinu
orodij, napak pri pooblastitvi in izrecne privolitve za sprotno preverjanje. Bere tudi potrjene
zajeme in dokazuje, da **noben** ne izpolnjuje `require_modern`tega pogoja.
Ti preizkusi se izvajajo
v vzorčnem CI brez zahtevka do Microsoft Learn. Ščitijo pravilno razlago datiranih dokazov, ne pa trajne razpoložljivosti storitve v živo.

## Omejitve

- Dva gostovana primera Foundry Toolbox ostajata **NEPREVERJENA**: Noben projektni
  endpoint ali resnična poverilnica ni bil uporabljen. Glejte [lekcijo 3.16](../../16-foundry-toolbox/README.md)
  in [napredno lekcijo Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- To je odjemalec Python proti enemu javnemu oddaljenemu strežniku, ne Inspector,
  VS Code, brskalnik, overjeni najemnik ali certificiranje med gostitelji.
- Oglaševanje `listChanged` ni dokaz, da je bilo obvestilo dostavljeno.
  Opravila, aplikacije, pooblastitev in izvajanje orodij niso bili preizkušeni na oddaljenem sistemu.
- Opazovanje z dne [3. decembra](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  se ohrani kot zgodovina; ti zajemi dodajajo ponovljive dokaze, ne da bi
  spremenili juljski cilj tečaja.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->