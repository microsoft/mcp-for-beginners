# 📘 Ödev Çözümü: Hesap Makinesi MCP Sunucunuza Kare Kök Aracı Ekleme

Bu ders şu sürümü temel alır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Önce [Foundry Toolkit alıştırmasını](../README.md) tamamlayın. Aşağıdaki Python
parçası bir hesap makinesi sunucusunu genişletir; bir başlangıç bloğu ekleyene kadar tam bir uygulama değildir.
Bir başlangıç bloğu ekleyene kadar tam bir uygulama değildir.

## Neler öğreneceksiniz

Bir karekök aracı kaydetmeyi ve negatif girdileri işlemeyi.

## Ön koşullar

Python 3.13.17 sürümünü ve şu belgede açıklanan ortamı kullanın:
[Python hesap makinesi kurulumu](../../samples/python/README.md).

## Genel Bakış
Bu ödevde, bir sayının karekökünü hesaplayan yeni bir araç ekleyerek hesap makinesi MCP sunucunuzu geliştirdiniz. Bu ekleme, yapay zekâ aracınızın “16'nın karekökü kaç?” veya “√49'u hesapla” gibi daha gelişmiş matematik sorgularını doğal dil istemleriyle işlemesini sağlar.

## 🛠️ Kare Kök Aracını Uygulama
Bu işlevi eklemek için server.py dosyanızda yeni bir araç işlevi tanımladınız. İşte uygulaması:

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

Bu örneği bir stdio sunucusu olarak çalıştırmak için kodu şu adla kaydedin: `server.py` ve şunu ekleyin:

```python
if __name__ == "__main__":
    server.run()
```

Şunu kullanın: [Python hesap makinesi kurulumu](../../samples/python/README.md) bir
sanal ortam oluşturmak ve sabitlenmiş SDK'yı yüklemek için. Çalıştırmayı `python server.py` dosyanızın bulunduğu dizinden başlatın. Program
standart girdide bir MCP istemcisini bekler; web sayfası açmaz.
standart girdide bir MCP istemcisini bekler; web sayfası açmaz.

## 🔍 Nasıl Çalışır

- **Şu modülü içe aktarın: `math` modülünü**: Temel aritmetiğin ötesinde matematiksel işlemler gerçekleştirmek için Python'un yerleşik `math` modülü bulunur. Bu modül, çeşitli matematik işlevleri ve sabitleri içerir. Bu modülü `import math`ile içe aktararak `math.sqrt()`gibi, bir sayının karekökünü hesaplayan işlevlere erişebilirsiniz.
- **İşlev Tanımı**: Şu dekoratör: `@server.tool()` dekoratörü, `sqrt` işlevini yapay zekâ aracınızın erişebileceği bir araç olarak kaydeder.
- **Girdi Parametresi**: İşlev, tek bir `a` türündeki argümanı kabul eder. `float`.
- **Hata İşleme**: Eğer `a` negatifse, işlev `ToolError`
  çağırmak yerine bir `math.sqrt()` hatası oluşturur. Desteklenmeyen bir değerle
  çağırmaz. Hatanın istemcinizde nasıl gösterildiğini görmek için araç sonucunu inceleyin.
- **Dönüş Değeri**: Negatif olmayan girdiler için işlev, `a` değerinin karekökünü Python'un yerleşik `math.sqrt()` yöntemini kullanarak döndürür.

## 🔄 Sunucuyu Yeniden Başlatma
Yeni `sqrt` aracı ekledikten sonra, aracının bu yeni işlevselliği tanımasını ve kullanabilmesini sağlamak için MCP sunucunuzu yeniden başlatmanız önemlidir.

## 💬 Yeni Aracı Test Etmek İçin Örnek İstemler
Karekök işlevini test etmek için kullanabileceğiniz bazı doğal dil istemleri şunlardır:

- “25'in karekökü kaç?”
- “81'in karekökünü hesapla.”
- “0'ın karekökünü bul.”
- “2,25'in karekökü kaç?”

Aracı çağırmayı seçebilir; `sqrt`kontrol etmek için araç çağrısı ayrıntılarını inceleyin.
Örneğin, `sqrt(25)` şunu döndürür: `5.0`; negatif bir girdi ise `ToolError`.

## Sorun Giderme

İstemci `sqrt`öğesini görmüyorsa, değişikliklerinizi kaydettikten sonra sunucuyu yeniden başlatın
ve istemcinin güncellenmiş `server.py`.

## Anladığınızı kontrol edin

Şu işlev `sqrt` negatif bir sayı aldığında ne olur? Sayısal bir sonuç döndürmek yerine `ToolError`
hatası oluşturur.

## ✅ Özet
Bu ödevi tamamlayarak şunları yaptınız:

- Hesap makinesi MCP sunucunuzu yeni bir `sqrt` aracıyla genişlettiniz.
- Yapay zekâ aracınızın karekök hesaplamalarını doğal dil istemleriyle yapabilmesini sağladınız.
- Ek işlevler eklemek için yeni araçlar ekleme ve sunucuyu yeniden başlatma pratiği yaptınız.

Aracınızın özelliklerini geliştirmeye devam etmek için üs alma veya logaritma işlevleri gibi başka matematik araçları ekleyerek denemeler yapabilirsiniz.!

## Sırada ne var?

Şuraya dönün: [Foundry Toolkit dersi](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->