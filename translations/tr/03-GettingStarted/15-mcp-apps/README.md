# MCP Apps

Bu dersin hedefi [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Seviye:** İleri düzey; isteğe bağlı. **Tahmini süre:** 60–120 dakika;
kurulum hariç. **Ön koşul:** Şu bölümde bir sunucu oluşturup test edin:
[temel öğrenme yolu](../README.md#your-learning-path).

**İsteğe bağlı yol:** Şunları keşfedin:
[MRTR elicitation](../../05-AdvancedTopics/mcp-protocol-features/README.md) veya
öğrenme yoluna [geri dönün](../README.md#your-learning-path).

MCP Apps, bir sunucunun bir araç sonucunun yanında etkileşimli bir arayüz sunmasını sağlar
sonuç. Uyumlu bir ana makine bu arayüzü görüntüleyebilir; böylece öğrenen kişi ayrı bir ön uç oluşturmadan
sonuçla çalışabilir.

## Genel Bakış

Bu derste MCP Apps uzantısı tanıtılıyor ve uyumlu bir ana makinede basit bir uygulamanın nasıl oluşturulup
deneneceği gösteriliyor.

## Öğrenme Hedefleri

Eksiksiz TypeScript örneği için `code/typescript/my-app`şunu çalıştırın:
`npm ci` ardından `npm test` bu dizinden. Test, kullanıcı arayüzünü oluşturur
ve her aracı çağırıp her kaynağı okumak için stdio üzerinden resmî bir SDK istemcisi kullanır.
Örneklerde modüler SDK 2.4.0, MCP Apps extension 2.0.4 ve
protokol `2026-07-28`.

Bu dersin sonunda şunları yapabileceksiniz:

- MCP Apps'in ne olduğunu açıklamak.
- MCP Apps'in ne zaman kullanılacağını belirlemek.
- Kendi MCP Apps'inizi oluşturup entegre etmek.

## MCP Apps — nasıl çalışır?

MCP Apps'in temel fikri, esasen görüntülenecek bir bileşen olan bir yanıt sunmaktır. Böyle bir bileşen hem görsel öğeler hem de düğme tıklamaları, kullanıcı girdisi ve daha fazlası gibi etkileşimli özellikler içerebilir. Sunucu tarafı ve MCP sunucumuzla başlayalım. Bir MCP App bileşeni oluşturmak için bir araç ve ayrıca uygulama kaynağı oluşturmanız gerekir. Bu iki parça bir resourceUri ile birbirine bağlanır. 
Aşağıdaki parçalar bileşenleri gösteriyor; tüm içe aktarmalar, kaynak
[kayıtları](./code/typescript/README.md) ve başlatma talimatları için
eksiksiz örneğe bakın.

İşte bir örnek. Nelerin dahil olduğunu ve hangi parçanın ne işe yaradığını görselleştirelim:

```text
server.ts -- responsible for registering tools and the component as a UI component
src/
  mcp-app.ts -- wiring up event handlers
mcp-app.html -- the user interface
```

Bu görsel, bir bileşenin ve mantığının oluşturulma mimarisini açıklıyor.

```mermaid
flowchart LR
  subgraph Backend[Backend: MCP Server]
    T["Register tools: registerAppTool()"]
    C["Register component resource: registerAppResource()"]
    U[resourceUri]
    T --- U
    C --- U
  end

  subgraph Parent[Parent Web Page]
    H[Host application]
    IFRAME[IFrame container]
    H -->|Inject MCP App UI| IFRAME
  end

  subgraph Frontend[Frontend: MCP App inside IFrame]
    UI["User interface: mcp-app.html"]
    EH["Event handlers: src/mcp-app.ts"]
    UI --> EH
  end

  IFRAME --> UI
  EH -->|Click triggers server tool call| T
  T -->|Tool result data| EH
  EH -->|Send message to parent page| H
```

Şimdi arka uç ve ön ucun sorumluluklarını ayrı ayrı açıklayalım.

### Arka uç

Burada yapmamız gereken iki şey var:

- Etkileşim kurmak istediğimiz araçları kaydetmek.
- Bileşeni tanımlamak. 

**Aracın kaydedilmesi**

```typescript
registerAppTool(
    server,
    "get-time",
    {
      title: "Get Time",
      description: "Returns the current server time.",
      inputSchema: zod.object({}),
      _meta: { ui: { resourceUri } }, // Links this tool to its UI resource
    },
    async () => {
      const time = new Date().toISOString();
      return { content: [{ type: "text", text: time }] };
    },
  );

```

Yukarıdaki kod, adlı bir aracı kullanıma açan davranışı tanımlar: `get-time`. Hiçbir girdi almaz, ancak geçerli saati üretir. Girdileri kabul etmesi gereken araçlar için bir `inputSchema` tanımlama olanağımız da var. 

**Bileşenin kaydedilmesi**

Aynı dosyada bileşeni de kaydetmemiz gerekiyor:

```typescript
const resourceUri = "ui://get-time/mcp-app.html";

// Register the resource, which returns the bundled HTML/JavaScript for the UI.
registerAppResource(
  server,
  resourceUri,
  resourceUri,
  { mimeType: RESOURCE_MIME_TYPE },
  async () => {
    const html = await fs.readFile(path.join(DIST_DIR, "mcp-app.html"), "utf-8");

    return {
    contents: [
        { uri: resourceUri, mimeType: RESOURCE_MIME_TYPE, text: html },
    ],
    };
  },
);
```

Bileşeni araçlarına bağlamak için `resourceUri` ifadesini kullandığımıza dikkat edin. Ayrıca, kullanıcı arayüzü dosyasını yükleyip bileşeni döndürdüğümüz geri çağırım da önemlidir.

### Bileşen ön ucu

Arka uçta olduğu gibi, burada da iki parça var:

- Saf HTML ile yazılmış bir ön uç.
- Olayları ve yapılacak işlemleri, örneğin araç çağırmayı veya üst pencereye mesaj göndermeyi yöneten kod.

**Kullanıcı arayüzü**

Kullanıcı arayüzüne bir göz atalım.

```html
<!-- mcp-app.html -->
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <title>Get Time App</title>
  </head>
  <body>
    <p>
      <strong>Server Time:</strong> <code id="server-time">Loading...</code>
    </p>
    <button id="get-time-btn">Get Server Time</button>
    <script type="module" src="/src/mcp-app.ts"></script>
  </body>
</html>
```

**Olayların bağlanması**

Son parça, olayların bağlanmasıdır. Yani arayüzümüzde hangi bölümün olay işleyicilerine ihtiyaç duyduğunu ve olaylar tetiklendiğinde ne yapılacağını belirleriz:

```typescript
// mcp-app.ts

import { App } from "@modelcontextprotocol/ext-apps";

// Get element references
const serverTimeEl = document.getElementById("server-time")!;
const getTimeBtn = document.getElementById("get-time-btn")!;

// Create app instance
const app = new App({ name: "Get Time App", version: "1.0.0" });

// Handle tool results from the server. Set before `app.connect()` to avoid
// missing the initial tool result.
app.ontoolresult = (result) => {
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
};

// Wire up button click
getTimeBtn.addEventListener("click", async () => {
  // `app.callServerTool()` lets the UI request fresh data from the server
  const result = await app.callServerTool({ name: "get-time", arguments: {} });
  const time = result.content?.find((c) => c.type === "text")?.text;
  serverTimeEl.textContent = time ?? "[ERROR]";
});

// Connect to host
app.connect();
```

Yukarıda gördüğünüz gibi bu, DOM öğelerini olaylara bağlamak için kullanılan sıradan bir koddur. Özellikle `callServerTool` çağrısına dikkat edin; bu çağrı arka uçta bir aracı çağırır.

## MCP Apps desteği olan ve olmayan ana makineler

MCP Apps, `io.modelcontextprotocol/ui`.
adlı isteğe bağlı ve kararlı bir uzantıdır. Bu uzantıyı destekleyen bir ana makine, uzantıyı
`io.modelcontextprotocol/clientCapabilities` her istekte duyurur. Bu
[uzantılara genel bakış](https://modelcontextprotocol.io/extensions/overview#graceful-degradation)
belirtilmeyen bir uzantının desteklenmiyor kabul edilmesi gerektiğini söyler. Ayrıca kullanıcı arayüzüyle geliştirilmiş araçlar sunan bir sunucunun,
kullanıcı arayüzü uzantısını desteklemeyen istemciler için de anlamlı metin içeriği
döndürmesi gerektiğini belirtir.

| Adım | Uzantıyı duyuran ana makine `io.modelcontextprotocol/ui` | Uzantıyı desteklemeyen ana makine |
| --- | --- | --- |
| Araçları listeleme | okur `_meta.ui.resourceUri` ve önceden yükleyebilir `ui://` kaynağını. | Sıradan bir araç görür ve kullanıcı arayüzü meta verilerini kullanamaz. |
| Araç çağırma | Kullanıcı arayüzü kaynağını, genellikle `_meta.ui.csp`uygulayan korumalı bir iframe içinde görüntüler ve sonucu bu arayüze iletir. | Yalnızca aracın `content`sonucunu gösterir; örneğin `get-time`. |
| değerinden gelen saat metnini. | Sonraki işlemler `callServerTool()` Uygulama, ana makine üzerinden | çağrısı yapar. |
| Model veya kullanıcı araçları doğrudan çağırır. | Sunucunun varsayabilecekleri | Yalnızca uzantının duyurulmuş olmasıdır. Ana makine yine de arayüzü görüntülememeyi seçebilir. |

Görüntüleme hakkında hiçbir şey varsayılamaz. Metin sonucu tek başına anlamlı olmalıdır.
Bu dersteki örnekteki her araç bir metin sonucu döndürdüğünden, arayüzü görüntüleyemeyen bir ana makinede de çalışır. Örneğin
[sunucu testi](../../../../03-GettingStarted/15-mcp-apps/code/typescript/my-app/server.test.mjs) sıradan bir SDK istemcisi kullanır; bu istemci
kullanıcı arayüzü uzantısını duyurmaz, her aracı çağırır ve her sonuçtaki metni
denetler. İyi bir uygulama olarak bilgileri yalnızca arayüze koymayın ve
protokol desteğini `2026-07-28` MCP Apps desteği olarak görmeyin; bunun yerine
duyurulan uzantıyı denetleyin.

## Kullanıcı girdisini ele alma

Şimdiye kadar tıklandığında bir aracı çağıran düğmesi olan bir bileşen gördük. Bir giriş alanı gibi daha fazla arayüz öğesi ekleyip araca bağımsız değişken gönderebilir miyiz, görelim. Bir SSS işlevi uygulayalım. İşleyişi şöyle olmalı:

- Kullanıcının, örneğin "Shipping" gibi bir anahtar sözcük girerek arama yapabileceği bir düğme ve giriş öğesi olmalı. Bu, arka uçta SSS verilerinde arama yapan bir aracı çağırmalı.
- Belirtilen SSS aramasını destekleyen bir araç.

Önce arka uç için gereken desteği ekleyelim:

```typescript
const faq: { [key: string]: string } = {
    "shipping": "Our standard shipping time is 3-5 business days.",
    "return policy": "You can return any item within 30 days of purchase.",
    "warranty": "All products come with a 1-year warranty covering manufacturing defects.",
  }

const faqResourceUri = "ui://get-faq/mcp-faq.html";

registerAppTool(
    server,
    "get-faq",
    {
      title: "Search FAQ",
      description: "Searches the FAQ for relevant answers.",
      inputSchema: zod.object({
        query: zod.string().default("shipping"),
      }),
      _meta: { ui: { resourceUri: faqResourceUri } }, // Links this tool to its UI resource
    },
    async ({ query }) => {
      const answer: string = faq[query.toLowerCase()] || "Sorry, I don't have an answer for that.";
      return { content: [{ type: "text", text: answer }] };
    },
  );
```

Burada gördüğümüz, `inputSchema` öğesini nasıl doldurduğumuz ve ona `zod` şeması verdiğimizdir:

```typescript
inputSchema: zod.object({
  query: zod.string().default("shipping"),
})
```

Yukarıdaki şemada adlı bir giriş parametremiz olduğunu bildiriyoruz: `query` ve bu parametrenin isteğe bağlı olduğunu, varsayılan değerinin "shipping" olduğunu belirtiyoruz. 

Peki, şimdi *mcp-app.html* dosyasına geçip oluşturmamız gereken kullanıcı arayüzüne bakalım:

```html
<div class="faq">
    <h1>FAQ response</h1>
    <p>FAQ Response: <code id="faq-response">Loading...</code></p>
    <label for="faq-query">FAQ query</label>
    <input type="text" id="faq-query" placeholder="Enter FAQ query" />
    <button id="get-faq-btn">Get FAQ Response</button>
  </div>
```

Görünür etiket, giriş alanını tanımlar. Ardından olayları
*mcp-app.ts*:

```typescript
const getFaqBtn = document.getElementById("get-faq-btn")!;
const faqQueryInput = document.getElementById("faq-query") as HTMLInputElement;
const faqResponseEl = document.getElementById("faq-response")!;

getFaqBtn.addEventListener("click", async () => {
  const query = faqQueryInput.value;
  const result = await app.callServerTool({ name: "get-faq", arguments: { query } });
  const faq = result.content?.find((c) => c.type === "text")?.text;
  faqResponseEl.textContent = faq ?? "[ERROR]";
});
```

dosyasında bağlayın.

- Yukarıdaki kodda şunları yapıyoruz:
- Etkileşimli arayüz öğelerine başvurular oluşturuyoruz. `app.callServerTool()` Bir düğme tıklamasını işleyip giriş öğesinin değerini ayrıştırıyor, ardından `name` çağrısını `arguments` ve `query` değer olarak iletilen parametreyle yapıyoruz. 

çağrısı yaptığınızda gerçekte olan şudur: üst pencereye bir mesaj gönderilir ve bu pencere MCP sunucusunu çağırır. `callServerTool` Dene

### Deneyin

Bunu denediğimizde artık şunu görmemiz gerekir:
Bu görseller örneği gösteriyor; ana makine arayüzleri farklılık gösterebilir.

![Yükleniyor yanıtı ve SSS Yanıtını Al düğmesiyle birlikte SSS sorgu alanı](../../../../translated_images/tr/faq.f78abe6b2cc68c83.webp)

ve burada "warranty" gibi bir girdiyle deniyoruz

![Bir yıllık garanti yanıtı ve sunucu saati gösteren garanti sorgusu](../../../../translated_images/tr/faq-input.3e276f1c3d7e061e.webp)

Bu kodu çalıştırmak için şu bölüme gidin: [Kod bölümü](./code/README.md)

## Visual Studio Code'da test etme

Örnek sunucu çalışırken, **Copilot'u** VS Code oturumunun hedefi
olarak seçin. Şunu çalıştırın: **MCP: Add Server**, seçeneğini belirleyin, **HTTP**, seçin ve şunu girin:
`http://127.0.0.1:3001/mcp`. Sunucuya bir ad verin, ardından **Global** >
**Copilot Global**. seçeneğini belirleyin. Kabul etmeden önce tüm güven istemlerini inceleyin. Diğer yapılandırma hedefleri için
[yapılandırma başvurusuna](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bakın.

Ana makineden şunu kullanmasını isteyin: `get-faq` ve araç çağrısı ayrıntılarını inceleyin. Modelin
seçimi ve ana makine arayüzü değişiklik gösterebilir:

![VS Code, Search FAQ aracını çalıştırmak için izin ister.](../../../../translated_images/tr/vscode-run.16cbab9436499f32.webp)

Örneğin ana makine SSS arayüzünü görüntüleyebilir:

![VS Code'da bir garanti yanıtı gösteren SSS arayüzü.](../../../../translated_images/tr/vscode-ui.f2771dcfce25ca0f.webp)

## Ödev

Taş, kâğıt, makas oyunu oluşturun. Oyun şunlardan oluşmalı:

Kullanıcı arayüzü:

- seçenekleri olan bir açılır liste
- bir seçim göndermek için düğme
- kimin ne seçtiğini ve kimin kazandığını gösteren etiket

Sunucu:

- "choice" girdisini alan bir taş, kâğıt, makas aracı bulunmalı. Ayrıca bilgisayarın seçimini göstermeli ve kazananı belirlemeli

## Çözüm

[Çözüm](./assignment/README.md)

## Özet

MCP Apps, bir sunucunun verileriyle birlikte bir arayüz sunmasını sağlar. Bir ana makine
arayüzü iframe içinde görüntüleyebilir ve mesajlarını sunucuya iletebilir.
JavaScript ve React kitaplıkları bu iletişimi yönetmeye yardımcı olur.

## Önemli Çıkarımlar

Öğrendikleriniz:

- MCP Apps, hem veri hem de kullanıcı arayüzü özellikleri sunmak istediğinizde yararlı olabilecek yeni bir standarttır.
- Ana makineler uygulama arayüzlerini bir iframe içinde yalıtabilir. Ancak yalıtım tek başına
  uygulamanın, izinlerinin ve ana makinenin güvenlik denetimlerinin incelenmesinin yerini tutmaz.

## Anladıklarınızı kontrol edin

Bir uygulamayı iframe içine yerleştirmek tek başına ona güvenmeyi güvenli kılar mı? Hayır. Ayrıca uygulamayı,
izinleri, mesaj işleme biçimini ve ana makinenin güvenlik denetimlerini de inceleyin.

## Sırada Ne Var?

Şuraya [öğrenme yoluna geri dönün](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->