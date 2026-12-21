# MCP poslužitelj za GitHub workflow

Naučite kako izričito odobriti kloniranje Git repozitorija i pokretanje uređivača.
Ova je lekcija namijenjena za [specifikaciju MCP-a 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
CPython **3.13.17**, MCP SDK **2.3.0**, neobavezni debugpy **1.8.22**,
i neobavezni Inspector **2.18.0**. Ovi lokalni alati za učenje nisu
autentificirana produkcijska usluga.

Ovo je izvršni prateći materijal za [Lab 4](../../README.md). Poslužitelj izlaže
dva alata, ali operater mora izričito odobriti njihove nuspojave.
Popis dopuštenih adresa obuhvaća URL-ove repozitorija koje operater dopušta.

## Instalacija i pokretanje

U ovom direktoriju, u PowerShellu:

```powershell
python -m venv "$env:TEMP\mcp10-github"
$python = "$env:TEMP\mcp10-github\Scripts\python.exe"
& $python -m pip install --require-hashes -r requirements.lock
& $python .\src\__init__.py http
```

Krajnja točka je `http://127.0.0.1:3001/mcp`. Za klijente stdio upotrijebite isti
tumač s `src\__init__.py stdio`. Oba su alata odmah navedena,
ali se nuspojave odbijaju sve dok operater ne konfigurira dopuštenja.
Kad završite, zaustavite HTTP poslužitelj kombinacijom Ctrl+C.

Za uv postavite `UV_PROJECT_ENVIRONMENT` na kratku namjensku putanju, primjerice
`$env:TEMP\mcp10-github-uv`. Za primijenjeno transitive rješenje pokrenite
`uv sync --frozen --extra dev
--python 3.13.17`, a zatim `uv run --frozen python src/__init__.py http`.
Pogledajte napomene za postavljanje i platforme u modulu [modula](../../../README.md#install-and-test-the-complete-module).

## Odobravanje određenog tijeka rada

Zaustavite poslužitelj prije promjene njegova okruženja. U vlastitom terminalu
odaberite namjenski postojeći radni prostor koji nije radna kopija nastavnog materijala.
Upotrijebite HTTPS repozitorij GitHuba za koji imate ovlaštenje za čitanje:

```powershell
$env:MCP_WORKSPACE = "C:\mcp-workshop"
$env:MCP_ALLOWED_REPOSITORIES = "https://github.com/YOUR-OWNER/YOUR-REPOSITORY"
# Optional, only after approving desktop launches:
$env:MCP_ALLOW_EDITOR = "1"
$env:MCP_VSCODE_EXE = "C:\PATH-TO-TRUSTED-VSCODE\Code.exe"
& $python .\src\__init__.py http
```

Najprije sami izradite `C:\mcp-workshop` ; poslužitelj neće odabrati radni prostor
na macOS-u/Linuxu upotrijebite apsolutnu izvornu putanju do izvršne datoteke VS Codea, a ne
omotnicu ljuske. Izdanje Insiders koristi `MCP_VSCODE_INSIDERS_EXE` i argument
`use_insiders: true` alata.

| Alat | Argumenti | Uspješan strukturirani rezultat |
| --- | --- | --- |
| `git_clone_repo` | `repo_url`, `target_folder` | Mapa i URL |
| `open_in_vscode` | `folder_path`, `use_insiders` | Mapa i uređivač |

Za kloniranje upotrijebite točan URL s popisa dopuštenih adresa i novu relativnu ciljnu mapu.
Pokretanje uređivača zahtijeva postojeću relativnu mapu i neobavezni `use_insiders`.
Može se odvojiti zarezima više odobrenih URL-ova repozitorija. Nisu dopušteni zamjenski znakovi,
vjerodajnice u URL-ovima, lokalni Git URL-ovi ni proizvoljni hostovi.
Podmoduli se ne kloniraju rekurzivno. Putanje mapa moraju se u cijelosti nalaziti
unutar radnog prostora. Nemojte neprovjerenim lokalnim korisnicima dati pristup za pisanje u taj
radni prostor: provjere putanja ne štite od istodobnih promjena datotečnog sustava.

Najprije testirajte otkrivanje alata i ponašanje pri odbijanju pomoću
[zajedničkih uputa za Inspector](../../../inspector/README.md). Stvarno kloniranje
zahtijeva odobrenje operatera i pristup mreži. Rezultat alata koji potvrđuje pokretanje uređivača
ne dokazuje da se njegovo grafičko sučelje prikazalo ni da je projekt pouzdan.
Pregledajte klonirani kod i upotrijebite VS Code Workspace Trust prije nego što omogućite proširenja,
zadatke ili skripte projekta.

## Otklanjanje pogrešaka i testiranje

Zaustavite poslužitelj i pokrenite ga pod debugpyjem:

```powershell
& $python -m debugpy --listen 127.0.0.1:5678 --wait-for-client `
    .\src\__init__.py http
```

U VS Codeu odaberite okruženje i povežite se s priključkom 5678 pomoću Python Debuggera.
Zasebno povežite MCP klijent; ne postoji automatski profil za pokretanje Toolkita.

Da biste isprobali alate bez vanjskih radnji na GitHubu ili radnoj površini, upotrijebite
[okruženje za provjeru valjanosti u korijenu modula](../../../README.md#install-and-test-the-complete-module).
Iz direktorija modula:

```powershell
& $python -m pytest -q tests\test_tools.py tests\test_protocol.py
```

Testovi upotrebljavaju privremeni Git repozitorij, zabilježeni proces uređivača i stvarno
usmjeravanje poziva MCP alatima. Ne kloniraju repozitorij s GitHuba, ne mijenjaju radnu kopiju nastavnog materijala
niti pokreću stvarni uređivač.

## Ograničenja za produkcijsku upotrebu

HTTP se veže na loopback uz točan popis dopuštenih vrijednosti za zaglavlje Host/i zaglavlje Origin. Postavite `PORT` da biste ga promijenili
i ažurirajte sve URL-ove klijenata. Nemojte javno izložiti neautentificirani poslužitelj.
Za stolna računala prednost dajte stdio sučelju. Produkcijska upotreba zahtijeva
[kontrole za autorizaciju i izolaciju](../../../README.md#connect-and-deploy-safely)
opisane u pregledu modula.

## Otklanjanje poteškoća

- Ako se kloniranje odbije, provjerite podudara li se URL točno sa stavkom u
  `MCP_ALLOWED_REPOSITORIES`, kao i postoji li `MCP_WORKSPACE` . Ponovno pokrenite
  poslužitelj nakon promjene varijabli okruženja.
- Ako cilj već postoji, odaberite drugu relativnu mapu. Nakon
  vremenskog ograničenja pregledajte eventualnu djelomičnu ciljnu mapu prije ponovnog pokušaja.
- Ako se pokretanje uređivača odbije, provjerite svoje odobrenje, `MCP_ALLOW_EDITOR`,
  izvornu putanju do izvršne datoteke i postojeću mapu. Pokušaj pokretanja
  ne dokazuje da se prozor uređivača otvorio.
- Ako je priključak 3001 zauzet, zaustavite drugi poslužitelj ili postavite `PORT` i ažurirajte URL
  klijenta.

Povratak na [Lab 4](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->