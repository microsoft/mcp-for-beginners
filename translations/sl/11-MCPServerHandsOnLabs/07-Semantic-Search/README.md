# Integracija semantičnega iskanja

Ta lekcija sledi [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Izvajljiva izvorna koda za ta korak vključuje [adapterje ponudnika in repozitorija](../../../../11-MCPServerHandsOnLabs/solution/retail.py) ter
[ukaz za vnos podatkov](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) .
Za izvedbo si vzemite 45–90 minut, brez časa za namestitev in zagotavljanje oblačnih virov. Dokončajte
[razvoj orodja](../06-Tools/README.md). Za vnos podatkov v živo in iskanje potrebujete
bazo podatkov iz vaje 04 in izbirno konfiguracijo ponudnika iz vaje 03;
testi adapterjev ne zahtevajo nobene od teh storitev.

## Učni cilji

- Integrirajte vdelave Azure OpenAI v Microsoft Foundry.
- Uporabite kosinusno podobnost pgvector.
- Ustvarite iskanje izdelkov v naravnem jeziku.
- Združite signale iskanja po celotnem besedilu in vektorjih.
- Merite in optimizirajte poizvedbe vektorjev.
- Ustvarite priporočila na podlagi podobnosti izdelkov.

## Ohranite združljivost vnosa in iskanja

Vdelava je numerična predstavitev, ne pa identifikator dokumenta ali
dovoljenje. Primerjajte vektorje samo, če so bili ustvarjeni z združljivimi
nastavitvami/modela/uvajanja in dimenzijami. Ta vzorec zahteva 1536 dimenzij
in jih shranjuje v `vector(1536)`. Izberite uvedbo, ki podpira to zahtevo;
združljivosti ne sklepajte na podlagi imena uvedbe, ki ga je izbral uporabnik.

Adapter ponudnika v aplikaciji uporablja končno točko vira in
`/openai/v1/embeddings`. V zahtevi je `model` dejansko ime uvedbe.
Za ponudnika pridobi ločen žeton za dostop Entra in ne posreduje
žetona MCP. Oglejte si [uradni vodnik za vdelave](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).

Ni nadomestnega postopka z naključnimi vektorji ali izmišljenimi razvrstitvami. Napake HTTP so
vidne napake; nepravilni, neskončni, ničelni ali napačno dolgi vektorji so zavrnjeni.
Preizkus z vbrizganim ponudnikom preveri obliko odhodne zahteve in odgovora,
za preverjanje dejanske uvedbe in identitete pa je potreben klic v živo z
ustreznimi poverilnicami.

## Ustvarjanje vektorjev izdelkov

Dokončajte [nastavitev baze podatkov](../04-Database/README.md) in
[konfiguracijo ponudnika](../03-Setup/README.md#add-microsoft-foundry-only-when-needed).
Pred pošiljanjem opisov kateremu koli zunanjemu ponudniku jih preglejte. Vključeni
zapisi so sintetični; resnični katalogi/in podatki strank imajo lahko dodatne zahteve glede
lokacije podatkov in zaupnosti.

Za proces vnosa podatkov skrbnika navedite `INGEST_DATABASE_URL` samo, in sicer z uporabo
ločenega omejenega uporabniškega računa, ki podeduje dovoljenja `mcp_ingest` iz vaje 04. Ta lahko bere
opise izdelkov in dodaja ali posodablja vdelave v okviru pravilnikov, omejenih na trgovino, ne more pa
spreminjati prodajnih ali podatkov o strankah. To je ločeno od uporabniškega računa med izvajanjem. Vnos podatkov
ne prejema poljubnega besedila od klicatelja MCP in ni na voljo kot orodje.

V imeniku `solution`, zaženite:

```powershell
$ingestDsn = Read-Host "Restricted ingestion PostgreSQL DSN" -AsSecureString
$env:INGEST_DATABASE_URL = [System.Net.NetworkCredential]::new('', $ingestDsn).Password
Remove-Variable ingestDsn
.\.venv\Scripts\python.exe ingest.py
```

Navedite tudi `DATABASE_URL` in `ALLOWED_STORES` kot je opisano v razdelku
[nastavitev rešitve](../solution/README.md#run-against-real-dependencies), ter
nastavitve ponudnika iz vaje 03. Program za vnos podatkov ne prikaže obvestila o uspehu:
običajen zaključek pomeni, da je opravilo končano; ob napaki se izpiše sporočilo. Nato iz terminala odstranite
DSN za vnos podatkov z ukazom `Remove-Item Env:INGEST_DATABASE_URL`.

Vnos podatkov vsako transakcijo omeji na eno trgovino, dejanskega ponudnika pokliče zunaj
transakcije in nato vrnjeni vektor veže kot vrednost SQL. Med čakanjem na zunanjo zahtevo za vdelavo
ne pušča odprte transakcije baze podatkov.
Ob ponovnem zagonu se obstoječe `(store_id, product_id)` vdelave posodobijo.

Majhna vaja uporablja eno konfigurirano uvedbo in nima predpomnilnika vdelav. Pri
prehodu na drug model znova zgradite korpus vektorjev v tabeli z različicami/ali indeksu
in poizvedbe preklopite atomarno; ne mešajte starih/in novih vektorjev. Ključ produkcijskega predpomnilnika
mora vključevati najemnika/in klasifikacijo podatkov, različico modela, dimenzije ter
normalizirano besedilo, z omejeno velikostjo, časom poteka in razveljavitvijo.

## Primerjava semantičnega in hibridnega iskanja

Pokličite `search_products` prek združljivega gostitelja, na primer izbirne nastavitve
[za VS Code](../09-VS-Code/README.md), z:

```json
{
  "store_id": "seattle",
  "query": "waterproof clothing for garden work",
  "limit": 5,
  "mode": "hybrid"
}
```

To je objekt argumentov orodja. Orodje pred klicem ponudnika preveri avtorizacijo **pred**
klicem ponudnika, zato zavrnjene trgovine ne porabijo virov ponudnika in ne sprožijo branja
baze podatkov. Priloženi `client.py` prikazuje `sales_summary` samo;
iskanja ne izvede. Če nimate združljivega gostitelja, namesto tega uporabite preizkuse ponudnika in protokola brez povezave; ti ne preverjajo iskanja v živo.
iskanja v živo.

Semantični način razvršča po `1 - cosine_distance`. Hibridni način to oceno združuje
z uvrstitvijo PostgreSQL po celotnem besedilu z izrecno določenima vzorčnima utežema 0,7 in 0,3.
Te ocene niso umerjene verjetnosti ustreznosti, uteži pa niso
optimalne na podlagi dokazov. Deterministična razrešitev izenačenja z ID-jem izdelka stabilizira
razvrstitev pri enakih ocenah.

Fiksna hibridna poizvedba daje prednost jasnosti in natančnemu vrednotenju na majhnem naboru podatkov.
Ne trdi, da omogoča učinkovito pridobivanje kandidatov HNSW. Pri večjih količinah podatkov primerjajte
nabor kandidatov, filtriran po najemniku, zlivanje vzajemnih rangov in natančne osnovne vrednosti
pred spremembo vedenja iskanja. Zlivanje vzajemnih rangov združuje razvrstitve
na podlagi položaja vsakega elementa na seznamih; priklic meri, koliko ustreznih
elementov iskanje najde. Priklic vrednotite po filtriranju RLS.

## Priporočanje sorodnih izdelkov

`recommend_products(store_id, product_id, limit)` prebere vektor izhodiščnega izdelka
v istem kontekstu trgovine, poišče podobne izdelke in izloči izhodiščnega.
ID izdelka iz druge trgovine ne zaobide RLS ali preverjanja trgovine v aplikaciji. Manjkajoče vdelave povzročijo izrecno napako.
Manjkajoče vdelave povzročijo izrecno napako.

Iskanje vrne ID-je izvornih izdelkov, imena, opise in podobnost. Gostitelj
lahko ta dejstva uporabi kot kontekst za generiranje z iskanjem podprtega besedila, skupaj z navedbami virov
in ločitvijo navodil od/podatkov. Ta vzorec si ne izmisli uvedbe klepetalnega modela in rezultatov iskanja ne pošlje tiho drugemu ponudniku.
drugemu ponudniku.

## Preizkusite

Pripravite majhen nabor za vrednotenje ustreznosti: besedilo poizvedbe, pooblaščeno trgovino, pričakovane izdelke
in namerno neustrezne izdelke. Primerjajte priklic semantičnega in hibridnega iskanja pri
nespremenjeni omejitvi števila rezultatov, zakasnitvi in stroških ponudnika. Vključite prazne rezultate in trgovino brez
vektorjev. Teh meritev nikoli ne navajajte na podlagi ponarejenih odgovorov ponudnika.

Najprej zaženite preizkuse adapterja ponudnika iz `solution` :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_embeddings.py
```

Preizkusi se morajo končati brez napak; uporabljajo vbrizganega ponudnika.
Po vnosu podatkov v živo preverite število vektorjev/in dimenzije za vsako trgovino ter zaženite iskanje
z uporabniško vlogo med izvajanjem. Skupaj z/dejanskim modelom/in različico uvedbe hranite tudi datume
svojih meritev.

Preverite svoje razumevanje: če vdelave ponudnika ne uspejo, iskanje vrne
napako, ne pa izmišljenih rezultatov. Primerjava ustreznosti v živo zahteva
dejanske vektorje, ustvarjene z združljivimi nastavitvami modela in dimenzij.

## Kaj ste se naučili

Za uporabno iskanje so potrebni združljivi vektorji, izolacija najemnikov in izmerjena
ustreznost. [Prejšnje: razvoj orodja](../06-Tools/README.md) |
[Naslednje: testiranje in odpravljanje napak](../08-Testing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->