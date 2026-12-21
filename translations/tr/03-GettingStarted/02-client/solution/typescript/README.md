# Bu örneği çalıştırma

Bu ders şu sürümü hedefler: [MCP belirtimi 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Yerel bir MCP sunucusunu başlatıp onunla iletişim kuran bir istemci çalıştırın.

## Neler öğreneceksiniz

Bir istem almayı, bir kaynağı okumayı ve bir aracı çağırmayı öğrenin.

## Önkoşullar

Şunlar gerekir: [Node.js](https://nodejs.org/) 26.14.0 LTS. Desteklenen bir LTS sürümü kullanın.
Bu örnek, şu derse eşlik eder: [istemci dersi](../../README.md).
Aşağıdaki komutları bu dizinden çalıştırın.

## -1- Bağımlılıkları yükleyin

```bash
npm ci
```

## -2- Örneği derleyin

```bash
npm run build
```

Bu, sunucuyu derler (`src/index.ts`) ve istemciyi (`src/client.ts`)
şu konuma `build/`.

## -3- İstemciyi çalıştırın

```sh
npm run client
```

İstemci, sunucuyu standart girdi ve çıktı üzerinden başlatır (stdio), bu nedenle
ayrı bir sunucu terminaline ihtiyacınız yok. Bir istem alır (yeniden kullanılabilir bir mesaj),
kaynak şablonlarını listeler (kaynak adreslerine yönelik kalıpları), kaynağı okur
`greeting://hello` ve aracı çağırır `add` aracı kullanır ve ardından çıkar.

Şuna benzer bir sonuç görmelisiniz:

```text
Prompt:  {
  type: 'text',
  text: 'Please review this code:\n\nconsole.log("hello");'
}
Resource template:  greeting
Resource:  Hello, hello!
Tool result:  { content: [ { type: 'text', text: '9' } ] }
```

Araç sonucu ek meta veriler içerebilir.

## Sorun giderme

İstemci sunucuyu bulamazsa, önce `npm ci` ve `npm run build` komutlarını bu
dizinde çalıştırın. İstemci `build/index.js` kendisi başlatır.

## Anladıklarınızı kontrol edin

Ayrı bir sunucu terminaline ihtiyacınız var mı? Hayır. İstemci, stdio sunucusunu başlatır.

## Özet

İstemci bir sunucu başlatır, sunucunun istemini, kaynağını ve aracını kullanır, ardından sunucuyu kapatır.

## Sırada ne var?

Şu dersle devam edin: [LLM istemcisi dersi](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->