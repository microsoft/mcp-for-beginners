# Exercițiu opțional: căutare locală în cod prin stdio

Lecția aceasta vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17** și **mcp==2.3.0**, ca în
[configurarea clientului Python](../README.md). Veți avea nevoie și de Git.

Creați un depozit Git de unică folosință, selectați-l explicit și folosiți un client MCP
pentru a descoperi și apela un instrument local de căutare. Nu este necesar niciun cont cloud.
După instalarea dependenței cu versiunea fixată, exercițiul nu necesită acces la rețea.

## Pregătiți un depozit de unică folosință

Din acest director, alegeți un **nou, gol** dosar. Exemplele de mai jos creează un
dosar numit `lookup-fixture` în directorul temporar al sistemului și copiază
doar exemplul inclus în el. Dacă acea cale există deja, alegeți alta.

PowerShell:

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS sau Linux:

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Clientul lansează `server.py` cu directorul selectat, trimite o cerere reală către
`server/discover`, enumeră `find_symbol`, apoi îl apelează pentru `parse_config`.
Rezultatul indică definiția acestuia pe linia 1 și un apel pe linia 6 din
`load_config`Încercați să editați `example.py` de unică folosință și să rulați din nou clientul.
Când ați terminat, eliminați doar dosarul de unică folosință pe care l-ați creat.

## Înțelegeți limitele

- Selectarea unui dosar nu înseamnă izolarea într-un sandbox. Procesul serverului are permisiunile de sistem de operare ale utilizatorului care l-a lansat.
  Folosiți un dosar de unică folosință, inspectați orice server înainte de a-l rula
  și aplicați, dacă este necesar, izolarea la nivelul sistemului de operare.
- Acest set de testare citește doar `example.py` și nu creează un index sau o memorie cache.
  Alte servere locale de căutare în cod pot scrie indexuri sau memorii cache. `git init`
  scrie el însuși un `.git` director.
- Acest client nu se conectează la un model. Un client conectat la un model poate trimite
  furnizorului său liniile de cod sursă returnate. Verificați datele și permisiunile înainte de
  a activa o astfel de integrare; nu trimiteți secrete.
- Instrumentul analizează sintaxa Python fără să execute fișierul. Raportează apelurile directe
  de nume, nu un graf complet sau verificat al apelurilor: aliasurile, metodele,
  apelurile dinamice, importurile și comportamentul în timpul execuției necesită o analiză separată.
  Apelurile din decoratorii și valorile implicite ale funcțiilor sunt atribuite funcției care le conține
  sau, dacă nu există una, la nivelul modulului. Citește cel mult 64 KiB
  și respinge o legătură simbolică `example.py`.

Rulați [testele Python comune din Modulul 03](../../../../tests/python/README.md)
pentru a testa descoperirea, apelurile și gestionarea erorilor. Ca exemplu comunitar,
[Sem](https://github.com/Ataraxy-Labs/sem) este un server open-source de căutare în cod
care aplică idei similare în depozite reale. Nu este necesar și nici
aprobat de acest exercițiu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->