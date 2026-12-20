# Vježba 4: Automatizirajte tijek rada s GitHubom i VS Codeom

Izradite MCP alate koji kloniraju izričito odobreno GitHubovo spremište i otvaraju
nastalu mapu u VS Codeu pomoću MCP SDK-a **2.3.0**.
Ova je lekcija namijenjena [specifikaciji MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Razina:** Srednja. **Trajanje:** 45–90 minuta, ne uključujući postavljanje, preuzimanja,
i dodjelu resursa u oblaku.

## Ciljevi učenja

- Razlikovati namjeru modela od ovlaštenja operatera.
- Ograničiti pristup datotečnom sustavu i procesima prije dodavanja alata agentu.
- Vraćati tipizirane rezultate i izričite pogreške pri izvršavanju.
- Testirati alate koji uzrokuju nuspojave putem stvarnih MCP ruta s izoliranim testnim podacima.
- Razlikovati lokalni obrazovni kod od autentificirane produkcijske usluge.

## Preduvjeti

Dovršite [Vježbe 1–3](../README.md#learning-path). Instalirajte CPython **3.13.17**
i Git. Za stvarno pokretanje uređivača potreban je i VS Code ili VS Code
Insiders te izričito odobrenje operatera. Za otklanjanje pogrešaka moguće je upotrijebiti opcionalni debugpy
**1.8.22** i [Inspector **2.18.0**](../inspector/README.md).
Za testove nije potrebna pretplata na model.

## Osmislite alate

Pročitajte [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/src/server.py). Omogućuje
`git_clone_repo` i `open_in_vscode`; kopirani alat za vremensku prognozu uklonjen je.
Alati vraćaju modele Pydantica kako bi klijenti primali strojno čitljiv izlaz.

Operater (osoba koja pokreće poslužitelj) konfigurira namjenski postojeći
`MCP_WORKSPACE`. Popis dopuštenih vrijednosti izričit je skup dopuštenih vrijednosti.
Svaka zatražena mapa mora se razriješiti tako da se nalazi unutar njega. Za kloniranje je dodatno
potreban točan HTTPS URL GitHuba u `MCP_ALLOWED_REPOSITORIES`.
Ciljevi koji već postoje odbijaju se. Git proces ne obrađuje rekurzivno podmodule
i ima ograničeno vremensko trajanje. Ne upotrebljava se ljuska.

Otvaranje projekta zasebna je nuspojava. Zahtijevajte `MCP_ALLOW_EDITOR=1`
i pouzdanu nativnu izvršnu datoteku u `MCP_VSCODE_EXE` ili
`MCP_VSCODE_INSIDERS_EXE`. Alati ne pretvaraju putanju koju je dao model u
naredbu ljuske niti se oslanjaju na povezivanje datoteka u sustavu Windows.

Napomena kao što je `destructiveHint: false` opisni su metapodaci, a ne
odobrenje za pristup. Za autentificiranu implementaciju i dalje su potrebna dopuštenja za svakog korisnika
i postupak potvrde prije kloniranja ili pokretanja uređivača.

## Pokrenite primjer

Slijedite [točne upute za postavljanje i naredbe iz primjera](code/github_mcp_server/README.md).
Prema zadanim postavkama otkrivanje funkcionira, ali oba alata odbijaju nuspojave. Zadržite tu
zadanu postavku dok u Inspectoru istražujete sheme i rezultate pogrešaka.
Isprobajte `git_clone_repo` s HTTPS URL-om GitHuba i novom relativnom mapom
bez konfiguriranja popisa dopuštenih vrijednosti. Očekujte pogrešku s porukom da spremište nije
na popisu dopuštenih vrijednosti `MCP_ALLOWED_REPOSITORIES`; kloniranje se ne bi smjelo pokrenuti.

Za Agent Builder na stolnom računalu ili način rada agenta Copilot ručno dodajte lokalnu
krajnju točku Streamable HTTP ili konfigurirajte proces stdio. Upotrijebite samo verziju hosta
koja podržava ciljni protokol i odobrite samo željene alate.
Odaberite dostupni model na svojem računu; nemojte se oslanjati na naziv modela iz
starije radionice.

Nakon što operater konfigurira radni prostor, popis dopuštenih spremišta i uređivač,
primjer upita može glasiti:

```text
Clone the approved repository into a new lesson-project folder.
Show the result and ask before opening that folder in the editor.
Don't change, commit, push, or deploy anything in the cloned repository.
```

Upiti za alate ne zamjenjuju potvrdu koju provodi host. Nemojte navoditi
vjerodajnice niti izvršavati ovaj upit nad stvarnim spremištem tijekom automatizirane
provjere valjanosti.

## Testiranje bez vanjskih izmjena

Iz [okruženja za provjeru valjanosti u korijenu modula](../README.md#install-and-test-the-complete-module):

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Gitov test stvara i klonira privremeno lokalno spremište. Zamjenjuje samo
udaljeni izvor GitHuba, pa se stvarno ponašanje Gita i datotečnog sustava odvija unutar
testnog skupa. Test uređivača bilježi točan poziv nativnog procesa
bez otvaranja aplikacije. Ponovljeni cilj, nevažeći URL, izlazak iz dopuštene putanje,
pogreške dopuštenja i vremenskog ograničenja vraćaju se izričito putem MCP-a.

Ovi testovi ne dokazuju da se stvarno klonira s GitHuba niti da radi grafičko sučelje računala. Takve
provjere pokrećite samo uz zasebno dopuštenje i u namjenskoj mapi. Prije implementacije pogledajte
[ograničenja produkcijske primjene](../README.md#connect-and-deploy-safely) prije implementacije
bilo koje usluge koja pokreće procese.

## Provjera i otklanjanje poteškoća

Zašto primjer upita nije dovoljan kao ovlaštenje? Model može zatražiti
alat, no poslužitelj provodi ograničenja radnog prostora, popisa dopuštenih URL-ova i odabira uređivača
te produkcijski host mora zatražiti potvrdu za pojedinog korisnika. Ako je poziv
odbijen nakon odobrenja, provjerite točan URL, postojeći radni prostor i
relativnu mapu prema uputama iz [primjera](code/github_mcp_server/README.md#troubleshooting).

## Ishodi radionice

Vježbali ste odabir modela, suvremeno otkrivanje alata, automatizaciju preglednika,
tipizirane mogućnosti za vremensku prognozu i alate tijeka rada koji uvažavaju ovlaštenja.
Prethodno: [Vježba 3: Izradite poslužitelj za vremensku prognozu i otklanjajte njegove pogreške](../lab3/README.md).
Nastavite na
[Modul 11](../../11-MCPServerHandsOnLabs/README.md), ili se vratite na
[pregled Modula 10](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->