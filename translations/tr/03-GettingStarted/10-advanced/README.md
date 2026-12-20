# Gelişmiş sunucu kullanımı

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** İleri düzey; isteğe bağlı. **Tahmini süre:** hariç 60–120 dakika
kurulum. **Ön koşul:** temel öğrenme yolunda bir sunucu oluşturup test etmek
[temel öğrenme yolu](../README.md#your-learning-path).

**İsteğe bağlı yol:** Öğrenme yolundan [öğrenme yolu](../README.md#your-learning-path);
ardından buraya dönün veya keşfedin
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Neler öğreneceksiniz

Üst düzey kayıt ile düşük düzeyli işleyicileri karşılaştırın ve araç
bağımsız değişkenlerini Pydantic veya Zod kullanarak doğrulayın.

Aşağıdaki kod parçaları, uygulamanın ayrı bölümlerini göstermektedir.
Eksiksiz kurulum ve çalıştırılabilir örnekler için şu kılavuzu seçin:
[Python veya TypeScript kılavuzu](./code/README.md).

MCP SDK'sında sunucu olarak sunulan iki farklı tür vardır: normal sunucunuz ve düşük düzeyli sunucu. Genellikle özellik eklemek için normal sunucuyu kullanırsınız. Ancak bazı durumlarda, örneğin aşağıdaki durumlarda, düşük düzeyli sunucuyu tercih etmek isteyebilirsiniz:

- Daha iyi mimari. Hem normal sunucu hem de düşük düzeyli sunucuyla temiz bir mimari oluşturmak mümkündür; ancak düşük düzeyli sunucuyla bunun biraz daha kolay olduğu söylenebilir.
- Protokol denetimi. Düşük düzeyli sunucu, türü belirtilmiş istek işleyicilerini
  doğrudan sunar. İstemcinin sahip olduğu model çağrıları için
  [doğrudan sağlayıcıya yönelik LLM istemcilerini](../03-llm-client/README.md)kullanın; kullanımdan kaldırılmış
  Sampling yerine. Hassas olmayan kullanıcı girdileri için
  [MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

## Normal sunucu ve düşük düzeyli sunucu

Normal sunucuyla MCP Sunucusu oluşturma işlemi şöyle görünür

**Python**

```python
from mcp.server import MCPServer

mcp = MCPServer("Demo")

# Add an addition tool

@mcp.tool()

def add(a: int, b: int) -> int:

    """Add two numbers"""

    return a + b
```

**TypeScript**

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { z } from "zod";
const server = new McpServer({ name: "demo-server", version: "1.0.0" });
server.registerTool("add", { inputSchema: z.object({ a: z.number(), b: z.number() }) }, async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }));
```

Önemli olan, sunucuda bulunmasını istediğiniz her aracı, kaynağı veya istemi açıkça eklemenizdir. Bunda yanlış bir şey yok.  

### Düşük düzeyli sunucu yaklaşımı

Düşük düzeyli yaklaşımda, protokol yöntemlerini doğrudan işlersiniz. Bu örnekteki
araçlar için iki işleyici tanımlayın:

- Tüm araçları listeleme. Araçları listelemeye yönelik tüm taleplerden tek bir işlev sorumlu olur.
- Tüm araç çağrılarını işleme. Burada da araç çağrılarını işleyen yalnızca tek bir işlev vardır.

Bu kulağa daha az iş gibi geliyor, değil mi? Yani bir aracı kaydetmek yerine, tüm araçları listelerken aracın listelenmesini ve aracı çağırmaya yönelik bir istek geldiğinde çağrılmasını sağlamam yeterli. 

Kodun şimdi nasıl göründüğüne bakalım:

**Python:** SDK 2.x'te (`mcp>=2.3.0,<3`)asenkron işleyicileri
`Server` oluşturucuya aktarın. Her biri bir istek bağlamı ve türü belirtilmiş parametreler alır
ve eksiksiz bir sonuç nesnesi döndürür. Alıştırmada şunlar gösterilmektedir:
[listeleme işleyicisi](#-3--handle-tool-listing).

Alıştırmada [TypeScript listeleme işleyicisi](#-3--handle-tool-listing) aynı
alıştırmada yer alır.

Bu işleyiciler araç tanımlarını döndürür. Her aracın bir adı ve girdi
şeması vardır; Python alıştırmasında ayrıca bir açıklama da bulunur. Tanımlar
örneğin ayrı bir klasörde bulunabilir:

```text
app
--| tools
----| add
----| substract
--| resources
----| products
----| schemas
--| prompts
----| product-description
```

Harika, mimarimizin oldukça temiz görünmesini sağlayabiliriz.

Peki araçları çağırma işi de aynı fikir mi; hangi araç olursa olsun çağırmak için tek bir işleyici mi gerekiyor? Evet, aynen öyle. İşte bunun kodu:

**Python:** Şuraya bakın: [çağırma işleyicisi](#-4--handle-calling-a-tool) alıştırmada.
Adı verilen aracı seçer, bağımsız değişkenlerini doğrular ve araç sonucu döndürür.

TypeScript [örneğinde](#-3--handle-tool-listing) her iki işleyici de bulunur: örnek
adı verilen aracı bulur, bağımsız değişkenleri doğrular ve geri çağırma işlevini çağırır.

## Doğrulamayla yaklaşımı geliştirme

Araç işleyicileri, aldıkları bağımsız değişkenleri de doğrulamalıdır. Bu örnekte Python
Pydantic, TypeScript ise Zod kullanır. Amaç şunları yapmaktır:

- Bir özellik oluşturma mantığını (araç, kaynak veya istem) kendi özel klasörüne taşımak.
- Örneğin araç çağırma isteği gibi gelen bir isteği doğrulamanın bir yolunu eklemek.

### Bir özellik oluşturun

Özelliklerin gerektirdiği alanlar farklıdır. Şu [araç alıştırması](#-2--creating-a-tool)
bir `add` aracı ve onun girdi şemasını tanımlar. Python işleyicisi, bağımsız değişkenlerini
Pydantic ile doğrular; doğrulama hatası, istemciye
çağırma işleyicisi tarafından bildirilir.

**TypeScript**

```typescript
// tools/tool.ts
import { z } from 'zod';
import type { CallToolResult } from "@modelcontextprotocol/server";
import { MathInputSchema } from "./schema.js";

export interface Tool {
    name: string;
    inputSchema: z.core.JSONSchema.JSONSchema;
    rawSchema: typeof MathInputSchema;
    callback: (args: z.infer<typeof MathInputSchema>) => Promise<CallToolResult>;
}
```

TypeScript [çağırma işleyicisi](#-3--handle-tool-listing) gelen bağımsız değişkenleri, geri çağırma işlevini çağırmadan önce aracın Zod şemasıyla
çözümler. Bu, doğrulamayı ve araç mantığını sunucunun istek işleyicilerinden
ayırır.

## Alıştırma: Düşük düzeyli sunucu oluşturma

Bu alıştırmada şunları yapacağız:

1. Araçları listelemeyi ve araçları çağırmayı işleyen düşük düzeyli bir sunucu oluşturun.
1. Üzerine eklemeler yapabileceğiniz bir mimari uygulayın.
1. Araç çağrılarınızın doğru şekilde doğrulanmasını sağlamak için doğrulama ekleyin.

### -1- Bir mimari oluşturun

İlk olarak, daha fazla özellik ekledikçe ölçeklenmemize yardımcı olacak bir mimariyi ele almamız gerekiyor. İşte nasıl göründüğü:

**Python**

```text
server.py
--| tools
----| __init__.py
----| add.py
----| schema.py
client.py
```

**TypeScript**

```text
server.ts
--| tools
----| add.ts
----| schema.ts
client.ts
```

Artık araçlar klasörüne kolayca yeni araçlar eklememizi sağlayan bir mimari kurduk. Kaynaklar ve istemler için alt dizinler ekleyerek bunu genişletebilirsiniz.

### -2- Bir araç oluşturma

Şimdi araç oluşturmanın nasıl göründüğüne bakalım. Öncelikle araç kendi *araç* alt dizininde şöyle oluşturulmalıdır:

**Python**

```python
from .schema import AddInputModel

async def add_handler(args) -> float:
    """Handler function for the add tool."""
    input_model = AddInputModel.model_validate(args)
    return float(input_model.a) + float(input_model.b)

add = {
    "name": "add",
    "description": "Adds two numbers",
    "input_schema": AddInputModel,
    "handler": add_handler
}
```

Sözlük `add` adı, açıklamayı, girdi şemasını ve işleyiciyi içerir.

Ayrıca *schema.py* dosyası da aracımızın kullandığı girdi şemasını tanımlamak için kullanılır:

```python
from pydantic import BaseModel

class AddInputModel(BaseModel):

    a: float

    b: float
```

Ayrıca *__init__.py* dosyasını da doldurarak araçlar dizininin bir modül olarak ele alınmasını sağlamalıyız. Ayrıca içindeki modülleri de şöyle dışa aktarmamız gerekir:

```python
from .add import add

tools = {
  add["name"] : add
}
```

Yeni araçlar ekledikçe bu dosyaya ekleme yapabiliriz.

**TypeScript**

```typescript
import { Tool } from "./tool.js";
import { MathInputSchema } from "./schema.js";
import { z } from "zod";

export default {
    name: "add",
    rawSchema: MathInputSchema,
    inputSchema: z.toJSONSchema(MathInputSchema, { target: "draft-7" }),
    callback: async ({ a, b }) => {
        return {
            content: [{ type: "text", text: String(a + b) }]
        };
    }
} as Tool;
```

Burada, şu özelliklerden oluşan bir sözlük oluşturuyoruz:

- name, aracın adıdır.
- rawSchema, gelen araç çağırma isteklerini doğrulamak için kullanılacak Zod şemasıdır.
- inputSchema, istemcilere araçları listelerken sunulan JSON şemasıdır.
- callback, aracı çağırmak için kullanılır.

Girdi şemasını `schema.ts` dosyası tanımlar:

```typescript
import { z } from 'zod';

export const MathInputSchema = z.object({ a: z.number(), b: z.number() });
```

Sunucuya ait araçları `index.ts` dosyası bir araya getirir:

```typescript
import addTool from "./add.js";
import subtractTool from "./subtract.js";
import type { Tool } from "./tool.js";

export const tools: Tool[] = [addTool, subtractTool];
```

Harika, şimdi araçlarımızı listeleme işlemini ele alalım.

### -3- Araçları listeleme

Araçlarımızın listelenmesini işlemek için bir istek işleyicisi kurmamız gerekiyor. Sunucu dosyamıza eklememiz gerekenler şunlar:

**Python**

```python
import sys
import mcp.types as types
from mcp.server import ServerRequestContext
from tools import tools

def convert_to_json(model_cls: type) -> dict:
    return model_cls.model_json_schema()

async def handle_list_tools(
    ctx: ServerRequestContext, params: types.PaginatedRequestParams | None
) -> types.ListToolsResult:
    """List available tools."""
    vm_tools = []
    for tool in tools.values():
        # stdio servers must keep stdout for MCP messages, so log to stderr
        print(f"Registered tool: {tool['name']}", file=sys.stderr)
        vm_tools.append(
            types.Tool(
                name=tool["name"],
                description=tool["description"],
                input_schema=convert_to_json(tool["input_schema"]),
            )
        )
    return types.ListToolsResult(tools=vm_tools)
```

Burada, şu işlevi uyguluyoruz: `handle_list_tools` ve daha sonra bunu sunucuya şu şekilde aktarıyoruz: `on_list_tools=handle_list_tools`. Bu işlevde bir araç listesi oluşturmamız gerekiyor. Her aracın bir adı, açıklaması ve girdi şeması olması gerektiğine dikkat edin (`input_schema` Python'da, `inputSchema` aktarılırken). `convert_to_json` Pydantic modelini JSON şemasına dönüştürür; uygulaması için şuraya bakın: [server.py](../../../../03-GettingStarted/10-advanced/code/python/server.py) .   

**TypeScript**

Şu yöntemi kullanın: `setRequestHandler` yöntem dizesiyle `"tools/list"` listeleme işleyicisini yüklemek için:

```typescript
import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { tools } from "./tools/index.js";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" }, { capabilities: { tools: {} } });
  server.server.setRequestHandler("tools/list", async () => ({
    tools: tools.map(tool => ({
      name: tool.name, inputSchema: {
        ...tool.inputSchema,
        type: "object" as const,
        properties: z.record(z.string(), z.json()).parse(tool.inputSchema.properties),
      },
    })),
  }));
  server.server.setRequestHandler("tools/call", async request => {
    const tool = tools.find(tool => tool.name === request.params.name);
    if (!tool) {
      return { isError: true, content: [{ type: "text", text: `Tool ${request.params.name} not found.` }] };
    }
    const parsed = tool.rawSchema.safeParse(request.params.arguments);
    if (!parsed.success) {
      return { isError: true, content: [{ type: "text", text: `Invalid arguments: ${parsed.error.message}` }] };
    }
    const input = parsed.data;
    const result = await tool.callback(input);
      return {
        content: [{
          type: "text",
          text: `Tool ${tool.name} called with arguments: ${JSON.stringify(input)}, result: ${JSON.stringify(result)}`,
        }],
      };
  });
  return server;
}

