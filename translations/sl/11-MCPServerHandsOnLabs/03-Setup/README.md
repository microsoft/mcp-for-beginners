# Nastavitev okolja

Ta lekcija je namenjena [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
je [nastavitev rešitve](../solution/README.md) merodajno navodilo za zagon.
Za laboratorijsko vajo namenite 45–90 minut, brez časa za prenose in zagotavljanje virov v oblaku.
Najprej preberite [varnostna navodila](../02-Security/README.md) ter pripravite Python, Git in
urejevalnik. Za vajo brez povezave sta zbirka podatkov in Azure neobvezna.

## Učni cilji

- Namestite in konfigurirajte razvojna orodja.
- Pripravite vire Azure, potrebne za izbirne vaje s ponudnikom.
- Nastavite PostgreSQL in izbirne vsebnike.
- Pred uporabo MCP preverite povezljivost.
- Odpravljajte težave s konfiguracijo in odvisnostmi.
- Spoznajte strukturo datotek in potek razvoja.

## Začnite brez povezave

Namestite podprto izdajo CPythona s strani
[Prenosi Pythona](https://www.python.org/downloads/release/python-31317/).
Uporabite Git in urejevalnik. V korenu repozitorija v lupini PowerShell zaženite:

```powershell
Set-Location 11-MCPServerHandsOnLabs\solution
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
```

Preverite, ali tolmač izpiše `3.13.17`. Paket za preizkuse brez povezave uporablja samo
zunanje odvisnosti z dejanskim SDK MCP. Ne potrebuje poverilnic za zbirko podatkov v/oblaku
. Če nimate
`TEST_DATABASE_URL`, je pričakovano, da bo preskus RLS v živo izrecno preskočen; to ne pomeni, da je RLS uspešno prestal preskus.

V sistemih macOS in/Linux uporabite iste ukaze, pri čemer namesto `.venv/bin/python` uporabite
pot do izvršne datoteke za Windows, za imenike pa uporabite sintakso/okoljskih spremenljivk svoje lupine.
Ne izklopite preverjanja potrdil, da bi odpravili težavo s prenosom paketa.

## Konfigurirajte pravo zbirko podatkov

Uporabite **namensko, začasno** zbirko podatkov PostgreSQL z nameščenim pgvector.
Razpoložljivost različic PostgreSQL in pgvector se razlikuje glede na ponudnika in
namestitev. Uporabite
[vajo za zbirko podatkov](../04-Database/README.md) za ustvarjanje sheme, vnos začetnih podatkov in
ustvarjanje omejenega prijavnega računa. Varnost transportne plasti ((TLS)) ščiti omrežni
promet med aplikacijo in storitvijo zbirke podatkov.

Kopirajte `.env.example` v `.env` kot referenco za lastno konfiguracijo. Python
te datoteke ne naloži samodejno. Vrednosti posredujte prek lupine ali
mehanizma za upravljanje skrivnosti v svojem gostiteljskem okolju/. `.env` Git to prezre, prav tako pa je izključeno iz
konteksta gradnje vsebnika. Spremenljivka okolja je poimenovana vrednost, posredovana
procesu; ime vira podatkov ((DSN)) je povezovalni niz, ki določa
zbirko podatkov in prijavni račun.

Nastavite `DATABASE_URL` na DSN omejenega prijavnega računa za izvajanje, in nastavite
`ALLOWED_STORES=seattle` v zaupanja vredni konfiguraciji procesa. Gesel ne shranjujte
v zgodovino ukazov ali v datoteko, ki je vključena v repozitorij. V VS Code uporabite konfiguracijo z izpisom poziva v
nastavitvah [laboratorijske vaje 09](../09-VS-Code/README.md).

## Microsoft Foundry dodajte samo, kadar ga potrebujete

Orodja za/shemo/in zdravje prodaje ne potrebujejo uvedbe modela za vdelave. Iskanje in
vnos podatkov pa jo potrebujeta. Uporabite postopek zagotavljanja virov, ki ga je odobrila vaša organizacija:

1. Izberite ustrezno naročnino Azure, regijo, skupino virov in proračun.
1. V Microsoft Foundry pripravite vir Azure OpenAI in uvedite
   model za vdelave, ki podpira zahtevanih 1536 dimenzij v vzorcu.
1. Dodelite identiteti za izvajanje/in vnos podatkov najmanjše potrebne pravice, na primer
   `Cognitive Services OpenAI User`, omejene na ta vir.
1. Nastavite `AZURE_OPENAI_ENDPOINT` na končno točko vira in
   `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` na **ime svoje uvedbe**.
1. Lokalno se prijavite z odobreno identiteto Azure CLI ali uporabite upravljano
   identiteto v odobrenem okolju Azure.

Končna točka vira ni URL projekta Foundry. Imena, razpoložljivosti ali omejitev žetonov modela
ne ugibajte na podlagi primera; prav tako ne ugibajte stroškov.
Upoštevajte [aktualna navodila za vdelave](https://learn.microsoft.com/azure/foundry/openai/how-to/embeddings).
Zagotavljanje virov v oblaku in plačljivi klici so neobvezne vaje, ne pa del
privzetega ukaza za preizkuse.

## Izbirni potek dela z vsebniki

Uporabite [priloženo datoteko Dockerfile](../../../../11-MCPServerHandsOnLabs/solution/Dockerfile) kot lokalno vajo pakiranja stdio. Pred zagonom preberite
navodila. Pred zagonom preberite [omejitve za uvajanje](../10-Deployment/README.md)
namestitev Dockerja, omogočanje virtualizacije ali uvajanje
infrastrukture v oblaku za pot brez povezave ni potrebno.

## Težave odpravljajte po posameznih plasteh

| Simptom | Preverite |
| --- | --- |
| Napaka pri uvozu SDK | Preverite izbrani tolmač in `mcp==2.3.0` v tem okolju. |
| Manjkajoča spremenljivka okolja | Posredujte zaupanja vredni vrednosti `DATABASE_URL` in `ALLOWED_STORES`; ne dodajajte preveč dovoljujočih privzetih vrednosti. |
| Dostop do zbirke podatkov ne deluje | Ločeno preverite geslo, TLS, omrežno pot, članstvo v vlogah, shemo in namestitev pgvector. |
| Prazno poročilo | Preverite sintetične začetne podatke, datume in pooblaščeno trgovino. Ne izklopite RLS. |
| Napaka 401 ponudnika/403 | Preverite ločeno ciljno skupino žetona ponudnika in vlogo identitete, omejeno na vir. |
| Napaka 404 ponudnika | Preverite končno točko vira in dejansko ime uvedbe. |
| Napaka dimenzij vektorja | Uskladite shemo, vnos podatkov, poizvedbene vektorje in konfiguracijo uvedbe. Po spremembi modela znova vnesite podatke. |
| Gostitelj uporablja star protokol | Posodobite gostitelja ali uporabite uradnega odjemalca; tega vzorca ne preklopite nazaj na rokovanje. |

## Vaja

Zaženite postopek brez povezave v novem navideznem okolju. Zabeležite tolmač,
različico SDK, izid ukaza in izrecne preskoke. Nato se odločite, ali boste
pripravili zunanje storitve; rezultate ločite od dokazov za delovanje brez povezave.

Preverite rezultat: pytest se mora končati brez napak. Brez
`TEST_DATABASE_URL`je preskus zbirke podatkov v živo preskočen; ta preskok ni dokaz
da izolacija PostgreSQL deluje.

## Kaj ste se naučili

Koristna nastavitev se začne s ponovljivim lokalnim preverjanjem, ne z uvajanjem v oblak.
[Prejšnje: varnost](../02-Security/README.md) |
[Naslednje: zasnova zbirke podatkov](../04-Database/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->