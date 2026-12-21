# TypeScript hesap makinesi örneği

Bu dersin hedefi [MCP 2026-07-28 belirtimi](https://modelcontextprotocol.io/specification/2026-07-28).

## Öğrenecekleriniz

stdio üzerinden aritmetik araçları sunan yerel bir hesap makinesini çalıştırıp test edin.

## Önkoşullar

Bu hesap makinesi, modüler SDK 2.4.0'ı ve istek başına modern stdio'yu kullanır. Başlangıç
mesajları stderr'e gider; stdout ise MCP JSON-RPC mesajlarına ayrılmıştır. Şunu kullanın:
Node.js 26.14.0 LTS.

Bu isteğe bağlı örnek, [ilk sunucunuz](../../01-first-server/README.md).
dersine eşlik eder. Bir AI hizmeti veya API anahtarı olmadan, yerel bir MCP istemcisine aritmetik araçları sunar.
Stdio, standart girdi ve çıktı anlamına gelir; sunucu istekleri
bu akışlar üzerinden yerel bir istemciden alır.

Hesap makinesi uygulaması şu dosyada: [`src/index.ts`](../../../../../03-GettingStarted/samples/typescript/src/index.ts):

```typescript
// src/index.ts - Sample MCP Calculator Server implementation in TypeScript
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

## Kurulum

Şu dizinde `03-GettingStarted/samples/typescript`, şu komutu çalıştırın:

```bash
npm install
```

## Çalıştırma

```bash
npm start
```

Sunucu standart girdiden MCP mesajları bekler; web sunucusu değildir.
Durdurmak için Ctrl+C tuşlarına basın. Uyumlu bir MCP ana bilgisayarı, sunucuyu alt süreç olarak başlatmalıdır.

## Derleme ve test

Uzun süre çalışan bir sunucuyu başlatmadan derleyin:

```bash
npm run build
```

Örneği derleyen, hesap makinesindeki tüm araçları listeleyip çağıran ve sıfıra bölmeyi denetleyen
yerel stdio duman testini çalıştırın:

```bash
npm test
```

Test; araç keşfini, dört aritmetik işlemi ve sıfıra bölme
hatasını denetler. Bağımlılıklar eksikse bu dizindeki kurulum adımını çalıştırın;
derleme başarısız olursa Node.js 26.14.0'ın seçili olduğunu kontrol edin.

## Anladıklarınızı kontrol edin

Neden `npm start` bir web sayfası açmıyor? Bu sunucu, bir istemciden stdio
üzerinden MCP mesajları bekler.

## Özet

Bu isteğe bağlı hesap makinesi, yerel bir stdio istemcisine aritmetik araçları sunar.

## Sırada ne var?

Şununla devam edin: [ilk istemciniz](../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->