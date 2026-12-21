# Utilizarea serverelor MCP în aplicația GitHub Copilot

Această lecție vizează [specificația MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Anterior:** [Prezentare generală a modulului 12](../README.md)

**Nivel:** Intermediar. **Durată:** 45–90 de minute, fără a include instalarea,
descărcarea dependențelor și configurarea resurselor în cloud.

Conectați un server de documentație și un calculator local la
[aplicația GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Aplicația este **gazda**: clientul său MCP se conectează la fiecare server și face disponibile instrumentele selectate
agentului. Un **instrument** este o operațiune oferită de un server, cum
ar fi adunarea a două numere. O simplă solicitare nu dovedește că a fost rulat un instrument; inspectați
apelul instrumentului și rezultatul acestuia.

Exercițiile folosesc două modalități de comunicare, numite **transporturi**. HTTP se conectează
la un punct terminal de rețea sau URL. Cu **stdio**, aplicația pornește un proces de server local
și schimbă mesaje prin intrarea și ieșirea standard ale procesului.

## Obiective de învățare

- Găsiți și gestionați serverele MCP în aplicație.
- Conectați un server de documentație găzduit și verificați rezultatele instrumentelor sale.
- Înregistrați un server stdio local cu un executabil și argumente.
- Deosebiți setările de transport, autentificarea și compatibilitatea protocolului.

## Înainte de a începe

Ai nevoie de [aplicația GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
de un cont conectat, autorizat să o utilizeze, și de permisiunea de a adăuga servere MCP.
Exercițiul Microsoft Learn necesită acces la internet. Exercițiul cu calculatorul
necesită o sesiune locală, o clonă a acestui depozit și CPython 3.13.17.
Nu sunt necesare resurse cloud și chei API.

Pentru exercițiul local, creați un mediu virtual și instalați
[dependențele exemplului de calculator](../../03-GettingStarted/samples/python/README.md).
Este posibil ca aplicația să nu moștenească mediul activat în terminal sau directorul de lucru
așa că notați căile absolute către executabilul Python al acesteia și către
`mcp_calculator_server.py`.

Pașii urmează [instrucțiunile de personalizare a aplicației](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Capturile de ecran prezintă un aspect mai vechi. Interfața actuală a aplicației și conexiunea sa
la aceste servere nu au fost testate aici, așadar etichetele și solicitările pot fi diferite.
Dacă politica organizației vă împiedică să continuați, cereți ajutorul administratorului.

## Pasul 1: Găsiți comenzile MCP

1. În bara laterală a aplicației, selectați **Personalizare**, apoi **MCP**.
2. Răsfoiți serverele disponibile sau alegeți opțiunea de a adăuga un server personalizat.
3. Pentru a gestiona un server deja instalat, deschideți **Instalate**.

Serverele MCP configurate la nivel de depozit și prin CLI sunt, de asemenea, disponibile în aplicație,
conform instrucțiunilor oficiale. Verificați domeniul configurației înainte de
a o modifica: o instalare personală și un server definit în depozit nu sunt aceeași
setare. Nu copiați setările VS Code în aplicație și nu presupuneți că fiecare client
folosește aceeași schemă de configurare.

Verifică editorul, sursa, accesul solicitat și comanda de lansare a serverului
înainte de instalare. Un server local execută cod pe mașina de pe care este lansat.
Activează numai instrumentele necesare exercițiului și verifică permisiunile acestora înainte de
a permite executarea. Nu presupune că adăugarea unui server acordă acces nerestricționat
sau că fiecare versiune a aplicației necesită repornirea; verifică starea serverului și, dacă trebuie reîncărcat, urmează
instrucțiunile.

## Pasul 2: Conectați Microsoft Learn

Serverul [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
caută documentația oficială și preia articole și exemple de cod. Endpointul său
publicat utilizează Streamable HTTP și nu necesită autentificare.
Streamable HTTP poate returna un răspuns sub forma unui flux de evenimente. Evenimentele trimise de server
(SSE) este formatul utilizat pentru un astfel de flux; transportul SSE mai vechi este o
opțiune separată.

1. În **Personalizați** > **MCP**, căutați Microsoft Learn. Dacă este listat, selectați
   elementul și examinați solicitările de instalare. Dacă nu este listat, adăugați un
   server folosind aceste valori:

   | Setare | Valoare |
   | --- | --- |
   | Nume | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), nu transportul SSE vechi |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentificare | Niciuna; nu adăugați acreditări |

2. Confirmați endpointul și finalizați instalarea. În **Instalate**, examinați
   starea conexiunii și orice eroare raportată.
3. Într-un chat în care serverul este disponibil, trimiteți:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Examinați invocarea instrumentului, argumentele acestuia și documentația returnată
   linkurile. Un răspuns al modelului fără un rezultat al instrumentului nu dovedește că
   această conexiune a funcționat. Dacă instrumentul nu este disponibil, examinați starea serverului,
   restricțiile de politică și erorile, în loc să considerați răspunsul drept o reușită.

Endpointul a returnat rezultate folosind versiunea veche a `2025-03-26` reviziei.
Suportul său pentru `2026-07-28` nu a fost stabilit; o căutare reușită
nu stabilește ce revizie a folosit aplicația dvs.

Deschiderea endpointului într-un browser nu este un test MCP. Documentația Learn
menționează că accesarea din browser poate returna HTTP 405. O conexiune eșuată nu constituie un
motiv pentru a dezactiva verificarea TLS sau a adăuga acreditări la acest endpoint public.

## Pasul 3: Conectați-vă propriul server stdio

Folosiți [calculatorul Python](../../03-GettingStarted/samples/python/README.md).
Acesta oferă `add`, `subtract`, `multiply`, și `divide`, și nu necesită o cheie API
sau o bază de date.

1. Într-un terminal, navigați la `03-GettingStarted/samples/python` din copia clonată,
   activați mediul virtual descris în README-ul exemplului și rulați:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Aceleași comenzi funcționează pe macOS și Linux după activarea mediului.
   Așteptați-vă la `1 passed`. Testul pornește calculatorul cu argumentul Python `-u` , o opțiune
   pentru ieșire fără buffering. Verifică calculatorul prin stdio, nu conexiunea sa
   la aplicație. Remediați problemele legate de dependențe sau testare înainte de a continua.
2. În **Personalizare** > **MCP**, adăugați un server personalizat cu următoarele setări.
   Denumirile exacte ale câmpurilor depind de versiunea aplicației; captura de ecran mai veche de mai jos
   numește transportul stdio **Local**.

   | Setare | Valoare |
   | --- | --- |
   | Nume | `Calculator` |
   | Transport | stdio (Local), nu HTTP sau vechiul SSE |
   | Comandă | Calea absolută către executabilul Python din mediul virtual |
   | Argumente | `-u`, apoi calea absolută către `mcp_calculator_server.py`, ca două argumente |
   | Variabile de mediu | Niciuna necesară pentru acest exemplu |

   De exemplu, în Windows, comanda ar putea fi
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   iar argumentul pentru script ar putea fi
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Înlocuiți-le pe ambele cu căile reale. Dacă o cale conține spații, păstrați
   executabilul separat de argumentele sale. Introduceți `-u` înaintea căii către script,
   și păstrați calea către script ca un singur argument, respectând regulile formularului pentru introducerea
   argumentelor. Astfel, procesul serverului aplicației este configurat separat de test.

   ![Captură de ecran a unui formular mai vechi pentru un server personalizat, cu transportul Local, comanda, argumentele și variabilele de mediu.](../../../../translated_images/ro/config-stdio.7f605ca4d41a23a1.webp)

   Substituenții pentru serverul de fișiere din captura de ecran nu sunt valori pentru acest
   exercițiu cu calculatorul. Gazda pornește procesul stdio; nu porniți un
   ascultător HTTP separat și nu introduceți un URL. În afara Windows, selectați executabilul Python din mediul virtual
   pentru sistemul de operare respectiv.

3. Salvați configurația și verificați starea serverului și instrumentele expuse.
4. Într-un chat în care serverul este disponibil, trimiteți:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Confirmați că `add` apelarea a fost efectiv executată cu acele argumente și a
   returnat `8`. Opțional, repetați cu `divide`, folosind `a=10` și `b=0`, pentru a
   inspecta eroarea instrumentului, în loc să o interpretați ca pe un rezultat valid.

Pentru stdio, stdout transportă mesajele MCP. Diagnosticele serverului trebuie trimise pe stderr
în schimb. Un proces care așteaptă date de intrare MCP într-un terminal nu dovedește nici eșecul, nici
succesul; folosiți un client MCP pentru a verifica descoperirea, listarea și invocarea.

Conexiunea dintre aplicație și calculator și modul de afișare a erorilor nu au fost
testate aici. Testul autonom nu stabilește ce versiune va folosi aplicația ta
instalată.

## Pasul 4: Configurați autentificarea și variabilele de mediu

Pentru un server HTTP care necesită autentificare, urmați indicațiile furnizorului său privind
instrucțiunile. Preferați fluxul de autentificare OAuth acceptat de gazdă atunci când furnizorul
necesită OAuth, un protocol pentru acordarea accesului limitat la un serviciu. Un ID OAuth pentru
client identifică un client; nu este un token de acces
iar introducerea lui singură nu finalizează autorizarea.

Dacă un furnizor solicită în mod explicit un antet pentru cheia API, introduceți-o numai în
configurația serverului prevăzută în acest scop și confirmați cum o stochează gazda. Nu lipiți
tokenuri în solicitări, capturi de ecran, cod sursă sau configurații partajate. Folosiți
HTTPS pentru endpointurile la distanță; mențineți orice listener HTTP de dezvoltare legat de
interfața loopback de pe mașina pe care rulează clientul.

![Captură de ecran a unui formular mai vechi de server HTTP, care afișează URL-ul, antetele și un câmp opțional pentru ID-ul clientului OAuth.](../../../../translated_images/ro/config-http.b30537274d2c549a.webp)

Această formă mai veche ilustrează câmpuri specifice transportului, nu suportul verificat
pentru fluxul OAuth al fiecărui furnizor. Stocarea acreditărilor, înregistrarea OAuth,
reîmprospătarea tokenurilor și conexiunile autentificate nu au fost testate aici.

Pentru stdio, furnizați variabilele de mediu necesare procesului copil în loc să
introduceți secretele în argumentele comenzii. Nu presupuneți că variabile arbitrare
dintr-un shell interactiv sunt moștenite. Calculatorul nu necesită secrete.
Verificați permisiunile unui server chiar și atunci când nu sunt necesare acreditări.

## Verificați separat compatibilitatea protocolului

Această [specificație MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
este baza de referință, nu o afirmație generală despre fiecare gazdă și serviciu extern.

- [Versionare](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  fiecare solicitare modernă poartă metadate de protocol; nu există un `initialize`
  handshake. Serverele implementează `server/discover`, pe care clienții le pot folosi pentru a
  afla versiunile și capabilitățile acceptate.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  solicitările folosesc POST, antete pentru versiune și metodă, precum și metadate de solicitare corespunzătoare.
  `tools/call` necesită, de asemenea `Mcp-Name`. Sesiunile de protocol și vechiul flux GET SSE
  sunt eliminate. Răspunsul la o solicitare poate fi în continuare un flux SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  un proces copil local comunică prin stdin și stdout. Selectarea stdio
  nu selectează de la sine protocolul modern.

Vechea **SSE** opțiune de transport nu este același lucru cu un răspuns SSE la o
solicitare Streamable HTTP. Folosiți-o doar atunci când vă conectați intenționat la un serviciu vechi
cu un client compatibil. Înregistrați orice conexiune veche ca legacy,
nu ca dovadă de compatibilitate modernă.

Testul independent al calculatorului verifică descoperirea modernă și apelurile; nu
dovedește ce revizie a selectat aplicația. Pentru propria conexiune, înregistrați datele gazdei
despre build, versiunea serverului, transportul, revizia de protocol observată, argumentele instrumentului,
și rezultatul sau eroarea. Versiunile SDK și un indicator verde de conexiune nu sunt dovezi ale comunicației efective
pe fir.

## Depanare

| Simptom | Ce trebuie verificat |
| --- | --- |
| Microsoft Learn nu este listat | Adăugați-l ca server HTTP personalizat folosind URL-ul de mai sus; verificați politica organizației și accesul la rețea. |
| Calculatorul nu pornește | Verificați căile absolute către Python și script, transportul stdio selectat și dacă dependențele sunt instalate în acel mediu Python. Rulați din nou comanda pytest. |
| Testul calculatorului expiră la `server/discover` | Verificați versiunile Python și SDK și repetați testul. Testul pornește serverul cu `-u`; dacă tot nu funcționează, înregistrați eroarea în loc să presupuneți că conexiunea funcționează. |
| Conexiunea aplicației la calculator expiră | Verificați că `-u` precedă calea scriptului în argumentele serverului din aplicație. Dacă conexiunea tot nu funcționează, verificați starea serverului și eroarea. |
| Instrumentul nu este disponibil în chat | Verificați starea serverului și instrumentele activate în **Instalate**, apoi analizați eventualele solicitări de permisiune sau erori. Confirmați că chatul folosește mediul în care serverul este disponibil. |
| Un răspuns nu conține niciun apel de instrument | Solicitați explicit instrumentul numit și verificați invocarea. Nu considerați un răspuns fără asistența instrumentului drept o conexiune reușită. |
| Împărțirea la zero returnează o eroare | Acest lucru este de așteptat: exemplul respinge un divizor egal cu zero. Încercați un divizor diferit de zero pentru a obține un rezultat reușit. |

Nu dezactivați verificarea TLS și nu partajați acreditările pentru a ocoli o eroare.

## Rezumat

Ați învățat cum să configurați un server HTTP găzduit și un server stdio local,
apoi să distingeți un apel real al unui instrument de un răspuns neverificat. Păstrați
autentificarea, permisiunile instrumentelor și compatibilitatea protocolului ca verificări separate
atunci când vă conectați propriile servicii.

Ca verificare finală, explicați de ce un rezultat reușit `add` nu dovedește că aplicația
a folosit `2026-07-28`: o conexiune legacy compatibilă ar putea produce același rezultat.
Când ați terminat, dezactivați sau eliminați serverul calculatorului din **Personalizare** >
**Instalat** dacă nu mai aveți nevoie de el.

Reveniți la [prezentarea generală a modulului](../README.md#finish-the-journey) pentru a alege
un proiect nou sau a împărtăși ceea ce ați învățat.

## Resurse suplimentare

- [Personalizați aplicația GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referință pentru configurarea depozitului aplicației](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Folosește `.github/github-app.yml` pentru setările depozitului aplicației; nu presupuneți că este
  o schemă de configurare a unui server MCP.
- [Serverul MCP Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Canale de comunicare ale comunității MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->