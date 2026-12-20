# 📘 Soluzione dell'esercizio: estendere il server MCP della calcolatrice con uno strumento per la radice quadrata

Questa lezione è basata su [specifica MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Completa prima l' [esercizio Foundry Toolkit](../README.md) . Il frammento Python
qui sotto estende un server per calcolatrice; non è un'applicazione completa
finché non aggiungi un blocco di avvio.

## Cosa imparerai

Registrare uno strumento per la radice quadrata e gestire gli input negativi.

## Prerequisiti

Usa Python 3.13.17 e l'ambiente descritto nella
[configurazione della calcolatrice Python](../../samples/python/README.md).

## Panoramica
In questo esercizio hai potenziato il tuo server MCP della calcolatrice aggiungendo un nuovo strumento che calcola la radice quadrata di un numero. Questa aggiunta permette al tuo agente IA di gestire richieste matematiche più avanzate, come «Qual è la radice quadrata di 16?» o «Calcola √49», usando prompt in linguaggio naturale.

## 🛠️ Implementazione dello strumento per la radice quadrata
Per aggiungere questa funzionalità, hai definito una nuova funzione strumento nel file server.py. Ecco l'implementazione:

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

Per eseguire questo esempio come server stdio, salva il codice come `server.py` e aggiungi:

```python
if __name__ == "__main__":
    server.run()
```

Usa la [configurazione della calcolatrice Python](../../samples/python/README.md) per creare un
ambiente virtuale e installare l'SDK con versione bloccata. Avvia `python server.py` dalla
directory che contiene il tuo file. Attende un client MCP sullo standard
input; non apre una pagina web.

## 🔍 Come funziona

- **Importa il `math` modulo**: Per eseguire operazioni matematiche che vanno oltre l'aritmetica di base, Python mette a disposizione il modulo `math` integrato. Questo modulo include una varietà di funzioni e costanti matematiche. Importandolo con `import math`, ottieni accesso a funzioni come `math.sqrt()`, che calcola la radice quadrata di un numero.
- **Definizione della funzione**: Il `@server.tool()` decoratore registra la funzione `sqrt` come strumento accessibile al tuo agente IA.
- **Parametro di input**: La funzione accetta un singolo argomento `a` di tipo `float`.
- **Gestione degli errori**: Se `a` è negativo, la funzione genera un `ToolError`
  invece di chiamare `math.sqrt()` con un valore non supportato. Esamina il risultato dello
  strumento nel tuo client per vedere come viene presentato l'errore.
- **Valore restituito**: Per gli input non negativi, la funzione restituisce la radice quadrata di `a` usando il metodo `math.sqrt()` integrato di Python.

## 🔄 Riavvio del server
Dopo aver aggiunto il nuovo strumento `sqrt` , è essenziale riavviare il server MCP affinché l'agente riconosca e possa usare la nuova funzionalità.

## 💬 Prompt di esempio per provare il nuovo strumento
Ecco alcuni prompt in linguaggio naturale che puoi usare per provare la funzionalità di radice quadrata:

- «Qual è la radice quadrata di 25?»
- «Calcola la radice quadrata di 81.»
- «Trova la radice quadrata di 0.»
- «Qual è la radice quadrata di 2,25?»

L'agente potrebbe decidere di richiamare `sqrt`; esamina i dettagli della chiamata allo strumento per verificare.
Ad esempio, `sqrt(25)` restituisce `5.0`; un input negativo genera `ToolError`.

## Risoluzione dei problemi

Se il client non rileva `sqrt`, riavvia il server dopo aver salvato le modifiche
e verifica che il client avvii la versione aggiornata del server `server.py`.

## Verifica la tua comprensione

Cosa succede se `sqrt` riceve un numero negativo? Genera `ToolError`
invece di restituire un risultato numerico.

## ✅ Riepilogo
Completando questo esercizio, hai:

- Esteso il tuo server MCP della calcolatrice con un nuovo strumento per la `sqrt` .
- Permesso al tuo agente IA di eseguire calcoli di radici quadrate tramite prompt in linguaggio naturale.
- Fatto pratica nell'aggiungere nuovi strumenti e riavviare il server per integrare altre funzionalità.

Sentiti libero di sperimentare aggiungendo altri strumenti matematici, come l'elevamento a potenza o le funzioni logaritmiche, per continuare a potenziare le capacità del tuo agente!

## Prossimi passi

Torna alla lezione del [Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->