# Bu örneği çalıştırma

Bu ders şu sürümü hedefler&#58; [MCP belirtimi 2026&#45;07&#45;28](https://modelcontextprotocol.io/specification/2026-07-28).

## Öğrenecekleriniz

Bir sunucu başlatıp aracını, kaynağını ve istemini inceleyin&#46;

## Ön koşullar

Şunlara ihtiyacınız var&#58; [Node.js](https://nodejs.org/) 26&#46;14&#46;0 LTS sürümüne; bu sürüm şunları içerir&#58; `npm` ve `npx`&#46; Desteklenen bir LTS sürümü kullanın&#46;
Bu örnek, [ilk sunucunuz](../../README.md)&#46; Şunları sağlar&#58; bir
toplama aracı, bir selamlama kaynağı ve kod inceleme istemi&#46; Komutları
bu dizinden çalıştırın&#46;

## Kavramlar

Bir araç bir eylem gerçekleştirir, kaynak veri sağlar ve bir istem
yeniden kullanılabilir bir ileti sağlar&#46; Stdio, MCP iletilerini bir sürecin standart
girdi ve çıktısı üzerinden taşır&#46;

## &#45;1&#45; Bağımlılıkları yükleyin

```bash
npm ci
```

## &#45;2&#45; Örneği derleyin

```bash
npm run build
```

Bu, `src/index.ts` öğesini derler&#46; `build/index.js`.

## &#45;3&#45; Örneği çalıştırın

```bash
npm start
```

Sunucu stdio aktarımını kullandığından hiçbir şey yazdırmaz ve stdin üzerinden bir istemci bekler&#46; Durdurmak için `Ctrl+C` tuşuna basın&#46;

## &#45;4&#45; Örneği test edin

3&#46; adımdaki sunucuyu çalışır durumda tutmanız gerekmez&#58; Inspector sunucunun kendi kopyasını başlatır&#46; Aşağıdaki komutu çalıştırın&#58;

```bash
npm run inspector
```

Bu komut, örneği test etmenizi sağlayan görsel arayüze sahip bir web sunucusu başlatmalıdır&#46;

Sunucu bağlandıktan sonra&#58;

- araçları listelemeyi deneyin ve `add`öğesini 2 ve 4 bağımsız değişkenleriyle çalıştırın; sonuçta 6 görmelisiniz&#46;
- resources ve resource templates bölümlerine gidip `greeting`öğesini seçin, bir ad yazın; verdiğiniz adla bir selamlama görmelisiniz&#46;
- prompts bölümüne gidip `review-code`öğesini seçin, biraz kod yazın; kodun incelenmesini isteyen bir istem görmelisiniz&#46;

### CLI modunda test etme

Çalıştırdığınız Inspector bir Node&#46;js uygulamasıdır&#46; Aşağıdaki komutu çalıştırarak CLI modunda da başlatabilirsiniz&#58;

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Bu, sunucunun araçlarını listeler&#46; Çıktıda bir `add` aracı ve sayısal
`a` ve `b` girdileri bulunur; aşağıdakine benzer bir çıktı alırsınız&#46; Ek meta veriler görünebilir&#58;

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Bir aracı çağırmak için şunu yazın&#58;

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Döndürülen metin şunları içerir&#58; `3`, aşağıdakine benzer; ek meta veriler
görünebilir&#58;

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Selamlama kaynağını okumak için şunu yazın&#58;

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

Döndürülen içerikte aşağıdakine benzer bir selamlama bulunur&#46; Ek
meta veriler görünebilir&#58;

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Şunun hakkında daha fazla bilgi edinin&#58; [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Sorun giderme

npm kayıt defteriniz Inspector 2&#46;18&#46;0 sürümünü bulamıyorsa,
[kaynak koddan derleme talimatlarını](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
kullanarak bunun yerine CLI&#39;ı derleyin&#46; Kaynak koddan derlenen CLI, web arayüzünden ayrıdır&#46;

## Anladıklarınızı kontrol edin

Inspector&#39;ın, 3&#46; adımdaki sunucunun çalışmaya devam etmesine ihtiyacı var mı? Hayır&#46; Inspector
kendi sunucusunu başlatır&#46;

## Özet

Sunucu, stdio üzerinden bir araç, bir kaynak şablonu ve bir istem sunar&#46;

## Sırada ne var?

Şununla devam edin&#58; [ilk istemciniz](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->