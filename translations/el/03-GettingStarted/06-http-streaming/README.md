# HTTP με δυνατότητα ροής μέσω Model Context Protocol (MCP)

Αυτό το μάθημα αφορά την [προδιαγραφή MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Επίπεδο:** Αρχάριοι. **Εκτιμώμενος χρόνος:** 45–90 λεπτά, χωρίς τον χρόνο εγκατάστασης.
**Προαπαιτούμενο:** [μεταφορά stdio](../05-stdio-server/README.md) και
βασική εξοικείωση με το HTTP.

**Διαδρομή:** [Προηγούμενο: μεταφορά stdio](../05-stdio-server/README.md) |
[Επόμενο: MCP Inspector](../13-mcp-inspector/README.md).

Αυτό το μάθημα παρουσιάζει τη ροή δεδομένων με το Streamable HTTP. Τα τοπικά παραδείγματα χρησιμοποιούν
HTTP μέσω loopback· μια απομακρυσμένη εγκατάσταση χρειάζεται HTTPS και κατάλληλη εξουσιοδότηση
καθώς και ελέγχους δικτύου. Θα εξερευνήσετε τις μεταφορές, τις ειδοποιήσεις προόδου και
τη μετάβαση από την παλαιότερη μεταφορά HTTP+SSE.

## Τι θα μάθετε

- Να επιλέγετε μεταξύ stdio και Streamable HTTP για μια εγκατάσταση.
- Να εξηγείτε τις ειδοποιήσεις προόδου που αφορούν συγκεκριμένο αίτημα.
- Να εκτελείτε ένα τοπικό παράδειγμα HTTP και να εντοπίζετε τους ελέγχους που απαιτούνται για απομακρυσμένη εγκατάσταση.

> [!NOTE]
> Οι λύσεις που περιλαμβάνονται στο αποθετήριο στοχεύουν στην **Προδιαγραφή MCP `2026-07-28`**.
> Τα τρέχοντα αιτήματα Streamable HTTP είναι αυτοτελή
> αιτήματα POST με `MCP-Protocol-Version` και `Mcp-Method` κεφαλίδες, καθώς και
> `Mcp-Name` όπου απαιτείται. Δείτε το
> [Τι άλλαξε στο MCP: Η προδιαγραφή 2026-07-28](../../01-CoreConcepts/mcp-2026-07-28.md)
> πριν χρησιμοποιήσετε αυτά τα παραδείγματα σε μια νέα υλοποίηση.

## Μηχανισμοί μεταφοράς και ροή δεδομένων στο MCP

Αυτή η ενότητα εξετάζει τους διάφορους μηχανισμούς μεταφοράς που είναι διαθέσιμοι στο MCP και τον ρόλο τους στην υποστήριξη δυνατοτήτων ροής δεδομένων για επικοινωνία σε πραγματικό χρόνο μεταξύ πελατών και διακομιστών.

### Τι είναι ένας μηχανισμός μεταφοράς;

Ένας μηχανισμός μεταφοράς καθορίζει τον τρόπο ανταλλαγής δεδομένων μεταξύ του πελάτη και του διακομιστή. Το MCP υποστηρίζει πολλούς τύπους μεταφοράς, ώστε να καλύπτει διαφορετικά περιβάλλοντα και απαιτήσεις:

- **stdio**: Τυπική είσοδος/και έξοδος, κατάλληλη για τοπικά εργαλεία και εργαλεία CLI. Απλή, αλλά ακατάλληλη για τον ιστό ή το cloud.
- **HTTP+SSE**: Η παλαιότερη απομακρυσμένη μεταφορά, που έχει καταργηθεί στο MCP `2025-03-26`
    και έχει αντικατασταθεί από το Streamable HTTP. Μην τη χρησιμοποιείτε σε νέες υλοποιήσεις.
- **Streamable HTTP**: Σύγχρονη μεταφορά ροής δεδομένων μέσω HTTP, με υποστήριξη ειδοποιήσεων και καλύτερη επεκτασιμότητα. Συνιστάται για τα περισσότερα σενάρια παραγωγής και cloud.

### Πίνακας σύγκρισης

Ρίξτε μια ματιά στον παρακάτω πίνακα σύγκρισης για να κατανοήσετε τις διαφορές μεταξύ αυτών των μηχανισμών μεταφοράς:

| Μεταφορά | Κατάσταση | Ειδοποιήσεις | Συνήθης χρήση |
|---|---|---|---|
| stdio | Τρέχουσα | Ναι | Τοπικές υποδιεργασίες |
| HTTP+SSE | Καταργημένη | Ναι | Παλαιότερες απομακρυσμένες υλοποιήσεις |
| Streamable HTTP | Τρέχουσα | Ναι | Απομακρυσμένοι διακομιστές και διακομιστές cloud |

> **Συμβουλή:** Η επιλογή της κατάλληλης μεταφοράς επηρεάζει την απόδοση, την επεκτασιμότητα και την εμπειρία χρήστη. **Το Streamable HTTP** συνιστάται για σύγχρονες, επεκτάσιμες εφαρμογές, έτοιμες για το cloud.

Οι τυπικές μεταφορές είναι οι stdio και Streamable HTTP. Το HTTP+SSE εμφανίζεται μόνο σε
παλαιότερα παραδείγματα.

## Ροή δεδομένων: έννοιες και κίνητρα

Η κατανόηση των θεμελιωδών εννοιών και των κινήτρων πίσω από τη ροή δεδομένων είναι απαραίτητη για την υλοποίηση αποτελεσματικών συστημάτων επικοινωνίας σε πραγματικό χρόνο.

**Η ροή δεδομένων** είναι μια τεχνική στον προγραμματισμό δικτύων που επιτρέπει την αποστολή και λήψη δεδομένων σε μικρά, διαχειρίσιμα τμήματα ή ως ακολουθία συμβάντων, αντί να περιμένουμε να είναι έτοιμη ολόκληρη η απόκριση. Είναι ιδιαίτερα χρήσιμη για:

- Μεγάλα αρχεία ή σύνολα δεδομένων.
- Ενημερώσεις σε πραγματικό χρόνο (π.χ. συνομιλία, γραμμές προόδου).
- Χρονοβόρους υπολογισμούς, όταν θέλετε να ενημερώνετε τον χρήστη.

Ακολουθούν όσα πρέπει να γνωρίζετε για τη ροή δεδομένων σε γενικές γραμμές:

- Τα δεδομένα παραδίδονται σταδιακά, όχι όλα μαζί.
- Ο πελάτης μπορεί να επεξεργάζεται τα δεδομένα καθώς φτάνουν.
- Μειώνει την αντιληπτή καθυστέρηση και βελτιώνει την εμπειρία χρήστη.

### Γιατί να χρησιμοποιήσετε ροή δεδομένων;

Οι λόγοι χρήσης της ροής δεδομένων είναι οι εξής:

- Οι χρήστες λαμβάνουν άμεσα ανατροφοδότηση και όχι μόνο στο τέλος
- Επιτρέπει εφαρμογές πραγματικού χρόνου και αποκρίσιμες διεπαφές χρήστη
- Αποδοτικότερη χρήση των πόρων δικτύου και υπολογισμού

### Παράδειγμα: τρέχουσα ροή δεδομένων MCP και γενική ροή HTTP

Το παράδειγμα Python χρησιμοποιεί το τρέχον MCP. Η σύντομη σύγκριση με Java WebFlux
παρακάτω αφορά γενικό HTTP, **όχι υλοποίηση MCP**: το τελικό σημείο GET του
δεν υλοποιεί ανακάλυψη, εργαλεία ή μεταδεδομένα αιτημάτων. Για πλήρεις τρέχουσες
υλοποιήσεις MCP σε Java, χρησιμοποιήστε τον [οδηγό διακομιστή και πελάτη](solution/java/README.md),
ο οποίος αναφέρει την πρόοδο κατά τη διάρκεια μιας `calculate` κλήσης εργαλείου.

#### Python

**Διακομιστής (Python, με χρήση της επίσημης εφαρμογής HTTP του MCP):**

```python
"""Stateless MCP Streamable HTTP with request-scoped progress."""

import asyncio

from mcp.server import MCPServer
from mcp.server.mcpserver import Context
from mcp.server.transport_security import TransportSecuritySettings

mcp = MCPServer("File processing")
security = TransportSecuritySettings(
    enable_dns_rebinding_protection=True,
    allowed_hosts=["127.0.0.1:*", "localhost:*"],
    allowed_origins=["http://127.0.0.1:*", "http://localhost:*"],
)


@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}


app = mcp.streamable_http_app(
    stateless_http=True, transport_security=security, host="127.0.0.1",
)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
```

**Πελάτης (Python, με χρήση του επίσημου πελάτη MCP):**

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Ο διακομιστής αναφέρει τρεις ειδοποιήσεις προόδου πριν επιστρέψει ένα πλήρες
αποτέλεσμα εργαλείου. Το SDK διαχειρίζεται τη ροή απόκρισης POST και συσχετίζει τις ειδοποιήσεις προόδου
με την επανάκληση της κλήσης. Δεν απαιτείται `requests` ούτε εξάρτηση από το FastAPI.

#### Java

**Διακομιστής (Java, με χρήση Spring Boot και Server-Sent Events):**

```java
@RestController
public class CalculatorController {

    @GetMapping(value = "/calculate", produces = MediaType.TEXT_EVENT_STREAM_VALUE)
    public Flux<ServerSentEvent<String>> calculate(@RequestParam double a,
                                                   @RequestParam double b,
                                                   @RequestParam String op) {
        
        double result;
        switch (op) {
            case "add": result = a + b; break;
            case "sub": result = a - b; break;
            case "mul": result = a * b; break;
            case "div": result = b != 0 ? a / b : Double.NaN; break;
            default: result = Double.NaN;
        }

        return Flux.<ServerSentEvent<String>>just(
                    ServerSentEvent.<String>builder()
                        .event("info")
                        .data("Calculating: " + a + " " + op + " " + b)
                        .build(),
                    ServerSentEvent.<String>builder()
                        .event("result")
                        .data(String.valueOf(result))
                        .build()
                )
                .delayElements(Duration.ofSeconds(1));
    }
}
```

**Πελάτης (Java, με χρήση του Spring WebFlux WebClient):**

```java
@SpringBootApplication
public class CalculatorClientApplication implements CommandLineRunner {

    private final WebClient client = WebClient.builder()
            .baseUrl("http://localhost:8080")
            .build();

    @Override
    public void run(String... args) {
        client.get()
                .uri(uriBuilder -> uriBuilder
                        .path("/calculate")
                        .queryParam("a", 7)
                        .queryParam("b", 5)
                        .queryParam("op", "mul")
                        .build())
                .accept(MediaType.TEXT_EVENT_STREAM)
                .retrieve()
                .bodyToFlux(String.class)
                .doOnNext(System.out::println)
                .blockLast();
    }
}
```

**Σημειώσεις υλοποίησης Java:**

- Χρησιμοποιεί την αντιδραστική στοίβα του Spring Boot με `Flux` για ροή δεδομένων
- `ServerSentEvent` παρέχει δομημένη ροή συμβάντων με τύπους συμβάντων
- `WebClient` με `bodyToFlux()` επιτρέπει την αντιδραστική κατανάλωση ροής δεδομένων
- `delayElements()` προσομοιώνει χρόνο επεξεργασίας μεταξύ συμβάντων
- Τα συμβάντα μπορούν να έχουν τύπους (`info`, `result`) για καλύτερη διαχείριση από τον πελάτη

### Σύγκριση: κλασική ροή δεδομένων και ροή δεδομένων MCP

Οι διαφορές ανάμεσα στον «κλασικό» τρόπο λειτουργίας της ροής δεδομένων και στον τρόπο λειτουργίας της στο MCP παρουσιάζονται ως εξής:

| Δυνατότητα                | Κλασική ροή HTTP         | Ροή δεδομένων MCP (Ειδοποιήσεις)      |
|------------------------|-------------------------------|-------------------------------------|
| Κύρια απόκριση          | Σε τμήματα                       | Μία, στο τέλος                      |
| Ενημερώσεις προόδου       | Αποστέλλονται ως τμήματα δεδομένων           | Αποστέλλονται ως ειδοποιήσεις               |
| Απαιτήσεις πελάτη    | Πρέπει να επεξεργάζεται τη ροή           | Επανάκληση προόδου SDK ανά κλήση      |
| Περίπτωση χρήσης               | Μεγάλα αρχεία, ροές διακριτικών AI | Πρόοδος ανά αίτημα             |

### Συστάσεις

Επιλέξτε ένα γενικό τελικό σημείο HTTP, όπως η `/calculate`
σύγκριση Java, ή το MCP, ανάλογα με το συμβόλαιο του πελάτη. Ένα γενικό τελικό σημείο μπορεί να είναι κατάλληλο για
απλές ροές δεδομένων· οι ειδοποιήσεις προόδου MCP βοηθούν στην αναφορά της κατάστασης
χρονοβόρων κλήσεων εργαλείων, διατηρώντας χωριστό το τελικό αποτέλεσμα.

## Ροή δεδομένων στο MCP

Στο MCP, η τελική απόκριση του εργαλείου παραμένει ένα πλήρες αποτέλεσμα JSON-RPC.
Όσο εκτελείται ένα αίτημα, η ροή απόκρισής του μπορεί να μεταφέρει
`notifications/progress` μηνύματα που συσχετίζονται με το διακριτικό προόδου αυτού του αιτήματος.

### Πώς λειτουργεί

Το κύριο αποτέλεσμα εξακολουθεί να αποστέλλεται ως μία απόκριση. Ωστόσο, κατά την επεξεργασία μπορούν να αποστέλλονται χωριστά μηνύματα ειδοποίησης, ώστε να ενημερώνεται ο πελάτης σε πραγματικό χρόνο. Ο πελάτης πρέπει να μπορεί να χειρίζεται και να εμφανίζει αυτές τις ειδοποιήσεις.

### Άσκηση: κατανάλωση προόδου ανά αίτημα

Εκκινήστε τον [τοπικό διακομιστή Python](./solution/python/README.md). Αυτός ο πελάτης
χρησιμοποιεί το εργαλείο που περιλαμβάνεται στο αποθετήριο `process_files` αντί να υποθέτει ότι μια εξωτερική
φιλοξενούμενη υπηρεσία υποστηρίζει την τρέχουσα προδιαγραφή. Κανένα δεδομένο δεν φεύγει από τη loopback σύνδεση.

Με CPython 3.13.17 και ενεργοποιημένο εικονικό περιβάλλον, εγκαταστήστε το SDK:

```sh
python -m pip install "mcp==2.3.0"
```

Αποθηκεύστε το ως `progress_client.py` και εκτελέστε το `python progress_client.py`:

```python
"""Consume MCP progress on the POST response, without a legacy GET stream."""

import asyncio

from mcp import Client
from mcp.types import DiscoverResult


async def show_progress(progress: float, total: float | None, message: str | None) -> None:
    print(f"{progress}/{total}: {message}")


async def main() -> None:
    async with Client("http://127.0.0.1:8000/mcp", mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        result = await client.call_tool(
            "process_files", {"message": "hello"}, progress_callback=show_progress,
        )
        if result.is_error:
            raise RuntimeError(str(result.content))
        print(result.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
```

Αναμένετε τρεις αυξανόμενες ενημερώσεις προόδου και κατόπιν το πλήρες αποτέλεσμα του αρχείου.
Το σκριπτ ελέγχει το `is_error` επειδή ένα εργαλείο μπορεί να αποτύχει ακόμη κι όταν το HTTP λειτουργεί.
Η πρόοδος ανήκει σε αυτήν την απόκριση POST· δεν απαιτείται μόνιμη συνεδρία πρωτοκόλλου,
αυτόνομη ροή GET ή αναγνωριστικό συνεδρίας.

## Τι είναι μια ειδοποίηση;

Είπαμε «ειδοποίηση»· τι σημαίνει αυτό στο πλαίσιο του MCP;

Μια ειδοποίηση είναι ένα μήνυμα JSON-RPC που δεν έχει `id` και δεν
λαμβάνει απόκριση. Το MCP χρησιμοποιεί ειδοποιήσεις για πρόοδο, ακύρωση και
άλλα μονόδρομα συμβάντα.

Το MCP `2026-07-28` δεν διαθέτει χειραψία αρχικοποίησης ούτε
`notifications/initialized`. Το SDK αποστέλλει ανεξάρτητα μεταδεδομένα αιτήματος
σε κάθε λειτουργία.

Μια ειδοποίηση JSON μοιάζει ως εξής:

```json
{
  "jsonrpc": "2.0",
  "method": "notifications/progress",
  "params": {
    "progressToken": "request-42",
    "progress": 1,
    "total": 3,
    "message": "Processed file 1"
  }
}
```

Ο πελάτης παρέχει το διακριτικό προόδου στα μεταδεδομένα του αιτήματος που ξεκινά τη διαδικασία.
Χρησιμοποιείτε επανακλήσεις προόδου του SDK αντί να δημιουργείτε διακριτικά χειροκίνητα.
Η πρόοδος δεν είναι δίαυλος εκτός ζώνης: ανήκει στο ενεργό αίτημα.
Για διαγνωστικούς σκοπούς, χρησιμοποιήστε stderr με stdio ή δομημένη παρατηρησιμότητα, όπως
το OpenTelemetry, και όχι την καταργημένη δυνατότητα καταγραφής του πρωτοκόλλου.

## Υλοποίηση ειδοποιήσεων στο MCP

Για να υλοποιήσετε ειδοποιήσεις στο MCP, πρέπει να ρυθμίσετε τόσο την πλευρά του διακομιστή όσο και την πλευρά του πελάτη, ώστε να χειρίζονται ενημερώσεις σε πραγματικό χρόνο. Έτσι, η εφαρμογή σας μπορεί να παρέχει άμεση ανατροφοδότηση στους χρήστες κατά τη διάρκεια χρονοβόρων λειτουργιών.

### Πλευρά διακομιστή: αποστολή ειδοποιήσεων

Ας ξεκινήσουμε από την πλευρά του διακομιστή. Στο MCP ορίζετε εργαλεία που μπορούν να στέλνουν ειδοποιήσεις κατά την επεξεργασία αιτημάτων. Ο διακομιστής χρησιμοποιεί το αντικείμενο context (συνήθως `ctx`) για να στέλνει μηνύματα στον πελάτη.

#### Python

```python
from mcp.server.mcpserver import Context

@mcp.tool()
async def process_files(message: str, ctx: Context) -> dict[str, object]:
    """Simulate processing three files and stream increasing progress."""
    files = [f"file_{index}.txt" for index in range(1, 4)]
    for completed, name in enumerate(files, 1):
        await asyncio.sleep(0.05)
        await ctx.report_progress(completed, total=len(files), message=f"Processed {name}")
    return {"files": files, "message": message}
```

Το `process_files` εργαλείο αναφέρει την πρόοδο κατά την επεξεργασία αρχείων.
`ctx.report_progress(...)` στέλνει `notifications/progress`· δεν χρησιμοποιεί
την καταργημένη επανάκληση καταγραφής.

Διατηρήστε ενεργή τη ροή απόκρισης HTTP για την πρόοδο και δώστε ένα
`progress_callback` κατά την κλήση του εργαλείου. Ο διακομιστής που περιλαμβάνεται στο αποθετήριο εκτελείται ως εξής:

```python
# app was built with stateless_http=True and Host/Origin checks.
import uvicorn
uvicorn.run(app, host="127.0.0.1", port=8000)
```

#### .NET

```csharp
using System.ComponentModel;
using ModelContextProtocol;
using ModelContextProtocol.Server;

[McpServerToolType]
public sealed class FileTools
{
    [McpServerTool, Description("A tool that sends progress notifications")]
    public static async Task<string> ProcessFiles(
        string message,
        IProgress<ProgressNotificationValue> progress,
        CancellationToken cancellationToken)
    {
        for (int i = 1; i <= 3; i++)
        {
            progress.Report(new ProgressNotificationValue
            {
                Progress = i,
                Total = 3,
                Message = $"Processing file {i}/3..."
            });
            await Task.Delay(500, cancellationToken);
        }

        return $"Done: {message}";
    }
}
```

Σε αυτό το παράδειγμα .NET, το εργαλείο `ProcessFiles` επισημαίνεται με το χαρακτηριστικό `[McpServerTool]` και στέλνει τρεις ειδοποιήσεις προόδου στον πελάτη καθώς επεξεργάζεται κάθε αρχείο. Το SDK εισάγει αυτόματα την παράμετρο `IProgress<ProgressNotificationValue>` της παραμέτρου (δεν εμφανίζεται στο σχήμα εισόδου του εργαλείου), και κάθε κλήση `progress.Report(...)` στέλνει ένα μήνυμα `notifications/progress` στον πελάτη.

Για να ενεργοποιήσετε τις ειδοποιήσεις στον διακομιστή MCP .NET, βεβαιωθείτε ότι χρησιμοποιείτε τη μεταφορά Streamable HTTP από το πακέτο `ModelContextProtocol.AspNetCore` :

```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Configuration["AllowedHosts"] = "localhost;127.0.0.1;[::1]";
builder.WebHost.UseUrls("http://127.0.0.1:5000");

builder.Services
    .AddMcpServer()
    .WithHttpTransport(options => options.Stateless = true)
    .WithTools<FileTools>();

var app = builder.Build();
app.Use(async (context, next) =>
{
    var origin = context.Request.Headers.Origin;
    if (origin.Count > 0 &&
        (origin.Count != 1 || !string.Equals(origin[0],
            $"{context.Request.Scheme}://{context.Request.Host}", StringComparison.OrdinalIgnoreCase)))
    {
        context.Response.StatusCode = StatusCodes.Status403Forbidden;
        return;
    }
    await next(context);
});
app.MapMcp("/mcp");
app.Run();
```

### Πλευρά πελάτη: λήψη ειδοποιήσεων

Ο πελάτης πρέπει να υλοποιήσει έναν χειριστή μηνυμάτων που επεξεργάζεται και εμφανίζει τις ειδοποιήσεις καθώς φτάνουν.

#### Python

Στον [πελάτη της άσκησης](#exercise-consume-request-scoped-progress),
`show_progress` χειρίζεται την πρόοδο της κλήσης. Η ρητή ανακάλυψη μέσω wire εγκαθιστά
τις δυνατότητες του διακομιστή πριν από `call_tool`· το SDK συσχετίζει τις ενημερώσεις με
το αίτημα που τις ξεκίνησε.

#### .NET

```csharp
using ModelContextProtocol;
using ModelContextProtocol.Client;
using ModelContextProtocol.Protocol;

var transport = new HttpClientTransport(new()
{
    Endpoint = new Uri("http://127.0.0.1:5000/mcp")
});

await using var client = await McpClient.CreateAsync(transport,
    new McpClientOptions { ProtocolVersion = "2026-07-28" });

// Handle progress notifications as they arrive
var progress = new Progress<ProgressNotificationValue>(p =>
    Console.WriteLine($"NOTIFICATION: {p.Progress}/{p.Total} {p.Message}"));

var result = await client.CallToolAsync(
    "process_files",
    new Dictionary<string, object?> { ["message"] = "hello" },
    progress);

Console.WriteLine(result.Content.OfType<TextContentBlock>().First().Text);
```

Σε αυτό το παράδειγμα .NET, ο πελάτης παρέχει έναν χειριστή `IProgress<ProgressNotificationValue>`
στο `CallToolAsync`. Το SDK συνδέει ένα διακριτικό προόδου με το αίτημα
και δρομολογεί τα αντίστοιχα μηνύματα `notifications/progress` σε αυτόν τον χειριστή.
Ο προγραμματισμός των επανακλήσεων μπορεί να επηρεάσει το πότε εμφανίζεται η έξοδος. Για άλλους τύπους ειδοποιήσεων,
μπορείτε να καταχωρίσετε έναν χειριστή με `client.RegisterNotificationHandler(...)`.

Για το Streamable HTTP, διατηρήστε ενεργή τη ροή απόκρισης και δώστε μια επανάκληση προόδου
στο αίτημα. Το stdio υποστηρίζει επίσης ειδοποιήσεις.

## Ειδοποιήσεις προόδου και σενάρια

Αυτή η ενότητα εξηγεί την έννοια των ειδοποιήσεων προόδου στο MCP, τη σημασία τους και τον τρόπο υλοποίησής τους με το Streamable HTTP. Θα βρείτε επίσης μια πρακτική άσκηση για να εμπεδώσετε όσα μάθατε.

Οι ειδοποιήσεις προόδου είναι μηνύματα πραγματικού χρόνου που αποστέλλονται από τον διακομιστή στον πελάτη κατά τη διάρκεια χρονοβόρων λειτουργιών. Αντί να περιμένει να ολοκληρωθεί ολόκληρη η διαδικασία, ο διακομιστής ενημερώνει τον πελάτη για την τρέχουσα κατάσταση. Αυτό βελτιώνει τη διαφάνεια και την εμπειρία χρήστη και διευκολύνει τον εντοπισμό σφαλμάτων.

**Παράδειγμα:**

```text

"Processing document 1/10"
"Processing document 2/10"
...
"Processing complete!"

```

### Πώς να υλοποιήσετε ειδοποιήσεις προόδου

Δείτε πώς μπορείτε να υλοποιήσετε ειδοποιήσεις προόδου στο MCP:

- **Στον διακομιστή:** Χρησιμοποιήστε το `ctx.report_progress(progress, total, message)` καθώς
  επεξεργάζεται κάθε στοιχείο, πριν επιστρέψετε το τελικό αποτέλεσμα.
- **Στον πελάτη:** Υλοποιήστε έναν χειριστή μηνυμάτων που ακούει τις ειδοποιήσεις και τις εμφανίζει καθώς φτάνουν. Αυτός ο χειριστής διακρίνει τις ειδοποιήσεις από το τελικό αποτέλεσμα.

Η [άσκηση](#exercise-consume-request-scoped-progress) περιλαμβάνει έναν πλήρη πελάτη Python και συνδέσμους προς τον διακομιστή του.
πελάτη Python και συνδέσμους προς τον διακομιστή του.

## Ζητήματα ασφάλειας

Η ασφάλεια πρέπει να αποτελεί ύψιστη προτεραιότητα κατά την υλοποίηση οποιουδήποτε διακομιστή, ειδικά όταν χρησιμοποιούνται μεταφορές μέσω HTTP, όπως το Streamable HTTP στο MCP.

Κατά την υλοποίηση διακομιστών MCP με μεταφορές μέσω HTTP, η ασφάλεια είναι ζωτικής σημασίας και απαιτεί προσεκτική αντιμετώπιση πολλών διανυσμάτων επίθεσης και μηχανισμών προστασίας.

### Επισκόπηση

Η ασφάλεια είναι κρίσιμη όταν εκθέτετε διακομιστές MCP μέσω HTTP. Το Streamable HTTP δημιουργεί νέες επιφάνειες επίθεσης και απαιτεί προσεκτική ρύθμιση.

Ακολουθούν ορισμένα βασικά ζητήματα ασφάλειας:

- **Επικύρωση Host και Origin**: Επικυρώστε το host HTTP και οποιαδήποτε κεφαλίδα `Origin`
  απαιτείται από τη μεταφορά, ώστε να συμβάλετε στην προστασία από επαναδέσμευση DNS.
  Οι έλεγχοι Origin δεν αποτελούν έλεγχο ταυτότητας· οι πελάτες που δεν είναι φυλλομετρητές μπορούν να παραλείψουν την κεφαλίδα.
- **Σύνδεση σε loopback**: Για τοπική ανάπτυξη, συνδεθείτε σε μια διεύθυνση loopback,
  όπως `127.0.0.1` αντί για δημόσια διεπαφή.
- **Έλεγχος ταυτότητας**: Υλοποιήστε έλεγχο ταυτότητας (π.χ. κλειδιά API, OAuth) για εγκαταστάσεις παραγωγής.
- **CORS**: Ρυθμίστε την κοινή χρήση πόρων μεταξύ προελεύσεων (CORS) για να περιορίσετε την πρόσβαση.
- **HTTPS**: Χρησιμοποιείτε HTTPS στην παραγωγή για την κρυπτογράφηση της κίνησης.

### Βέλτιστες πρακτικές

Επιπλέον, ακολουθούν ορισμένες βέλτιστες πρακτικές για την ασφάλεια του διακομιστή ροής MCP:

- Μην εμπιστεύεστε ποτέ εισερχόμενα αιτήματα χωρίς επικύρωση.
- Παρακολουθείτε την πρόσβαση και τα σφάλματα χωρίς να καταγράφετε διαπιστευτήρια ή ευαίσθητα δεδομένα εισόδου.
- Ενημερώνετε τακτικά τις εξαρτήσεις για να διορθώνετε ευπάθειες ασφαλείας.

### Προκλήσεις

Κατά την υλοποίηση της ασφάλειας σε διακομιστές ροής MCP θα αντιμετωπίσετε ορισμένες προκλήσεις:

- Εξισορρόπηση της ασφάλειας με την ευκολία ανάπτυξης
- Διασφάλιση συμβατότητας με διάφορα περιβάλλοντα πελατών

## Μετάβαση από SSE σε Streamable HTTP

Για εφαρμογές που χρησιμοποιούν την παλαιού τύπου μεταφορά HTTP+SSE, μεταβείτε στο Streamable
HTTP. Τα Συμβάντα Αποστολής από Διακομιστή (SSE) παραμένουν μορφή απόκρισης στο Streamable HTTP.

### Γιατί να κάνετε αναβάθμιση;

Χρησιμοποιήστε το σύγχρονο Streamable HTTP για απομακρυσμένους διακομιστές MCP. Το SSE μπορεί ακόμη να κωδικοποιεί
την πρόοδο σε μια απόκριση POST· δεν αποτελεί λόγο για να διατηρήσετε την καταργημένη
αυτόνομη μεταφορά HTTP+SSE ή μια συνεδρία πρωτοκόλλου.

### Βήματα μετεγκατάστασης

Δείτε πώς να κάνετε μετεγκατάσταση από HTTP+SSE σε Streamable HTTP:

- **Ενημερώστε τον διακομιστή** ώστε να χρησιμοποιεί την εφαρμογή HTTP χωρίς κατάσταση που εμφανίζεται στην ενσωματωμένη λύση.
- **Καρφιτσώστε τον client** στην `2026-07-28` και ανακαλύψτε ρητά τις πραγματικές δυνατότητές του.
- **Επισυνάψτε μια συνάρτηση επανάκλησης προόδου** σε κάθε κλήση εργαλείου μεγάλης διάρκειας.
- **Ελέγξτε τη σύμβαση επικοινωνίας**: μεταδεδομένα αιτήματος, κεφαλίδες δρομολόγησης, πλήρη αποτελέσματα,
  σφάλματα μη υποστηριζόμενης έκδοσης και ελέγχους Host/και Origin.

### Διατήρηση συμβατότητας

Αυτά τα δείγματα απορρίπτουν τη διαπραγμάτευση παλαιού τύπου αντί να υποβαθμίζονται σιωπηρά.
Κάντε μετεγκατάσταση των clients και των διακομιστών ταυτόχρονα. Αν απαιτείται ξεχωριστό τελικό σημείο
συμβατότητας για παραγωγή, απομονώστε το και τεκμηριώστε πότε θα αποσυρθεί· δεν αποτελεί μέρος
αυτών των δειγμάτων που ακολουθούν τις τρέχουσες προδιαγραφές.

### Προκλήσεις

Φροντίστε να αντιμετωπίσετε τις ακόλουθες προκλήσεις κατά τη μετεγκατάσταση:

- Διασφάλιση ότι έχουν ενημερωθεί όλοι οι clients
- Αντιμετώπιση διαφορών στην παράδοση ειδοποιήσεων

### Εργασία: Δημιουργήστε τη δική σας εφαρμογή MCP με ροή δεδομένων

**Σενάριο:**
Δημιουργήστε έναν διακομιστή και έναν client MCP, όπου ο διακομιστής επεξεργάζεται μια λίστα στοιχείων (π.χ. αρχεία ή έγγραφα) και στέλνει μια ειδοποίηση για κάθε στοιχείο που επεξεργάζεται. Ο client θα πρέπει να εμφανίζει κάθε ειδοποίηση μόλις φτάνει.

**Βήματα:**

1. Υλοποιήστε ένα εργαλείο διακομιστή που επεξεργάζεται μια λίστα και στέλνει ειδοποιήσεις για κάθε στοιχείο.
2. Υλοποιήστε έναν client με συνάρτηση επανάκλησης προόδου για κάθε κλήση, ώστε να εμφανίζει τις ενημερώσεις.
3. Δοκιμάστε την υλοποίησή σας εκτελώντας τον διακομιστή και τον client και παρατηρώντας τις ειδοποιήσεις.

[Λύση](./solution/README.md)

## Σύνοψη

Το Streamable HTTP στέλνει αυτοτελή αιτήματα και μπορεί να επιστρέφει ειδοποιήσεις
προόδου όσο εκτελείται ένα αίτημα. Τα παραδείγματα τοπικού loopback χρειάζονται
πρόσθετους ελέγχους ασφαλείας πριν από την απομακρυσμένη ανάπτυξη.

## Ελέγξτε την κατανόησή σας

Πού φτάνουν οι ειδοποιήσεις προόδου που αφορούν συγκεκριμένο αίτημα; Στη ροή απόκρισης
του αιτήματος που τις παρήγαγε, πριν από την τελική απόκρισή του.

## Περαιτέρω ανάγνωση και επόμενα βήματα

Για να συνεχίσετε την ενασχόλησή σας με τη ροή δεδομένων MCP και να διευρύνετε τις γνώσεις σας, αυτή η ενότητα παρέχει πρόσθετους πόρους και προτεινόμενα επόμενα βήματα για τη δημιουργία πιο προηγμένων εφαρμογών.

### Περαιτέρω ανάγνωση

- [Microsoft: Ανάγνωση ροών αποκρίσεων HTTP στο .NET](https://learn.microsoft.com/dotnet/fundamentals/networking/http/httpclient#handle-an-http-response)
- [Microsoft: Συμβάντα αποστολής από διακομιστή (SSE)](https://learn.microsoft.com/azure/application-gateway/for-containers/server-sent-events?tabs=server-sent-events-gateway-api&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Microsoft: CORS στο ASP.NET Core](https://learn.microsoft.com/aspnet/core/security/cors?view=aspnetcore-8.0&WT.mc_id=%3Fwt.mc_id%3DMVP_452430)
- [Python requests: Αιτήματα με ροή δεδομένων](https://requests.readthedocs.io/en/latest/user/advanced/#streaming-requests)

### Επόμενα βήματα

- Δοκιμάστε να δημιουργήσετε πιο προηγμένα εργαλεία MCP που χρησιμοποιούν ροή δεδομένων για αναλύσεις σε πραγματικό χρόνο, συνομιλία ή συνεργατική επεξεργασία.
- Εξερευνήστε την ενσωμάτωση της ροής δεδομένων MCP με πλαίσια frontend (React, Vue κ.λπ.) για ζωντανές ενημερώσεις του περιβάλλοντος εργασίας.
- Επόμενο: [Εντοπισμός σφαλμάτων με το MCP Inspector](../13-mcp-inspector/README.md).
- Προαιρετικά: [Χρησιμοποιήστε το Microsoft Foundry Toolkit](../07-aitk/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Αποποίηση ευθυνών**:
Αυτό το έγγραφο έχει μεταφραστεί χρησιμοποιώντας την υπηρεσία μετάφρασης με τεχνητή νοημοσύνη [Co-op Translator](https://github.com/Azure/co-op-translator). Ενώ επιδιώκουμε την ακρίβεια, παρακαλούμε να έχετε υπόψη ότι οι αυτοματοποιημένες μεταφράσεις ενδέχεται να περιέχουν λάθη ή ανακρίβειες. Το πρωτότυπο έγγραφο στη μητρική του γλώσσα πρέπει να θεωρείται η αυθεντική πηγή. Για κρίσιμες πληροφορίες, συνιστάται επαγγελματική ανθρώπινη μετάφραση. Δεν φέρουμε ευθύνη για τυχόν παρεξηγήσεις ή λανθασμένες ερμηνείες που προκύπτουν από τη χρήση αυτής της μετάφρασης.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->