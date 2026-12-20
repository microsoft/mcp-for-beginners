# Razvoj orodij

Ta lekcija temelji na [specifikaciji MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Uporabite CPython **3.13.17**, **mcp 2.3.0**, in izbirni Inspector **2.18.0**.
Vsa orodja so v [kanoničnem strežniku](../../../../11-MCPServerHandsOnLabs/solution/server.py); ne sestavljajte
druge aplikacije iz delnih izsekov.
Za lekcijo namenite 45–90 minut, brez časa za namestitev. Dokončajte
[implementacijo strežnika](../05-MCP-Server/README.md) in namestite
[zahteve za preizkuse](../solution/README.md#run-without-external-services).

## Učni cilji

- Načrtujte orodja s preverjenimi parametri.
- Izvedite dostop do baze podatkov, odporen proti vbrizgavanju SQL.
- Omogočite uporabno introspekcijo sheme.
- Izdelajte analitiko prodaje po meri.
- Napake izrecno prikažite in ob težavah ne ustvarjajte izmišljenih podatkov.
- Omejite obseg dela orodij in merite zmogljivost.

## Izberite ozko določen vmesnik

| Orodje | Obvezni poslovni argumenti | Rezultat |
| --- | --- | --- |
| `health` | `store_id` | Pripravljenost baze podatkov |
| `schema` | `store_id` | Vidna maloprodajna tabela/metapodatki stolpcev |
| `sales_summary` | `start`, `end`; `store_id` posredovano ali izbrano prek MRTR | Agregati prihodkov za 50 najbolje prodajanih izdelkov |
| `search_products` | `store_id`, `query`; po želji omejeno število `limit`, `mode` | Semantična ali hibridna ujemanja izdelkov |
| `recommend_products` | `store_id`, pozitivno število `product_id`; po želji omejeno število `limit` | Podobni dovoljeni izdelki, razen izhodiščnega |

Datumi določajo polodprti interval `[start, end)` z največ 366 dnevi. Iskalno
besedilo vsebuje od 1 do 1000 znakov; omejitve rezultatov so od 1 do 50. Identifikatorji trgovin imajo
omejeno obliko, vendar **seznam dovoljenih vrednosti za principal**, in ne ta oblika, podeljuje dostop.

Opombe orodij, ki delujejo samo za branje, gostiteljem pomagajo pri odločanju. Ne uveljavljajo
dovoljenj. To zagotavljajo avtorizacija, transakcije samo za branje, pravice samo za SELECT, RLS,
in parametrizacija.

## Poljubni SQL nadomestite s poimenovanimi poizvedbami

Aplikacija omogoča odkrivanje sheme in analizo prihodkov prek izrecno določenih
operacij. Model ne more poslati SQL, izbrati vloge povezave
neposredno nastaviti konteksta RLS ali podati poljubnih identifikatorjev.

Oglejte si `SALES_SQL` in `SEARCH_SQL` v [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
ID-ji trgovin, datumi, vektorji, besedilo in omejitve so vezane vrednosti. Seznam prepovedanih ključnih besed
ali preverjanje niza »samo SELECT« nista razčlenjevalnik SQL niti varnostna meja.

Če želite dodati novo poročilo, določite njegove poslovne parametre, napišite fiksno poizvedbo,
omejite povezave najemnikov in pred registracijo orodja preizkusite avtorizacijo ter vezavo SQL.
Če se morajo identifikatorji spreminjati, preslikajte majhno, izrecno določeno naštevanje v fiksne fragmente SQL;
nadomestni znaki vežejo vrednosti, ne pa sintakse SQL.

## Sledite poteku MRTR

Pokličite `sales_summary` z datumi, vendar brez trgovine:

```json
{
  "name": "sales_summary",
  "arguments": {
    "start": "2026-01-01",
    "end": "2027-01-01"
  }
}
```

To je objekt parametrov klica orodja, ne celoten surovi ovoj JSON-RPC.
SDK doda metapodatke trenutne zahteve.

Strežnik vrne `input_required` z vnosom `inputRequests.store` katerega
metoda je `elicitation/create` in katerega `params.requestedSchema` je objekt
sheme. Združljiv odjemalec zbere izbiro in nato ponovi isti klic orodja
in argumente z `inputResponses`. Neprosojne vrednosti odmeva vrnite `requestState` nespremenjene, če jih je
vrnil SDK.

Obravnavalnik v Pythonu uporablja `ctx.input_responses` in `types.ElicitResult` ,
ne pa ugibanja imen atributov v slogu camelCase, kot se uporabljajo v prenosu. Preveri sprejem,/zavrnitev/preklic,
preveri izbrano vrednost in pred poizvedbo znova izvede avtorizacijo. Nobeno delo z bazo podatkov
se ne izvede med krogom z vprašanjem ali ob preklicu.

Trenutni potek ne potrebuje ročaja za nadaljevanje na ravni aplikacije: datumi ostanejo
izrecni, odgovor o trgovini pa ni zmožnost. Ponovno predvajanih ali
nenaročenih odgovorov na zahteve za vnos ne obravnavajte kot avtorizacijo. Če kasnejša vaja doda
delo, ki zahteva odobritev, povežite stanje odobritve/z overjenim klicateljem in
točno določenim dejanjem; ta primer izbire trgovine ne pomeni odobritve stranskih učinkov.

## Vračajte dejstva in uporabna sporočila o napakah

Poročilo uporablja `CallToolResult` z uporabniku berljivo vsebino in
`structured_content`. Druga orodja vračajo slovarje, ki jih SDK ovije v
rezultate trenutnega klica. Zavrnitev trgovine, neveljavno časovno obdobje, manjkajoča vdelava ali napaka odvisnosti
pomeni napako, nikoli pa uspešnega praznega nadomestnega rezultata.

Iskanje ob napaki storitve za vdelave ne vrne tiho rezultatov na podlagi ključnih besed.
Napako prikažite, da jo gostitelj lahko pojasni, ponovi pod izrecno
določeno omejeno politiko ali izbere drugo orodje. Modelu ne razkrivajte odgovorov ponudnika ali
podrobnosti povezave z bazo podatkov.

## Vaja

V `solution`izvedite teste MRTR in preverjanja:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py
```

V izvorni kodi testov
[primerjajte](../../../../11-MCPServerHandsOnLabs/solution/tests/test_protocol.py)klice z manjkajočo trgovino, preklicano izbiro trgovine in nepooblaščeno trgovino. Potrdite,
da izbira Redmonda ob identiteti principal, ki ima dovoljenje samo za Seattle, ne dostopa ne do
skladišča ne do ponudnika.

Načrtujte omejeno poročilo o zalogah z uporabo obstoječega stolpca zalog izdelkov.
Pred dodajanjem določite avtorizacijo in pogodbo o izhodu. Poizvedbo izmerite
na resničnih podatkih; časovnih meritev v majhnih testih brez povezave ne obravnavajte kot rezultatov
obremenitvenega testiranja.

Preverite razumevanje: zahteva za izbiro trgovine prek MRTR zagotovi vhodne podatke,
ne pa dovoljenja. Strežnik mora izbrano trgovino avtorizirati, preden dostopa
do skladišča ali ponudnika.

## Kaj ste se naučili

Dobra orodja ponujajo poslovne operacije, ne pa surove avtoritete.
[Prejšnje: implementacija strežnika](../05-MCP-Server/README.md) |
[Naprej: semantično iskanje](../07-Semantic-Search/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->