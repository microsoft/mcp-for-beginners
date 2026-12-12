# Exercițiu opțional: căutare locală de cod prin stdio

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Folosiți CPython **3.13.17** și **mcp==2.3.0**, ca în
[configurarea clientului Python](../README.md). Veți avea nevoie și de Git.

Creați un depozit Git temporar, selectați-l explicit și folosiți un client MCP
pentru a descoperi și apela un instrument local de căutare. Nu este nevoie de un cont în cloud.
După instalarea dependenței cu versiunea fixată, exercițiul nu necesită acces la rețea.

## Pregătirea unui depozit temporar

Din acest director, alegeți un **nou, gol** folder. Exemplele de mai jos creează un
folder numit `lookup-fixture` în directorul temporar al sistemului și copiază
doar exemplul inclus în pachet în el. Dacă această cale există deja, alegeți alta.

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

Clientul pornește `server.py` cu directorul selectat, trimite un mesaj real
`server/discover`, enumeră `find_symbol`și îl apelează pentru `parse_config`.
Rezultatul indică definiția sa la linia 1 și un apel la linia 6 în interiorul
`load_config`. Încercați să editați folderul temporar `example.py` și să rulați din nou clientul.
Când terminați, eliminați doar folderul temporar pe care l-ați creat.

## Înțelegerea limitelor

- Selectarea unui folder nu înseamnă izolarea într-un sandbox. Procesul serverului are permisiunile sistemului de
  operare ale utilizatorului care l-a lansat. Folosiți un folder temporar,
  inspectați orice server înainte de a-l rula și aplicați, dacă este necesar, izolarea la nivelul sistemului de operare.
- Acest exemplu citește doar `example.py` și nu creează un index sau o memorie cache.
  Alte servere locale de căutare a codului pot scrie indici sau memorii cache. `git init`
  el însuși scrie un `.git` director.
- Acest client nu se conectează la un model. Un client conectat la un model poate trimite
  liniile de cod sursă returnate furnizorului său. Verificați datele și permisiunile înainte de
  a activa o astfel de integrare; nu trimiteți secrete.
- Instrumentul analizează sintaxa Python fără a executa fișierul. Raportează apelurile directe
  la nume, nu un graf complet sau verificat al apelurilor: aliasurile, metodele,
  apelurile dinamice, importurile și comportamentul la execuție necesită o analiză separată.
  Apelurile din decoratorii și valorile implicite ale funcției sunt atribuite funcției incluzătoare
  sau domeniului modulului dacă nu există una. Citește cel mult 64 KiB
  și respinge un fișier cu legătură simbolică `example.py`.

Rulați [testele Python comune din Modulul 03](../../../../tests/python/README.md)
pentru a testa descoperirea, apelurile și tratarea erorilor. Ca exemplu comunitar,
[Sem](https://github.com/Ataraxy-Labs/sem) este un server open-source de căutare a codului
care aplică idei similare depozitelor reale. Nu este necesar și nu este
recomandat de acest exercițiu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->