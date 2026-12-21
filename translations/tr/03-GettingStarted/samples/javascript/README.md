# JavaScript hesap makinesi örneği

Bu ders şu spesifikasyonu hedef alır: [MCP spesifikasyonu 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bu hesap makinesi modüler SDK 2.4.0'ı ve modern, istek başına stdio'yu kullanır. Başlangıç
mesajları stderr'e gider; stdout, MCP JSON-RPC mesajları için ayrılmıştır. Şunu kullanın:
Node.js 26.14.0 LTS.

Bu isteğe bağlı örnek, [ilk sunucunuz](../../01-first-server/README.md).
dersine eşlik eder. Bir AI hizmeti veya API anahtarı olmadan yerel bir MCP istemcisine aritmetik araçlar sunar.

## Neler öğreneceksiniz

stdio üzerinden aritmetik araçlar sunan yerel bir hesap makinesini çalıştırıp test edin.

## Ön koşullar

Yukarıdaki ilk sunucu dersini gözden geçirin ve Node.js 26.14.0 LTS kullanın.
Stdio, standart girdi ve çıktı anlamına gelir; sunucu istekleri bir
yerel istemciden bu akışlar üzerinden alır.

Hesap makinesi uygulaması şu dosyadadır: [`index.js`](../../../../../03-GettingStarted/samples/javascript/index.js):

```javascript
// index.js - Sample MCP Calculator Server implementation in JavaScript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer() {
const server = new McpServer({
  name: "Calculator MCP Server",
  version: "1.0.0"
});

// Define calculator tools for each operation
server.registerTool(
  "add",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

server.registerTool(
  "subtract",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a - b) }]
  })
);

server.registerTool(
  "multiply",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a * b) }]
  })
);

server.registerTool(
  "divide",
  { inputSchema: z.object({
    a: z.number(),
    b: z.number()
  }) },
  async ({ a, b }) => {
    if (b === 0) {
      return {
        content: [{ type: "text", text: "Error: Cannot divide by zero" }],
        isError: true
      };
    }
    return {
      content: [{ type: "text", text: String(a / b) }]
    };
  }
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
console.error("Calculator MCP Server started");
```

## Yükleme

Şu dizinde `03-GettingStarted/samples/javascript`şunu çalıştırın:

```bash
npm install
```

## Çalıştırma

```bash
npm start
```

Sunucu standart girdide MCP mesajlarını bekler; bir web sunucusu değildir.
Durdurmak için Ctrl+C tuşlarına basın. Uyumlu bir MCP ana bilgisayarı, sunucuyu alt süreç olarak başlatmalıdır.

## Test

Sunucuyu başlatan, her hesap makinesi aracını listeleyip çağıran ve sıfıra bölmeyi denetleyen yerel stdio duman testini
çalıştırın:

```bash
npm test
```

Test; keşfi, dört aritmetik işlemi ve sıfıra bölme hatasını denetler. Bağımlılıklar eksikse,
bu dizinde yükleme adımını çalıştırın;
sunucu başlamazsa Node.js 26.14.0'ın seçili olduğunu kontrol edin.

## Anladıklarınızı kontrol edin

Neden `npm start` bir web sayfası açmaz? Bu sunucu MCP mesajlarını bekler
bir istemciden stdio üzerinden.

## Özet

Hesap makinesi, yerel bir stdio istemcisine aritmetik araçlar sunar.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->