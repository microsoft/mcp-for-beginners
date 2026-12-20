# Vježba 2: Povežite agenta preglednika sa suvremenim alatima MCP-a

Izradite agenta za automatizaciju preglednika koji otkriva alate, navigira stranicom pomoću
Playwrighta i po želji šalje rezultate alata modelu Microsoft Foundry.
Ova je lekcija namijenjena [Specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Razina:** Srednja. **Trajanje:** 45–90 minuta, ne uključujući postavljanje, preuzimanja
i dodjelu resursa u oblaku.

## Ciljevi učenja

- Razlikovati domaćina agenta, klijenta MCP-a, poslužitelj i API pružatelja modela.
- Otkrivati mogućnosti poslužitelja bez zastarjelog rukovanja inicijalizacijom.
- Navigirati stranicom i izdvojiti vidljivi sadržaj pomoću pravog preglednika bez sučelja.
- Pretvoriti tipizirane sheme alata MCP-a i rezultate u poruke za pružatelja modela.
- Ograničiti dozvole, troškove i petlje pozivanja alata.

## Preduvjeti

Dovršite [Vježbu 1](../lab1/README.md), a zatim instalirajte CPython **3.13.17**.
Uzorak fiksira verzije MCP SDK-a **2.3.0**, Playwrighta **1.65.2**, OpenAI SDK-a **3.59.0**,
i neobaveznog debugpyja **1.8.22**. Naredbe za instalaciju, oba prijenosna protokola i testovi
nalaze se u [izvršivom uzorku](code/README.md).

## Kako funkcionira alat preglednika

Poslužitelj [preglednika](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) koristi Python SDK i omata
Playwrightov API za Chromium. Playwright upravlja preglednikom iz Pythona. Jedini
alat poslužitelja, `inspect_lesson_page`, učitava priloženu stranicu
putem presretanja zahtjeva u Playwrightu; svi ostali zahtjevi preglednika
se prekidaju. Nisu potrebni račun, struganje web-mjesta, prijenos datoteka ni izmjene
stvarnog web-mjesta. Ovo je namjerno ograničen prilagodnik preglednika, a ne zamjena
za svaki alat u vanjskom projektu Playwright MCP.

## Pokrenite i pregledajte agenta

1. Slijedite [upute za postavljanje uzorka](code/README.md#install-and-run) i pokrenite `agent.py`
   bez `--model`.
2. Pronađite `MCP 2026-07-28` i `"resultType": "complete"` u izlazu.
   Strukturirani rezultat sadrži naslov `MCP browser lesson` i tri
   naslova: `Browser automation with MCP`, `Discover`, i `Inspect`.
3. Usporedite vraćeni tekst s datotekom [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Promijenite
   tekst u lokalnoj kopiji, ponovno pokrenite agenta i pogledajte kako se izlaz promijenio.
   Nakon toga vratite izvorni tekst.

Otvorite [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). Veza fiksira
`mode="2026-07-28"` i šalje `client.session.send_discover("2026-07-28")`
izričito, a zatim provjerava i prihvaća odgovor. Predmemorirani ili sintetički
rezultat otkrivanja nije dovoljan dokaz odgovora poslužitelja.
SDK označava svaki zahtjev verzijom protokola i mogućnostima klijenta;
nema rukovanja inicijalizacijom ni implicitne sesije protokola.

Integracija modela navodi alate, prosljeđuje svaki `input_schema` pružatelju,
bilježi ID-jeve poziva alata asistenta, poziva odabrani alat, a zatim vraća
potpuni strukturirani rezultat u odgovarajućoj poruci alata. Nepoznati alati i
neispravni argumenti eksplicitno uzrokuju pogrešku. Petlja je ograničena na osam krugova modela.

## Povežite model ili vizualnog domaćina

Neobavezni [put modela](code/README.md#optional-microsoft-foundry-inference)
koristi Azure OpenAI u usluzi Microsoft Foundry Models putem `/openai/v1/` API-ja. Unesite svoj
naziv implementacije putem `AZURE_OPENAI_DEPLOYMENT`. Pokretanje uz `--model`
uključuje troškove izvođenja modela; zadano pokretanje ih ne uključuje.

Za vizualnog domaćina na računalu pokrenite `browser_server.py http` i dodajte prilagođeni
poslužitelj Streamable HTTP na adresi `http://127.0.0.1:3001/mcp`. Upotrijebite
[Inspector 2.18.0](../inspector/README.md) ili verziju Toolkita koja podržava
trenutačni protokol. Nemojte odabrati svaki alat iz vanjskog kataloga samo
da biste uspostavili vezu. Provjerite otkrivanje i omogućite samo alat potreban
za ovu vježbu.

Ako domaćin i dalje šalje `initialize`, time ne dokazuje da koristi trenutačni put
protokola iz ove vježbe. Upotrijebite fiksirani Python klijent umjesto neprimjetnog vraćanja na stariju verziju.
Agenti u udaljenom okruženju Foundry ne mogu pristupiti ovoj povratnoj krajnjoj točki.

## Testirajte i razmislite

U direktoriju modula upotrijebite [potpunu naredbu za testiranje](../README.md#install-and-test-the-complete-module).
Test preglednika pokreće pravi Chromium s priloženim testnim sadržajem; testovi pružatelja
upotrebljavaju stvarni OpenAI SDK s tipiziranim HTTP odgovorima i stvarnim usmjeravanjem MCP alata.
Ne koriste se vjerodajnice za oblak.

Objasnite koja granica sprječava da sadržaj stranice postane uputa,
zašto ovaj alat nema proizvoljan parametar URL-a i po čemu se
`resultType`/`structuredContent` polja razlikuju od poruka chata pružatelja.

**Provjera:** Model prima tekst stranice kao nepouzdane podatke alata, dok
poslužitelj ograničava navigaciju na priloženu stranicu. Rezultat MCP-a opisuje
poziv alata; poruke pružatelja prenose razgovor i odgovor alata.
Upute modelu same po sebi nisu granica provedbe.

Ako Chromium nedostaje, ponovno pokrenite naredbu za instalaciju preglednika u okruženju
uzorka. U slučaju problema s vezom ili pružateljem pogledajte
[upute za otklanjanje poteškoća u uzorku](code/README.md#troubleshooting).

Otkrili ste poslužitelj i pregledali ograničenu stranicu. Vratite se na
prethodnu lekciju: [Vježbu 1](../lab1/README.md), ili nastavite na
[Vježbu 3: Izradite i otklanjajte pogreške na poslužitelju vremenske prognoze](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->