export async function start(): Promise<void> {
  serveStdio(createServer, { legacy: "reject", onerror: console.error });
  console.error("Starting modern MCP server...");
}
```

Harika, artık araçları listeleme kısmını çözdük. Şimdi araçları nasıl çağırabileceğimize bakalım.

### -4- Araç çağrısını işleme

Bir aracı çağırmak için başka bir istek işleyicisi kurmamız gerekiyor. Bu kez hangi özelliğin hangi bağımsız değişkenlerle çağrılacağını belirten bir isteği ele alacak.

**Python**

Şuna benzer bir işlev uygulayalım: `handle_call_tool` ve bunu sunucuya şu şekilde aktaralım: `on_call_tool=handle_call_tool`. Bu işlev içinde araç adını ve bağımsız değişkenini ayrıştırmamız, ayrıca bağımsız değişkenlerin söz konusu araç için geçerli olduğundan emin olmamız gerekiyor. Bağımsız değişkenleri bu işlevde veya aracın içinde, daha sonraki bir aşamada doğrulayabiliriz.

```python
async def handle_call_tool(
    ctx: ServerRequestContext, params: types.CallToolRequestParams
) -> types.CallToolResult:
    name = params.name
    arguments = params.arguments or {}

    # tools is a dictionary with tool names as keys
    if name not in tools:
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Unknown tool: {name}")],
            is_error=True,
        )

    tool = tools[name]

    try:
        result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)
    except ValueError as e:
        # Report tool failures as a result with is_error set, so the client
        # (and the LLM behind it) sees the message instead of a protocol error
        return types.CallToolResult(
            content=[types.TextContent(type="text", text=f"Error calling tool {name}: {e}")],
            is_error=True,
        )

    return types.CallToolResult(
        content=[types.TextContent(type="text", text=str(result))]
    )

