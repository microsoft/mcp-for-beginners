# Õpi tundma allkirjastatud JWT-väiteid

See õppetund on suunatud [MCP spetsifikatsioonile 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Allkirjasta ja kontrolli kohalikku õppimiseks mõeldud tokenit ilma MCP-serverit käivitamata.

## Mida õpid

Tuvasta levinud JWT-väited ja selgita, mida allkiri tõendab.

## Eeldused

Kasuta CPythonit **3.13.17** ja **PyJWT[crypto]==2.15.1**.
Ümbritsevad MCP näited kasutavad **mcp==2.3.0**; see eeltingimusi käsitlev harjutus ei
paku MCP lõpp-punkti.

## Seadistamine ja käivitamine

Sellest kataloogist:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python lab.py
```

macOSis või Linuxis aktiveeri käsuga `source .venv/bin/activate`.
Programm loob ajutise RSA-võtme, allkirjastab viieminutilise RS256 JWT
ning kontrollib enne väidete printimist allkirja, väljastajat, sihtrühma ja aegumisaega.
Võtit ega tokenit kettale ei kirjutata.

Väljund on Pythoni sõnastik, mis sisaldab `iss` (väljastajat), `aud` (kavandatud
sihtrühma), `sub` (subjekti), `client_id`, `scope`, `iat` (väljastamisaega), ja
`exp` (aegumisaega). Ajad muutuvad igal käivitamisel.

## Mida õpid

JSON Web Tokenid (JWT-d) sisaldavad väiteid: näiteks kes tokeni väljastas ja
kellele see mõeldud on. RS256 on allkirjaalgoritm, mis kasutab privaatvõtit
allkirjastamiseks ja avalikku võtit kontrollimiseks. JWKS on avaldatud avalike võtmete kogum, mida
kontrollija saab allkirjade kontrollimiseks kasutada.

JWT allkirjastamine näitab terviklust, mitte OAuthi sisselogimist ega autoriseerimisserverit.
Näites loodud võti on mõeldud üksnes õppimiseks; ära kasuta seda laborit
kaitstud serveri jaoks tokenite loomiseks.
Põhiline [MCP-server](../../basic/python/README.md) usaldab selle asemel
välise väljastaja JWKS-i ja nõuab ressursiga seotud juurdepääsutokenit.

Käivita [ühised Pythoni testid](../../../../tests/python/README.md) hoidla juurkataloogist
labori ja tegeliku HTTP-kontrollija tõrkejuhtude jaoks.
Selle labori raames pole interaktiivne sisselogimine ega PKCE rakendatud.

Viide: [PyJWT kasutamine](https://pyjwt.readthedocs.io/en/stable/usage.html).

## Tõrkeotsing

Kui Python ei saa importida `jwt` ega `cryptography`, aktiveeri virtuaalkeskkond
ja käivita uuesti `python -m pip install -r requirements.txt` sellest kataloogist.

## Kontrolli arusaamist

Kas JWT allkirjastamine rakendab OAuthi sisselogimise? Ei. Allkirjastamine näitab terviklust;
sisselogimine ja autoriseerimine vajavad lisamehhanisme.

## Kokkuvõte

JWT allkiri kaitseb väiteid märkamatute muudatuste eest; see ei
rakenda sisselogimist.

## Järgmisena

Jätka [põhilise MCP-serveriga](../../basic/python/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->