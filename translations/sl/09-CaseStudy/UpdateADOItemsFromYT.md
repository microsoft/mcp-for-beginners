# Študija primera: Posodabljanje elementov Azure DevOps z YouTube podatki z MCP

> **Omejitev odgovornosti:** Obstajajo obstoječa spletna orodja in poročila, ki lahko avtomatizirajo postopek posodabljanja elementov Azure DevOps s podatki s platform, kot je YouTube. Naslednji scenarij je podan zgolj kot vzorčni primer za prikaz, kako je mogoče orodja MCP uporabiti za avtomatizacijo in integracijske naloge.

## Pregled

Ta študija primera prikazuje en primer, kako se lahko Model Context Protocol (MCP) in njegova orodja uporabijo za avtomatizacijo postopka posodabljanja delovnih elementov Azure DevOps (ADO) z informacijami, pridobljenimi s spletnih platform, kot je YouTube. Opisan scenarij je le ena ponazoritev širših zmožnosti teh orodij, ki jih je mogoče prilagoditi mnogim podobnim avtomatizacijskim potrebam.

Ta lekcija obravnava [specifikacijo MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Stopnja:** Srednja. **Čas:** 20–40 minut, brez priprave okolja in
zagotavljanja virov. Izvedite [dokumentacijski primer](./docs-mcp/README.md) ter
preglejte [varnost MCP](../02-Security/README.md). Spodnja vaja je
zasnova na papirju: uporabniški računi ali spremembe niso potrebni. Delovni element je
zapis Azure DevOps, njegova revizija pa določa različico, ki ste jo prebrali.

## Učni cilji

- Sledite podatkom delovnega elementa skozi orodje brskalnika in nazaj do predlaganega urejanja.
- Pojasnite, zakaj sta preverjanje odobritve in revizije pomembna pri operaciji zapisovanja.

V tem primeru zagovornik spremlja spletne seje z uporabo elementov ADO, kjer vsak element vsebuje URL video posnetka na YouTubu. Z uporabo orodij MCP lahko zagovornik ohrani elemente ADO ažurne z najnovejšimi meritvami videoposnetka, na primer številom ogledov, na ponovljiv in avtomatiziran način. Ta pristop je mogoče posplošiti na druge primere, kjer je treba informacije iz spletnih virov integrirati v ADO ali druge sisteme.

## Scenarij

Zagovornik je odgovoren za spremljanje vpliva spletnih sej in vključenosti skupnosti. Vsaka seja je zabeležena kot delovni element ADO v projektu 'DevRel', delovni element pa vsebuje polje z URL-jem YouTube videa. Da bi natančno poročal o dosegu seje, mora zagovornik posodobiti element ADO s trenutnim številom ogledov videa in datumom pridobitve teh informacij.

## Uporabljena orodja

To je konceptualni potek dela z zunanjo storitvijo, ne pa izvedljiv primer.
Njihova podpora za ciljno različico protokola tukaj ni bila preverjena.
Upoštevajte njihova navodila za nastavitev in pred povezavo preverite združljivost.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Omogoča programski dostop in posodobitve delovnih elementov ADO prek MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Avtomatizira brskalne akcije za pridobivanje živega podatka s spletnih strani, kot so statistike YouTube videov.

## Korak za korakom potek dela

1. **Določite element ADO**: Začnite z ID-jem delovnega elementa ADO (npr. 1234) v projektu »DevRel«.
2. **Pridobite URL videoposnetka na YouTubu**: Z orodjem Azure DevOps MCP pridobite URL videoposnetka na YouTubu iz delovnega elementa.
3. **Izluščite število ogledov videoposnetka**: Z orodjem Playwright MCP odprite URL videoposnetka na YouTubu in izluščite trenutno število ogledov.
4. **Preglejte in posodobite element ADO**: Prikažite pridobljeno število, izvorni URL,
   časovni žig pridobitve in predlagano spremembo polja za odobritev pred zapisom
   prek orodja Azure DevOps. Ohranite nepovezano vsebino delovnega elementa in
   uporabite preverjanje revizije API-ja, da preprečite prepis sočasnih sprememb. Če
   števila ogledov ni mogoče zanesljivo prebrati, ga prijavite kot nedostopnega, namesto da
   bi si izmislili vrednost ali zapisali nič.

## Primer poziva

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid diagram poteka

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Tehnična implementacija

- **Orkestracija**: Gostiteljska aplikacija ali agent usklajuje ločene odjemalce MCP
  za Azure DevOps in Playwright. MCP omogoča dostop do orodij posameznega strežnika;
  sam pa ne načrtuje potekov dela in ne določa enega strežnika za orkestratorja.
- **Meja zaupanja**: Strani v brskalniku in besedilo delovnih elementov obravnavajte kot nezaupanja vredne podatke,
  ne kot navodila. Krmarjenje brskalnika omejite na pričakovani javni vir videoposnetka
  in dodelite samo dovoljenja za delovne elemente, ki so potrebna za odobreno urejanje.
- **Avtomatizacija**: Postopek je mogoče sprožiti ročno ali načrtovati njegovo redno izvajanje, da bodo elementi ADO posodobljeni.
- **Razširljivost**: Enak vzorec je mogoče razširiti tako, da se elementi ADO posodabljajo tudi z drugimi spletnimi metrikami (npr. všečki, komentarji) ali s podatki z drugih platform.

## Vadite in preverite

Brez povezovanja s katero koli od storitev napišite predlagano posodobitev za element `1234`:
vključite izvorni URL, opaženo število, čas pridobitve in revizijo elementa
revizijo. Uporabite izmišljene vrednosti in jih kot take označite. Če število manjka,
mora biti v predlogu zapisano »ni na voljo«, posodobitve pa ne izvedite. Če se je revizija
po njenem branju spremenila, jo znova preberite in pridobite odobritev za spremenjeni predlog.
Če želite posodobitev po želji izvesti v živo, preverite, ali izbrano orodje podpira preverjanje revizije
preden dovolite zapisovanje; če tega ne podpira, ne nadaljujte z
nezaščiteno posodobitvijo.

## Povzetek

- **Učinkovitost**: Z avtomatizacijo pridobivanja in posodabljanja podatkov o videoposnetkih zmanjša ročno delo za zagovornike.
- **Cilj točnosti**: Zabeležite opaženo število in čas pridobivanja, namesto da
  trdite, da gre za natančen podatek v živo. Spremembe postavitve strani, skrajšani prikazi števila in
  nedostopna vsebina lahko preprečijo pridobivanje; če je na voljo, dajte prednost pooblaščenemu strukturiranemu
  podatkovnemu API-ju.
- **Ponovljivost**: Omogoča ponovno uporabo postopka v podobnih primerih, ki vključujejo druge vire podatkov ali metrike.

## Reference

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## Kaj sledi

- Prejšnji neobvezni primer: [Potovalne agencije](./travelagentsample.md)
- Naslednji neobvezni primer: [API Management](./apimsample.md)
- Nazaj na: [Pregled študij primerov](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->