server = Server("example-server", on_list_tools=handle_list_tools, on_call_tool=handle_call_tool)
```

İşleyiş şöyle:

- Araç adı ve bağımsız değişkenleri istek parametrelerinden alınır, `params.name` ve `params.arguments`.

- araç şu öğe kullanılarak çağrılır: `result = await tool["handler"](../../../../03-GettingStarted/10-advanced/arguments)`. Bağımsız değişkenlerin doğrulanması, bir işlevi işaret eden `handler` özelliğinde yapılır; doğrulama başarısız olursa bir istisna oluşturulur. 

İşte böylece, düşük düzeyli bir sunucuyla araçları listeleme ve çağırma işlemlerini bütünüyle anladık.

Tam [örneğe](./code/README.md) buradan bakın

## Ödev

Araçlar dizinine ve dizin dosyasına bir araç ekleyin. Kaynaklar veya istemler için
ilgili işleyicileri ve kayıtları da ekleyin.

Başlangıç noktası olarak [eksiksiz örnekleri](./code/README.md) kullanın.

## Özet

Bu bölümde, düşük düzeyli sunucu yaklaşımının nasıl çalıştığını ve bunun üzerine eklemeler yapabileceğimiz iyi bir mimari oluşturmamıza nasıl yardımcı olabileceğini gördük. Ayrıca doğrulamayı ele aldık ve girdi doğrulaması için şemalar oluştururken doğrulama kitaplıklarıyla nasıl çalışacağınız gösterildi.

## Anladıklarınızı kontrol edin

Düşük düzeyli bir işleyicide bağımsız değişkenler neden doğrulanmalıdır? Çağıran taraf geçersiz girdi gönderebilir;
işleyici, girdinin bildirilen şemaya uyduğunu varsaymak yerine bu girdiyi reddetmelidir.

## Sırada ne var

Şuraya dönün: [öğrenme yolu](../README.md#your-learning-path) veya keşfedin:
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->