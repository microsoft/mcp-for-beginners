# Örnek: Temel Host

Bu ders, [MCP 2026-07-28 belirtimini](https://modelcontextprotocol.io/specification/2026-07-28).

Güncel MCP sunucularına bağlanan ve
araç arayüzlerini ayrı bir origin'deki iframe korumalı alanı üzerinden görüntüleyen yerel bir referans hostudur. Bu, üretim ortamında rastgele güvenilmeyen uygulamalara karşı bir
güvenlik sınırı değildir.

Bu temel host, yerel geliştirme sırasında MCP Apps'i test etmek için de kullanılabilir.

## Neler öğreneceksiniz

Hostu yerel bir uygulama sunucusuna bağlamayı ve araç arayüzünü nasıl görüntülediğini incelemeyi.

## Ön koşullar

Node.js 26.14.0 LTS ve bir tarayıcı kullanın. Tam bir depo klonuyla başlayın ve
gözden geçirin [MCP Apps dersini](../../../README.md).

## Önemli Dosyalar

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) - React host
  araç seçimi, parametreler ve iframe yönetimi için.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) - Dış
  doğrulama ve çift yönlü ileti aktarımı sağlayan iframe proxy'si.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) - Sunucu bağlantısı,
  araç çağırma ve AppBridge kurulumu.

## Başlarken

Çalıştırın `npm test` Vitest 4 ile tema regresyon kontrolü için ve
`npm run build` her iki host sayfasını tür denetiminden geçirmek ve derlemek için.
Önce derleyip başlatın [Uygulama sunucusunu](../../../code/typescript/README.md).
Ardından, bu dizinden hostu başlatın:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Varsayılan olarak host, `http://127.0.0.1:3001/mcp` sabitlenmiş
`2026-07-28` keşfini kullanır; SSE veya eski sürüm geri dönüşü yoktur. Her iki host bağlantı noktası
8080 ve 8081 boş olmalıdır. Sunucular yalnızca `127.0.0.1` üzerine bağlanır ve
izin verilmeyen Hosts ve Origins isteklerini reddeder. Farklı MCP uç noktalarını bir JSON
dizisiyle `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Tarayıcıda sunucuyu ve `get-time` aracı seçin, ardından **Çağır
Aracını**. Döndürülen zaman damgasını ve görüntülenen arayüzü inceleyin; zaman damgası
değişir.

## Mimari

Bu örnek, kullanıcı arayüzünü yalıtmak için çift iframe korumalı alanı deseni kullanır:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Neden iki iframe??**

- Dış iframe ayrı bir origin'de çalışır ((8081 numaralı bağlantı noktası)), böylece doğrudan
  hosta erişimi engeller.
- İç iframe, HTML'yi `srcdoc` aracılığıyla alır ve korumalı alan
  öznitelikleriyle kısıtlanır.
- İletiler, bunları doğrulayıp aktaran dış iframe üzerinden akar.

Origin ayrımı ve korumalı alan kısıtlamaları, host DOM'una erişimi azaltır.
Harici uygulama içeriğine güvenmeden önce ileti doğrulamasını, CSP'yi, izin verilen kaynak etki alanlarını, yetkilendirmeyi,
ve dağıtım yapılandırmasını gözden geçirin.

## Sorun Giderme

Host bağlanamıyorsa, uygulama sunucusunun şu adreste çalıştığını kontrol edin
`http://127.0.0.1:3001/mcp` ve 8080 ile 8081 bağlantı noktalarının boş olduğunu kontrol edin.
Arayüz görünmüyorsa araç sonucunu inceleyin ve uygulama
sunucusunun kullanıcı arayüzünü yeniden derleyin.

## Anlayıp anlamadığınızı kontrol edin

iframe kısıtlamaları, bir uygulamanın güvenlik denetimlerinin incelenmesinin yerini tutar mı? Hayır.
İleti doğrulamasını, izinleri ve dağıtım ayarlarını da gözden geçirin.

## Özet

Host, bir MCP sunucusuna bağlanır ve ona bağlı uygulama kaynağını görüntüler.

## Sıradaki

Şuraya [MCP Apps dersine](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->