# Laboratorijska vaja 2: Povežite brskalniškega agenta s sodobnimi orodji MCP

Ustvarite agenta za avtomatizacijo brskalnika, ki odkrije orodja in krmari po strani z
Playwrightom ter po želji pošlje rezultate orodij modelu Microsoft Foundry.
Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Stopnja:** Srednja. **Čas:** 45–90 minut, brez časa za nastavitev, prenose
in zagotavljanje virov v oblaku.

## Cilji učenja

- Razlikujte med gostiteljem agenta, odjemalcem MCP, strežnikom in API-jem ponudnika modela.
- Odkrijte zmogljivosti strežnika brez zastarelega rokovanja za inicializacijo.
- Krmarite po strani in pridobite vidno vsebino z resničnim brskalnikom brez grafičnega vmesnika.
- Pretvorite tipizirane sheme orodij MCP in rezultate v sporočila za ponudnika modela.
- Omejite dovoljenja, stroške in zanke klicev orodij.

## Predpogoji

Dokončajte [Laboratorijsko vajo 1](../lab1/README.md), nato namestite CPython **3.13.17**.
Vzorčna koda uporablja različico MCP SDK **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
in izbirni debugpy **1.8.22**. Ukazi za namestitev, oba transporta in preizkusi
so na voljo v [izvedljivem vzorcu](code/README.md).

## Delovanje brskalniškega orodja

Brskalniški [strežnik](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) uporablja Python SDK in ovija
Chromiumov API Playwright. Playwright upravlja brskalnik iz Pythona. Edino
orodje strežnika, `inspect_lesson_page`, naloži priloženo stran
s prestrezanjem zahtev Playwright; vse druge zahteve brskalnika so
preklicane. Ne potrebujete računa, strganja spletnih mest, nalaganja datotek ali spreminjanja
dejanskih spletnih mest. To je namerno omejen brskalniški vmesnik, ne pa nadomestilo
za vsa orodja v zunanjem projektu Playwright MCP.

## Zaženite in preglejte agenta

1. Upoštevajte navodila za [nastavitev vzorca](code/README.md#install-and-run) in zaženite `agent.py`
   brez `--model`.
2. V izhodu poiščite `MCP 2026-07-28` in `"resultType": "complete"` .
   Strukturirani rezultat ima naslov `MCP browser lesson` in tri
   naslove: `Browser automation with MCP`, `Discover`, ter `Inspect`.
3. Primerjajte vrnjeno besedilo z datoteko [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Spremenite
   besedilo v svoji lokalni kopiji, znova zaženite agenta in opazujte, kako se izhod spremeni.
   Nato obnovite izvirno besedilo.

Odprite [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Povezava določi različico
`mode="2026-07-28"` in pošlje `client.session.send_discover("2026-07-28")`
izrecno, nato pa preveri in uporabi odgovor. Predpomnjen ali sintetičen rezultat odkrivanja ni zadosten dokaz o odgovoru strežnika.
SDK vsako zahtevo opremi z različico protokola in zmožnostmi odjemalca;
ni rokovanja za inicializacijo niti implicitne seje protokola.
Integracija modela navede orodja, vsako posreduje ponudniku,

beleži ID-je klicev orodij pomočnika, pokliče izbrano orodje in nato vrne `input_schema` celoten strukturirani rezultat v ustreznem sporočilu orodja. Neznana orodja in
nepravilni argumenti povzročijo izrecno napako. Zanko omejuje osem krogov modela.
Povežite model ali vizualnega gostitelja
Izbirna pot modela

## uporablja Azure OpenAI v API-ju Microsoft Foundry Models. Navedite ime

svoje [izbirne poti modela](code/README.md#optional-microsoft-foundry-inference)
uporablja Azure OpenAI v API-ju Microsoft Foundry Models. Navedite `/openai/v1/` svoje
ime lastne uvedbe prek `AZURE_OPENAI_DEPLOYMENT`. Zagon z `--model`
omogoči stroške izvajanja modela; privzeti zagon jih ne povzroči.

Za namiznega vizualnega gostitelja zaženite `browser_server.py http` in dodajte strežnik po meri
Streamable HTTP na naslovu `http://127.0.0.1:3001/mcp`. Uporabite
[Inspector 2.18.0](../inspector/README.md) ali različico orodja Toolkit, ki podpira
trenutni protokol. Ne izberite vseh orodij iz zunanjega kataloga samo zato,
da bi vzpostavili povezavo. Preverite odkrivanje in omogočite samo orodje, potrebno
za to vajo.

Če gostitelj še vedno pošilja `initialize`, s tem ne dokazuje, da uporablja trenutno pot protokola iz te laboratorijske vaje.
Uporabite pripeti odjemalec Python, namesto da bi različico potiho znižali.
Oddaljeni agenti, gostovani v Foundryju, ne morejo dostopati do te povratne zanke.

## Preizkusite in razmislite

V imeniku modula uporabite [celoten ukaz za preizkus](../README.md#install-and-test-the-complete-module).
Preizkus brskalnika zažene pravi Chromium z vključeno preizkusno stranjo; preizkusi ponudnika
uporabljajo dejanski OpenAI SDK s tipiziranimi odzivi HTTP in resničnim usmerjanjem orodij MCP.
Poverilnice za oblak se ne uporabijo.

Pojasnite, katera meja preprečuje, da bi vsebina strani postala navodilo,
zakaj to orodje nima poljubnega parametra URL in kako se
`resultType`/`structuredContent` polja razlikujejo od sporočil za klepet pri ponudniku.

**Preverite:** Model prejme besedilo strani kot nezaupanja vredne podatke orodja, medtem ko
strežnik omeji krmarjenje na priloženo stran. Rezultat MCP opisuje
klic orodja; sporočila ponudniku prenašajo pogovor in odgovor orodja.
Sama navodila modelu ne zagotavljajo uveljavljanja omejitev.

Če Chromium manjka, znova zaženite ukaz za namestitev brskalnika v vzorčnem
okolju. Za napake povezave ali ponudnika glejte
[navodila za odpravljanje težav v vzorcu](code/README.md#troubleshooting).

Odkrili ste strežnik in pregledali omejeno stran. Vrnite se na
prejšnjo lekcijo: [Laboratorijska vaja 1](../lab1/README.md), ali nadaljujte na
[Laboratorijska vaja 3: Izdelajte in razhroščujte vremenski strežnik](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->