# Višekružni unos korisnika

Ova je lekcija namijenjena [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Zatražite od korisnika da odabere stil bilješke bez zadržavanja izvornog zahtjeva alata
otvorenim. Poslužitelj vraća `input_required`; klijent dobiva odluku i
ponovno pokušava sa svježim ID-jem zahtjeva. Alat samo prikazuje pretpregled teksta: ne poziva
model, ne sprema datoteku niti izvršava radnju u stvarnom svijetu.

## Ciljevi učenja

- Oglašavajte mogućnost eliciranja obrasca u mogućnostima klijenta u svakom zahtjevu.
- Prepoznajte `input_required`, `inputRequests`, kao i zaštićeno `requestState`.
- Vratite stanje neizmijenjeno pomoću `inputResponses` i novog JSON-RPC ID-ja.
- Obradite prihvaćanje, odbijanje, otkazivanje, neispravne odgovore i isteklo stanje.
- Povežite nastavak s pozivateljem i argumentima, bez tvrdnje da se sprječava
  ponavljanje ili da se korisnički unos tretira kao autorizacija.
- Odbacite `resultType` koji vaš klijent ne prepoznaje, umjesto da ga tretirate
  kao dovršen.
- Prikupite tajnu pomoću eliciranja u URL-načinu rada: prikažite točno odredište, zatražite
  pristanak, nikad unaprijed ne dohvaćajte sadržaj i ponovno pokušajte izvorni zahtjev da biste saznali ishod.

## Preduvjeti

Dovršite [lekciju o klijentu](../02-client/README.md) i
[zahtjeve bez stanja](../17-stateless-core/README.md). Odaberite implementaciju:

| Jezik | Okruženje izvođenja | Prikvačeni SDK | Upute |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Python rješenje](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Modularni paketi 2.4.0; Node adapter 2.1.2 | [TypeScript rješenje](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` i integracija s ASP.NET Core 2.4.1 | [C# rješenje](solution/dotnet/README.md) |

Nisu potrebni resursi u oblaku ni vjerodajnice modela. Ovo su ciljane
verzije u repozitoriju, a ne najstarija izdanja koja podržavaju značajku; pogledajte
[tablicu minimalnih podržanih verzija](../../working/mcp-2026-07-28-migration.md#sdk-support).
Java ima samo klijent za URL-način rada; pogledajte
[vježbu za usklađivanje značajki (Java)](#parity-exercise-java). Rust ovdje nije implementiran;
njegov izostanak ne dokazuje ograničenje značajki SDK-a.

## Pokrenite razmjenu i promatrajte je

Slijedite README za svoj jezik. Klijent prema zadanim postavkama pokreće pravi STDIO poslužitelj.
Za HTTP pokrenite poslužitelj pomoću `--http`, a zatim proslijedite
`--url http://127.0.0.1:8018/mcp` klijentu.

| Faza | Stvarno ponašanje |
| --- | --- |
| Prije unosa | Klijent poziva `preview_note` s `topic: "MCP"` i metapodacima o mogućnosti eliciranja obrasca. |
| Potreban je unos | Poslužitelj dovršava taj zahtjev pomoću `resultType: "input_required"`, zahtjeva za unos `style` čija je metoda `elicitation/create`, i zaštićenog stanja nastavka. |
| Odluka korisnika | Klijent traži `brief`, `detailed`, `decline`, ili `cancel`. Neprepoznati unos ne znači odobrenje. Poslužitelj ne šalje zahtjev klijentu. |
| Ponovni pokušaj | Klijent poziva isti alat s istim argumentima, svježim JSON-RPC ID-jem, točnim `requestState`i `inputResponses.style`. Svi potrebni metapodaci šalju se ponovno. |
| Dovršetak | Poslužitelj provjerava stanje i odgovor, a zatim vraća `resultType: "complete"`. Prihvaćanje `brief` daje `brief note about MCP`; odbijanje/i otkazivanje daju rezultat pogreške bez bilješke. |

Python i TypeScript izričito prikazuju oba poziva. C# koristi rukovatelj eliciranja u svom SDK-u
i automatski ponovni pokušaj; testovi na razini žice provjeravaju novi ID,
neizmijenjeno stanje, argumente i odgovor na unos, umjesto da ih pretpostavljaju.

Zahtjev za unosom obrasca bez te mogućnosti vraća `-32021`. Python i C#
izričito provjeravaju tu mogućnost pri svakom pozivu alata. Pomoćna funkcija za eliciranje u TypeScriptu provjerava je
pri vraćanju zahtjeva za unos, uključujući ponovno traženje nakon izostanka odgovora.
Ne zahtijeva eliciranje za vraćanje već dovršenog pretpregleda. Sva tri
SDK klijenta nastavljaju oglašavati mogućnost obrasca i pri ponovnim pokušajima.

### Provjerite `resultType` prije djelovanja

Osnovni [protokol](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses)
postavlja tri pravila za rezultate:

- Rezultat **MORA** sadržavati `resultType`. Poslužitelj s revizijom 2026-07-28
  koji ga izostavi poslao je nevaljan rezultat.
- Vrijednost `resultType` koju klijent ne prepoznaje **MORA** se smatrati
  nevaljanom. Podržani skup obuhvaća osnovne vrijednosti, `complete` i
  `input_required`, kao i vrijednosti iz proširenja oglašenih putem
  mogućnosti. Ovaj klijent ne oglašava nijednu.
- Klijenti **MORAJU** tretirati izostanak `resultType` kao `complete` samo radi
  kompatibilnosti unatrag s poslužiteljima koji koriste starije revizije protokola, a koji
  ne šalju to polje.

Python SDK odbacuje rezultat alata bez `resultType` na vezi s revizijom 2026-07-28
ali prihvaća nepoznati niz poput `"mystery"`. Python
klijenti rješavaju taj nedostatak malom `known()` provjerom koja podiže pogrešku
umjesto ispisivanja rezultata. `test_result_type.py` potvrđuje oba slučaja u odnosu na
pravi poslužitelj.

## Zaštitite stanje nastavka

> [!WARNING]
> HTTP-način rada koristi javne identitete za potrebe poduke `Bearer local-alice` i
> `Bearer local-bob`. To nije autentifikacija za produkciju: drugi lokalni
> korisnik može se lažno predstavljati kao bilo koji od njih. Slušači se vežu na loopback, ograničavaju Host
> i odbacuju zaglavlja Origin preglednika. Nemojte ih izlagati ni tunelirati.

Poslužitelj određuje identitet na toj lokalnoj granici, nikad iz `clientInfo`
niti iz argumenta alata. STDIO se oslanja na granicu procesa, a `local-process`.
produkcijska okruženja zahtijevaju vjerodajnice koje se neovisno provjeravaju i autorizaciju za svaki poziv.
Implementacije

| Implementacija | Zaštita stanja |
| --- | --- |
| Python | `RequestStateSecurity` s nasumičnim ključem ograničenim na proces, istekom, povezivanjem zahtjeva u SDK-u i povratnim pozivom za povezivanje s pozivateljem. |
| TypeScript | `createRequestStateCodec` s nasumičnim ključem i istekom; potpisano povezivanje metode/s pozivateljem te zaštićene vrijednosti alata/i teme koje se provjeravaju pri ponovnom pokušaju. Token je potpisan, **a ne šifriran**. |
| C# | privremena zaštita podataka ASP.NET Core s vremenskim ograničenjem; zaštićeni pozivatelj, metoda, alat i tema provjeravaju se pri ponovnom pokušaju. Ključevi se ne zapisuju u korisnički profil. |

Stanje istječe nakon deset minuta. Testovi postavljaju `SAMPLE_STATE_TTL_SECONDS=1` na
kako bi provjerili istek bez dugog čekanja. Sve implementacije gube ključeve pri
ponovnom pokretanju. Za pravo okruženje s više instanci potrebni su sigurno dijeljeni ključevi i
dosljedna granica identiteta.

Tokeni neka klijentima budu neprozirni i nemojte u njih stavljati tajne. Cjelovitost i
istek ne čine token jednokratnim. Test namjerno ponavlja valjani
nastavak i dobiva isti bezopasni pretpregled. Promjenjivi alat trebao bi
koristiti trajnu idempotentnost vezanu uz pozivatelja ili transakcijsko trošenje noncea.
Provjera unosa i pristanak korisnika ne zamjenjuju autorizaciju.

## Provjerite ponašanje

Svaki jezik pokreće istih pet testova na stvarnom SDK poslužitelju. Oni obuhvaćaju
oba transporta, stvarne SDK klijente, deklarirane mogućnosti, prihvaćanje/odbijanje/
otkazivanje, nevaljane stilove, nedostajuće odgovore, neovlaštene izmjene, promjene/pozivatelja i teme,
istek i sigurno ponavljanje. Prosljeđujući HTTP snimač provjerava svježi ID pri ponovnom pokušaju SDK klijenta i točan odjek stanja. Testovi daju determinističke odgovore samo
klijentu pokrenutom za testiranje; u uobičajenom radu klijent čeka korisnikov odabir.
Klijent u uobičajenom radu čeka korisnikov odabir.

Upotrijebite Inspector 2.18.0 u modernom načinu rada da biste pronašli svaki poslužitelj i popisali `preview_note`.
Zabilježena provjera Inspectorom 2.17.0 obuhvaćala je **otkrivanje alata**, a ne interaktivni dovršetak MRTR-a
; za potpunu razmjenu unosa upotrijebite SDK klijent ili testove.

HTTP testovi započinju tek nakon što poslužitelj odgovori na pravi `server/discover`
zahtjev. Zajednička `readiness.py` pomoćna funkcija ponovno pokušava uz eksponencijalno čekanje do 20
sekundi, a zatim ne uspijeva uz posljednju pogrešku, pa sporo računalo ne uzrokuje
lažni neuspjeh. Poslužitelji također počinju slušati prije nego što ispišu svoj URL.

## Pitajte u pregledniku bez izlaganja vjerodajnica

Obrazac je poput odgovaranja na pitanje recepcionara naglas: recepcionar
čuje vaš odgovor i prosljeđuje ga. URL-način rada nalik je recepcionaru koji vas upućuje
u privatnu kabinu banke. PIN upisujete u
kabini, a recepcionar ga nikad ne čuje. Kad se vratite,
recepcionar ponovno pita banku, a banka kaže jeste li završili.

U ovom laboratoriju recepcionar je MCP klijent, kabina je mala stranica koju
poslužitelj poslužuje na `127.0.0.1`, a ponovno pitanje je ponovni pokušaj izvornog poziva
alata. Tom `demo_forecast` alatu potreban je izmišljeni API ključ da bi vratio
izmišljenu prognozu. Ključ nikad ne dospijeva do klijenta, njegovih zapisnika ni modela.
Ovaj je dio implementiran samo u Pythonu.

### Odaberite način rada s obrascem ili URL-om

| | Način rada s obrascem (`preview_note`) | URL-način rada (`demo_forecast`) |
| --- | --- | --- |
| Poslužitelj šalje | `mode: "form"`, `message`, i `requestedSchema` | `mode: "url"`, `message`, i `url`; nema polja |
| Osoba odgovara | U vlastitom korisničkom sučelju klijenta | Na stranici poslužitelja, u pregledniku |
| Klijent vraća | `accept` s `content`, `decline`, ili `cancel` | `accept` (samo pristanak), `decline`, ili `cancel`; nema sadržaja |
| Tko vidi odgovor | Klijent, a zatim poslužitelj | Samo poslužitelj |
| Upotreba | Nesenzibilni odabiri, poput stila bilješke | Lozinke, API ključevi, pristupni tokeni, vjerodajnice za plaćanje |
| Izričit pristanak klijenta | `elicitation.form` (prazan `elicitation` objekt također znači obrazac) | `elicitation.url` |

> [!IMPORTANT]
> Poslužitelji **NE SMIJU** upotrebljavati način rada s obrascem za traženje lozinki, API ključeva, pristupnih
> tokena ili vjerodajnica za plaćanje te **MORAJU** za njih upotrebljavati URL-način rada
> ([Eliciranje: model interakcije s korisnikom](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#user-interaction-model)).
> Nikad nemojte dodavati polje za lozinku u obrazac, čak ni za demonstraciju.

### Pratite razmjenu

```mermaid
sequenceDiagram
    participant Person
    participant Browser
    participant Client as MCP client (url_client.py)
    participant Server as MCP server (url_server.py)
    participant Page as Connect page on 127.0.0.1

    Client->>Server: tools/call demo_forecast, id 1, opts in to elicitation.url
    Server-->>Client: input_required: connect (mode url, url), requestState
    Note over Client: Request id 1 has ended
    Client->>Person: Show server, reason, full URL, highlighted host
    Person-->>Client: open
    Client->>Browser: Open the URL (the client never fetches it)
    Browser->>Page: GET /connect/random-link-id
    Person->>Page: Sign in and enter the API key
    Page->>Server: Store the key for this user (out of band)
    Person-->>Client: Press Enter to retry
    Client->>Server: tools/call demo_forecast, new id 2, same arguments and requestState, connect: accept
    Server-->>Client: complete: forecast text (no key)
```

1. **Izričito navedite mogućnost.** Klijent deklarira
   `{"elicitation": {"form": {}, "url": {}}}` u mogućnostima svakog zahtjeva
   `_meta["io.modelcontextprotocol/clientCapabilities"]`. Poslužitelji **NE SMIJU**
   slati način rada koji klijent ne podržava
   ([mogućnosti](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#capabilities)).
   Bez `url`, poslužitelj vraća pogrešku `-32021` s
   `data.requiredCapabilities` i ne stvara poveznicu. Nema zamjene obrascem,
   jer se tajna ne smije unositi putem obrasca. Python SDK oglašava oba načina rada
   kad god proslijedite bilo koji `elicitation_callback`, pa `url_client.py` otkazuje
   zahtjeve s obrascem koje ne prikazuje.
2. **Povezujte neprozirno.** Poveznica završava nasumičnim ID-jem od 32 znaka. Ne sadrži
   korisničko ime, grad ni ključ. Poslužitelj u vlastitoj memoriji čuva vlasnika i vrijeme isteka, a isti ID stavlja u
   , koji `requestState`štiti tako da `MCPServer` ga klijent ne može pročitati ni promijeniti.
   Zatražite pristanak
3. **Klijent prikazuje koji poslužitelj šalje zahtjev, razlog,.** cijeli URL i istaknuti naziv hosta, kao i upozorenja za Punycode, tekst
   prije
   i stranice koje ne koriste HTTPS. Samo `@`otvara preglednik; svaki drugi `open` odgovor znači otkazivanje. Klijent nikad ne dohvaća URL ni njegove metapodatke.
   Dovršite izvan pojasa
4. **Stranica prihvaća ključ samo od iste osobe.** koja je pokrenula zahtjev, samo s vlastitog izvora i samo jednom.
   Ponovno pokušajte da biste saznali ishod
5. **znači „dao/la sam pristanak”, a ne „završio/la sam”..** `accept` Klijent ponovno pokušava izvorni
   sa svježim JSON-RPC ID-jem, `tools/call` istim argumentima, točnim
   i `requestState`. Poslužitelj provjerava vlastitu pohranu. Ako postupak na stranici nije dovršen, poslužitelj `inputResponses.connect`.
   vraća još jedan
   s istom poveznicom, a klijent ne `input_required` traži ponovno pristanak
   Zahtjevi u URL-načinu rada
   ([Revizijom 2026-07-28 uklonjeni su](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-requests)).

i polje `notifications/elicitation/complete` . Klijent saznaje ishod ponovnim pokušajem izvornog
`elicitationId` zahtjeva, a poslužitelji kojima je potrebno povezati ponovne pokušaje stavljaju vlastiti identifikator u
stavku 11 zapisnika promjena
`requestState` ([Nemojte čekati obavijest o dovršetku.](https://modelcontextprotocol.io/specification/2026-07-28/changelog)).
Nemojte čekati obavijest o dovršetku.

### Pokrenite laboratorijsku vježbu načina rada s URL-om

U `solution/python`, dok je aktivno okruženje iz
[Pythonovo rješenje](solution/python/README.md) :

```powershell
python -W error url_client.py
```

Upišite `open`. U zadanom pregledniku otvorit će se stranica. Prijavite se kao `local-process`,
unesite izmišljeni ključ, primjerice `demo-key-12345` (8–64 slova, znamenki, crtica ili
podvlaka), a zatim odaberite **Poveži se**. Vratite se u terminal i pritisnite Enter.
Priključak i ID poveznice razlikuju se pri svakom pokretanju:

```text
input_required: original request has ended
Server "Demo forecast" (STDIO: url_server.py) asks you to open a page in your browser.
Reason: Enter your demo forecast API key on this page. It goes only to the server.
Full URL: http://127.0.0.1:51035/connect/upDePQfO-eOTSLVNw0i6l0FduiDzpPrE
Destination: >>> 127.0.0.1:51035 <<<
Warning: Loopback HTTP is for local development only.
open / decline / cancel: open
Finish in the browser, then press Enter to retry (or type cancel):
complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.
```

Ako pritisnete Enter prije nego što završite, vidjet ćete drugi
`input_required` redak i `The server says the browser step isn't finished yet.`
Pokrenite ponovno i upišite `decline` da biste vidjeli jasan neuspjeh:

```text
open / decline / cancel: decline
error: decline: the demo service isn't connected, so no forecast was fetched
```

Upotrijebite `--no-browser` za ispis URL-a umjesto otvaranja preglednika. Za HTTP,
pokrenite `python -W error url_server.py --http` u jednom terminalu, a
`python -W error url_client.py --url http://127.0.0.1:8118/mcp` u drugom.
Klijent šalje `Bearer local-alice`, stoga se prijavite na stranicu kao `local-alice`.
Te su prijave za potrebe podučavanja javne; stvarna stranica koristi vlastitu prijavu, primjerice
sesiju OpenID Connect.

### Kako laboratorijska vježba ispunjava sigurnosna pravila

Sva pravila preuzeta su sa stranice
[za elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)
osim gdje je drukčije navedeno.

| Pravilo | Razina obveznosti | U ovoj vježbi |
| --- | --- | --- |
| Prikažite koji poslužitelj traži informacije | Klijent **MORA** | U upitu se navode poslužitelj i njegov transport. |
| Ponudite jasne mogućnosti odbijanja i otkazivanja | Klijent **MORA** | `decline` i `cancel` u upitu; `cancel` dok se čeka. |
| Nemojte unaprijed dohvaćati URL ni njegove metapodatke | Klijent **NE SMIJE** | Klijent se nikad ne povezuje sa stranicom; testovi broje svaki zahtjev prema stranici. |
| Nemojte otvarati URL bez izričitog pristanka | Klijent **NE SMIJE** | Samo `open` pokreće preglednik. |
| Prikažite cijeli URL prije pristanka | Klijent **MORA** | `Full URL:` redak, u kojem su ne-ASCII znakovi izbjegnuti. |
| Istaknite domenu; upozorite na Punycode | Klijent **TREBA** | `Destination: >>> host <<<` i upozorenja. |
| Otvorite URL tako da klijent i model ne mogu vidjeti sadržaj ni unos | Klijent **MORA** | Otvara ga sistemski preglednik; klijent nikad ne čita stranicu. |
| U URL-u ne smiju biti podaci krajnjeg korisnika ni unaprijed autentificiran pristup | Poslužitelj **NE SMIJE** | Poveznica sadrži samo nasumični ID; za stranicu je i dalje potrebna prijava. |
| Korisnik koji dovrši korak isti je onaj koji ga je započeo | Poslužitelj **MORA** | Prijava na stranici mora odgovarati pozivatelju koji je izradio poveznicu. |
| Povežite elicitation s identitetom klijenta i korisnika | Poslužitelj **MORA** | Poveznica i zapečaćeni `requestState` povezani su s pozivateljem. |
| Vjerodajnice ne prolaze kroz klijenta; poslužitelj ih ne šalje klijentu | **MORA** ([odjeljak o tijekovima OAuth](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation#url-mode-elicitation-for-oauth-flows)) | Rezultat alata navodi samo da je ključ ostao na poslužitelju. |
| Obradite odbijanje i otkazivanje | Poslužitelj **MORA** | Poslužitelj odbacuje poveznicu i vraća rezultat pogreške. |
| Izvan razvojnih okruženja koristite HTTPS | Poslužitelj **TREBA** | Loopback HTTP namijenjen je samo ovoj vježbi. |

Ovi su odabiri praktične mjere, a ne protokolarna pravila: svaka poveznica vrijedi jednom i
ističe zajedno sa stanjem zahtjeva nakon deset minuta, a stranica provjerava `Host`
i `Origin` te šalje `no-store` i restriktivno pravilo Content Security Policy.
Način rada s URL-om povezuje se s uslugom treće strane; to nije prijava na MCP poslužitelj.
Poslužitelji **NE SMIJU** oslanjati se na način rada s URL-om za autorizaciju vlastitih korisnika.

### Provjera načina rada s URL-om

U `solution/python`:

```powershell
python -W error -m unittest -v test_url_mode test_result_type
```

Očekujte `Ran 27 tests` i `OK`. Testovi odgovaraju u ime osobe putem umetnutih
povratnih poziva i glume preglednik lokalnim HTTP klijentom, pa se ne otvara
stvarni preglednik.

| Što je dokazano | Testovi u `test_url_mode.py` osim gdje je drukčije navedeno |
| --- | --- |
| Lokalna izričita suglasnost | `test_a_client_without_url_opt_in_is_refused_before_any_link_exists`, `test_a_server_sends_url_mode_only_after_opt_in`, `test_a_client_opts_in_to_url_mode_on_every_request` |
| Točno odredište i pristanak | `test_b_consent_sees_exact_url_and_host_before_browser_opens`, `test_b_decline_cancel_and_unrecognized_answers_never_open_the_browser`, `test_b_inspect_url_highlights_the_real_destination`, `test_b_cli_shows_the_exact_server_url_and_destination_before_opening` |
| Nema prethodnog dohvaćanja | `test_c_no_request_reaches_the_page_until_the_person_loads_it`, `test_c_cancel_after_opening_leaves_the_page_untouched`, `test_c_cli_sent_nothing_new_while_the_person_used_the_page` |
| Neprozirna korelacija | `test_d_link_and_state_are_random_and_carry_no_user_data` |
| Tajna ne napušta poslužitelj | `test_e_secret_stays_out_of_client_output_and_callbacks`, `test_e_secret_absent_from_every_client_visible_frame`, `test_page_never_echoes_the_key_and_each_link_works_once` |
| Ponovni pokušaj radi ishoda; nema `elicitation/complete` | `test_f_outcome_comes_only_from_retrying_the_original_request`, `test_f_accept_before_finishing_reprompts_same_url_without_new_consent`, `test_f_later_calls_use_the_stored_key_without_prompting`, `test_f_cli_retries_original_request_and_never_sends_elicitation_complete` |
| Obrazac nasuprot URL-u | `test_form_vs_url_form_asks_only_for_a_choice_and_url_mode_sends_no_fields` |
| Odbijanje je jasan neuspjeh | `test_decline_discards_the_link_and_a_replay_starts_over` |
| Isti korisnik započinje i dovršava | `test_link_and_state_stay_bound_to_the_user_who_started`, `test_page_rejects_wrong_user_cross_site_posts_bad_host_and_unknown_links` |
| Nepoznat `resultType` nije valjan | `test_result_type.py`: `test_m8_unknown_result_type_is_invalid_not_complete`, `test_m8_url_client_rejects_unknown_result_type`, `test_absent_result_type_from_a_2026_07_28_server_is_invalid`, `test_absent_means_complete_only_for_earlier_revision_peers` |

### Vježba usklađivanja (Java)

Prenesite klijent načina rada s URL-om na moderni API Java SDK-a
(`io.modelcontextprotocol.modern`). Primjer rješenja nalazi se u
[Java klijentu za način rada s URL-om](solution/java/README.md). To je samo klijent; povezuje se
s Pythonovim `url_server.py`.

1. Oglasite `elicitation.url` u mogućnostima klijenta za svaki zahtjev.
2. Kad alat vrati `input_required` sa zahtjevom načina rada s URL-om, ispišite
   naziv poslužitelja, cijeli URL i host, a zatim pročitajte `open`, `decline`, ili
   `cancel`.
3. Otvorite URL tek nakon `open`, pomoću `java.awt.Desktop.browse` ili tako da ga
   ispišete. Nemojte slati HTTP zahtjev prema njemu iz klijenta.
4. Ponovite izvorni `tools/call` s novim ID-om zahtjeva, istim
   argumentima, točnim `requestState`, i `inputResponses.connect`.
5. Odbijte svaki `resultType` osim `complete` ili `input_required`.
6. Usmjerite ga na `url_server.py --http` i provjerite ispisuje li iste
   `complete:` i `error: decline:` retke kao Pythonov klijent.

Primjer rješenja sadrži 4 JUnit testa, a `parity_check.py` izvodi 6 scenarija
koji uspoređuju zapise Java i Pythona redak po redak. Preostaje jedan nedostatak:
Java SDK 2.2.0 prihvaća rezultat bez `resultType` kao `complete`, čak i od poslužitelja
iz 2026-07-28, a test usklađivanja to bilježi. Otvaranje stvarnog preglednika je
**NEPROVJERENO**; automatizirane provjere koriste `--no-browser`.

## Što ovo zamjenjuje

Elicitation koristi aktualni obrazac
[MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr).
Time se zastarjeli sadržaji Sampling ili Roots ne pretvaraju u preporučene API-je.
Za generiranje modela upotrijebite postojeće
[izravne klijente pružatelja](../03-llm-client/README.md) ili
[izravno pozovite model (5.6)](../../05-AdvancedTopics/mcp-sampling/README.md).
Za kontekst upotrijebite [argumente dokumenata s popisa dopuštenih](../17-stateless-core/README.md).
Pogledajte [gdje je premještena lekcija 3.14](../14-sampling/README.md) i
[zastarjeli registar](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).

## Podrijetlo izvora

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/server/request_state.py`
  i `src/mcp/server/mcpserver/tools/base.py`;
  [vodič za MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/).
- `modelcontextprotocol/typescript-sdk@v2.4.0:examples/mrtr/server.ts`
  i `packages/server/src/server/requestStateCodec.ts`
  ([izvor](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.4.0/examples/mrtr)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/mrtr/mrtr.md`
  i `src/ModelContextProtocol.Core/MissingRequiredClientCapabilityException.cs`
  ([izvor](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/mrtr/mrtr.md)).
- Način rada s URL-om koristi instalirane `mcp==2.3.0` vrste `ElicitRequestURLParams` i
  `InputRequiredResult` (`mcp_types/_types.py`). Mogućnost klijenta dolazi
  iz `ClientSession` (`mcp/client/session.py`), koji zajedno deklarira načine rada s obrascem i URL-om kad god je postavljen
  neki `elicitation_callback` .
- Specifikacija: [elicitation](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation),
  [zahtjevi s više kružnih putovanja (SEP-2322)](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr),
  [`resultType` pravila](https://modelcontextprotocol.io/specification/2026-07-28/basic/index#result-responses),
  i [zapis izmjena](https://modelcontextprotocol.io/specification/2026-07-28/changelog).

Zabilježena pokretanja i ograničenja navedeni su u [izvješću o migraciji](../../working/mcp-2026-07-28-migration.md).
Vratite se na [put učenja modula](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->