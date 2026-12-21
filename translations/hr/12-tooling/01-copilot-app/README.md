# Korištenje MCP poslužitelja u aplikaciji GitHub Copilot

Ova je lekcija usmjerena na [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Prethodno:** [Pregled modula 12](../README.md)

**Razina:** Srednja. **Vrijeme:** 45–90 minuta, ne uključujući instalaciju,
preuzimanje ovisnosti i dodjelu resursa u oblaku.

Povežite poslužitelj dokumentacije i lokalni kalkulator s
[aplikacijom GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplikacija je **domaćin**: njezin MCP klijent povezuje se sa svakim poslužiteljem i odabrane
alate čini dostupnima agentu. Jedan **alat** je operacija koju poslužitelj nudi, primjerice
zbrajanje dvaju brojeva. Sam upit ne dokazuje da je alat pokrenut; provjerite
poziv alata i njegov rezultat.

Vježbe koriste dva načina komunikacije, koja se nazivaju **transporti**. HTTP se povezuje
s mrežnom krajnjom točkom ili URL-om. Uz **stdio**, aplikacija pokreće lokalni poslužiteljski
proces i razmjenjuje poruke putem svojeg standardnog ulaza i izlaza.

## Ciljevi učenja

- Pronađite MCP poslužitelje u aplikaciji i upravljajte njima.
- Povežite hostani poslužitelj dokumentacije i provjerite rezultate njegovih alata.
- Registrirajte lokalni poslužitelj stdio s izvršnom datotekom i argumentima.
- Razlikujte postavke prijenosa, autentifikaciju i kompatibilnost protokola.

## Prije nego što počnete

Potrebni su vam [aplikacija GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
prijavljeni račun s dopuštenjem za njezino korištenje i dopuštenjem za dodavanje MCP poslužitelja.
Za vježbu Microsoft Learn potreban je pristup internetu. Vježba s kalkulatorom
zahtijeva lokalnu sesiju, klon ovog repozitorija i CPython 3.13.17.
Resursi u oblaku i API ključevi nisu potrebni.

Za lokalnu vježbu stvorite virtualno okruženje i instalirajte
[ovisnosti primjera kalkulatora](../../03-GettingStarted/samples/python/README.md).
Aplikacija možda neće naslijediti aktivirano okruženje terminala ili radni
direktorij, stoga zabilježite apsolutne putanje do izvršne datoteke Python i do
`mcp_calculator_server.py`.

Koraci slijede [upute za prilagodbu aplikacije](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Snimke zaslona prikazuju stariji izgled. Trenutačno sučelje aplikacije i njezina povezanost
s tim poslužiteljima ovdje nisu testirani, pa se nazivi i upiti mogu razlikovati.
Ako vas blokira organizacijska pravila, obratite se administratoru.

## Korak 1: Pronađite MCP kontrole

1. U bočnoj traci aplikacije odaberite **Prilagodi**, zatim **MCP**.
2. Pregledajte dostupne poslužitelje ili odaberite mogućnost dodavanja prilagođenog poslužitelja.
3. Za upravljanje već instaliranim poslužiteljem otvorite **Instalirano**.

MCP poslužitelji konfigurirani na razini repozitorija i putem CLI-ja također su dostupni aplikaciji,
prema službenim uputama. Prije nego što je promijenite, provjerite opseg konfiguracije:
osobna instalacija i poslužitelj definiran u repozitoriju nisu ista
postavka. Nemojte kopirati postavke VS Codea u aplikaciju niti pretpostavljati da svaki klijent
upotrebljava istu shemu konfiguracije.

Provjerite izdavača poslužitelja, izvor, zatraženi pristup i naredbu za pokretanje
prije instalacije. Lokalni poslužitelj izvršava kod na računalu na kojem je pokrenut.
Omogućite samo alate potrebne za vježbu i pregledajte dopuštenja alata prije
nego što dopustite izvršavanje. Nemojte pretpostavljati da dodavanje poslužitelja omogućuje neograničen pristup
niti da svaka verzija aplikacije zahtijeva ponovno pokretanje; provjerite njezin status i kako je ponovno učitati prema
uputama.

## 2. korak: Povežite se s platformom Microsoft Learn

Taj [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
pretražuje službenu dokumentaciju i dohvaća članke i primjere koda. Njegova
objavljena krajnja točka koristi Streamable HTTP i ne zahtijeva provjeru autentičnosti.
Streamable HTTP može vratiti odgovor kao tok događaja. Događaji koje šalje poslužitelj
(SSE) je format koji se koristi za takav tok; stariji SSE prijenos zasebna je
mogućnost.

1. U **Prilagodi** > **MCP**, potražite Microsoft Learn. Ako je na popisu, odaberite
   ga i pregledajte upite za instalaciju. Ako nije na popisu, dodajte prilagođeni
   poslužitelj koristeći ove vrijednosti:

   | Postavka | Vrijednost |
   | --- | --- |
   | Naziv | `Microsoft Learn` |
   | Prijenos | HTTP (Streamable HTTP), a ne zastarjeli SSE prijenos |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Provjera autentičnosti | Nema; nemojte dodavati vjerodajnice |

2. Potvrdite krajnju točku i dovršite instalaciju. U odjeljku **Instalirano**, pregledajte
   status veze i sve prijavljene pogreške.
3. U razgovoru u kojem je poslužitelj dostupan pošaljite:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Pregledajte poziv alata, njegove argumente i vraćenu dokumentaciju
   poveznice. Odgovor modela bez rezultata alata nije dokaz da
   je veza funkcionirala. Ako alat nije dostupan, provjerite status poslužitelja,
   ograničenja pravila i pogreške umjesto da odgovor smatrate uspjehom.

Krajnja točka vratila je rezultate koristeći naslijeđenu `2025-03-26` reviziju.
Podrška za `2026-07-28` nije utvrđena; uspješna pretraga
ne utvrđuje koju je reviziju koristila vaša aplikacija.

Otvaranje krajnje točke u pregledniku nije MCP test. Dokumentacija Learn
napominje da pristup putem preglednika može vratiti HTTP 405. Neuspjela veza također nije
razlog za onemogućavanje provjere TLS-a ili dodavanje vjerodajnica ovoj javnoj krajnjoj točki.

## Korak 3: Povežite vlastiti stdio poslužitelj

Upotrijebite [Python kalkulator](../../03-GettingStarted/samples/python/README.md).
Izlaže `add`, `subtract`, `multiply`, kao i `divide`, a ne zahtijeva API ključ
ni bazu podataka.

1. U terminalu promijenite direktorij u `03-GettingStarted/samples/python` u svojoj kopiji,
   aktivirajte virtualno okruženje opisano u oglednom README-u i pokrenite:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Iste naredbe rade na sustavima macOS i Linux nakon aktivacije okruženja.
   Očekujte `1 passed`. Test pokreće kalkulator s Pythonovom opcijom `-u` za nebaferirani izlaz. Provjerava kalkulator putem stdio sučelja, a ne njegovu vezu
   s aplikacijom. Prije nastavka riješite sve probleme s ovisnostima ili testovima.
   s aplikacijom. Prije nastavka riješite sve probleme s ovisnostima ili testovima.
2. U odjeljku **Prilagodi** > **MCP**, dodajte prilagođeni poslužitelj sa sljedećim postavkama.
   Točni nazivi polja ovise o verziji aplikacije; na starijoj snimci zaslona u nastavku
   naziva se stdio transport **Lokalno**.

   | Postavka | Vrijednost |
   | --- | --- |
   | Naziv | `Calculator` |
   | Transport | stdio (Lokalno), a ne HTTP ili zastarjeli SSE |
   | Naredba | Apsolutna putanja do izvršne datoteke Pythona u vašem virtualnom okruženju |
   | Argumenti | `-u`, a zatim apsolutna putanja do `mcp_calculator_server.py`, kao dva argumenta |
   | Varijable okruženja | Ovaj ogledni primjer ne zahtijeva nijednu |

   Na primjer, u sustavu Windows naredba bi mogla biti
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   a argument skripte mogao bi biti
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Obje zamijenite stvarnim putanjama. Ako putanja sadrži razmake, zadržite
   izvršnu datoteku odvojeno od njezinih argumenata. Unesite `-u` prije putanje skripte,
   i zadržite putanju skripte kao jedan argument, u skladu s pravilima obrasca za unos
   argumenata. Time zasebno konfigurirate proces poslužitelja aplikacije, a ne test.

   ![Snimka zaslona starijeg obrasca za prilagođeni poslužitelj s prikazom lokalnog transporta, naredbe, argumenata i varijabli okruženja.](../../../../translated_images/hr/config-stdio.7f605ca4d41a23a1.webp)

   Zamjenske vrijednosti za datotečni poslužitelj na snimci zaslona nisu vrijednosti za ovu vježbu s kalkulatorom.
   Host pokreće stdio proces; nemojte pokretati zaseban HTTP poslužitelj niti unositi URL.
   Izvan sustava Windows odaberite izvršnu datoteku Pythona iz virtualnog okruženja za taj operacijski sustav.
   Izvršnu datoteku Pythona iz virtualnog okruženja za taj operacijski sustav.

3. Spremite konfiguraciju i provjerite status poslužitelja i izložene alate.
4. U razgovoru u kojem je poslužitelj dostupan pošaljite:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Potvrdite da je `add` poziv doista pokrenut s tim argumentima i
   vratio `8`Po želji ponovite s `divide`, koristeći `a=10` i `b=0`, kako biste
   provjerili pogrešku alata, umjesto da je protumačite kao valjan rezultat.

Za stdio, stdout prenosi MCP poruke. Dijagnostičke poruke poslužitelja trebaju ići na stderr
umjesto toga. Proces koji čeka MCP ulaz u terminalu ne dokazuje ni neuspjeh ni
uspjeh; upotrijebite MCP klijent za provjeru otkrivanja, popisivanja i pozivanja.

Veza aplikacije s kalkulatorom i način prikaza pogrešaka ovdje nisu bili
testirani. Samostalni test ne utvrđuje koju će verziju vaša
instalirana aplikacija koristiti.

## Korak 4: Konfigurirajte autentifikaciju i varijable okruženja

Za HTTP poslužitelj koji zahtijeva autentifikaciju slijedite upute njegova
pružatelja. Dajte prednost podržanom OAuth postupku prijave na hostu kada pružatelj
zahtijeva OAuth, protokol za dodjelu ograničenog pristupa usluzi. OAuth
ID klijenta identificira klijenta; to nije pristupni
token i samo njegovo unošenje ne dovršava autorizaciju.

Ako pružatelj izričito zahtijeva zaglavlje API ključa, unesite ga samo u
predviđenu konfiguraciju poslužitelja i provjerite kako ga računalo domaćin pohranjuje. Nemojte lijepiti
tokene u upite, snimke zaslona, izvorni kod ili dijeljenu konfiguraciju. Upotrebljavajte
HTTPS za udaljene krajnje točke; svaki razvojni HTTP preslušivač neka bude vezan uz
adresu povratne petlje na računalu na kojem je pokrenut klijent.

![Snimka zaslona starijeg obrasca HTTP poslužitelja koji prikazuje URL, zaglavlja i neobavezno polje za ID OAuth klijenta.](../../../../translated_images/hr/config-http.b30537274d2c549a.webp)

Ovaj stariji obrazac prikazuje polja specifična za transport, a ne potvrđenu podršku
za OAuth tijek svakog pružatelja usluge. Pohrana vjerodajnica, registracija za OAuth,
osvježavanje tokena i autentificirane veze ovdje nisu testirani.

Za stdio proslijedite potrebne varijable okruženja podređenom procesu, umjesto
da tajne stavljate u njegove argumente naredbe. Nemojte pretpostavljati da se proizvoljne varijable
iz interaktivne ljuske nasljeđuju. Kalkulatoru nisu potrebne tajne.
Pregledajte dopuštenja poslužitelja čak i kada nisu potrebne vjerodajnice.

## Zasebno provjerite kompatibilnost protokola

Ta [specifikacija MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
je polazište, a ne opća tvrdnja o svakom hostu i vanjskoj usluzi.

- [Upravljanje verzijama](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  svaki moderni zahtjev sadrži metapodatke protokola; nema `initialize`
  Poslužitelji implementiraju `server/discover`, što klijenti mogu upotrijebiti za
  saznavanje podržanih verzija i mogućnosti.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  zahtjevi upotrebljavaju POST, zaglavlja verzije i metode te odgovarajuće metapodatke zahtjeva.
  `tools/call` također zahtijeva `Mcp-Name`. Protokolarne sesije i stari GET SSE
  tok uklanjaju se. Odgovor na zahtjev i dalje može biti SSE tok.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  lokalni podređeni proces komunicira putem stdin i stdout. Odabir stdio
  sam po sebi ne odabire moderni protokol.

Naslijeđena **SSE** opcija prijenosa nije isto što i SSE odgovor na
zahtjev Streamable HTTP-a. Upotrijebite je samo kada se namjerno povezujete s naslijeđenom
uslugom pomoću kompatibilnog klijenta. Svaku naslijeđenu vezu zabilježite kao naslijeđenu,
a ne kao dokaz suvremene kompatibilnosti.

Samostalni test kalkulatora provjerava suvremeno otkrivanje i pozive; ne
dokazuje koju je reviziju aplikacija odabrala. Za vlastitu vezu zabilježite verziju hosta
sustava, verziju poslužitelja, prijenos, uočenu reviziju protokola, argumente alata,
i rezultat ili pogrešku. Verzije SDK-a i zeleni indikator veze nisu dokaz žične
komunikacije.

## Otklanjanje poteškoća

| Simptom | Što provjeriti |
| --- | --- |
| Microsoft Learn nije na popisu | Dodajte ga kao prilagođeni HTTP poslužitelj pomoću gornjeg URL-a; provjerite pravila svoje tvrtke ili ustanove i mrežni pristup. |
| Kalkulator se ne pokreće | Provjerite apsolutne putanje do Pythona i skripte, odabrani stdio prijenos te jesu li ovisnosti instalirane u tom Pythonovu okruženju. Ponovno pokrenite naredbu pytest. |
| Test kalkulatora istječe nakon `server/discover` | Provjerite verzije Pythona i SDK-a te ponovite test. Test pokreće poslužitelj pomoću `-u`; ako i dalje ne uspije, zabilježite pogrešku umjesto da pretpostavite da veza funkcionira. |
| Veza aplikacije s kalkulatorom istječe | Provjerite da `-u` prethodi putanji skripte u argumentima poslužitelja aplikacije. Ako veza i dalje ne funkcionira, provjerite status poslužitelja i pogrešku. |
| Alat nije dostupan u chatu | Provjerite status poslužitelja i omogućene alate u odjeljku **Instalirano**, pa pregledajte eventualni zahtjev za dopuštenje ili pogrešku. Provjerite koristi li chat okruženje u kojem je poslužitelj dostupan. |
| Odgovor ne sadrži poziv alata | Izričito zatražite navedeni alat i provjerite njegovo pozivanje. Nemojte smatrati odgovor bez upotrebe alata uspješnom vezom. |
| Dijeljenje nulom vraća pogrešku | To je očekivano: primjer odbija djelitelj jednak nuli. Za uspješan rezultat pokušajte s djeliteljem različitim od nule. |

Nemojte onemogućavati provjeru TLS-a niti dijeliti vjerodajnice kako biste zaobišli pogrešku.

## Sažetak

Naučili ste kako konfigurirati hostani HTTP poslužitelj i lokalni stdio poslužitelj,
zatim razlikovati stvarni poziv alata od neprovjerenog odgovora. Zadržite
autentifikaciju, dopuštenja za alate i kompatibilnost protokola kao zasebne provjere
pri povezivanju vlastitih usluga.

Kao završnu provjeru objasnite zašto uspješan `add` rezultat ne dokazuje da je aplikacija
upotrijebila `2026-07-28`: kompatibilna naslijeđena veza mogla bi dati isti rezultat.
Kada završite, onemogućite ili uklonite poslužitelj kalkulatora u **Prilagodi** >
**Instalirano** ako vam više nije potreban.

Vratite se na [pregled modula](../README.md#finish-the-journey) kako biste odabrali sljedeći
projekt ili podijelili ono što ste naučili.

## Dodatni resursi

- [Prilagodite aplikaciju GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referenca za konfiguraciju repozitorija aplikacije](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Upotrebljava `.github/github-app.yml` za postavke repozitorija aplikacije; nemojte pretpostaviti da je
  shema konfiguracije MCP poslužitelja.
- [MCP poslužitelj Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Komunikacijski kanali MCP zajednice](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->