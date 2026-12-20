# Visual Studio Code için Microsoft Foundry Toolkit ile sunucu kullanma

Bu ders şu sürümü temel alır: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Düzey:** Başlangıç; isteğe bağlı. **Tahmini süre:** 45–90 dakika; şu süre hariç:
kurulum. **Ön koşul:** [İlk sunucunuz](../01-first-server/README.md).

**İsteğe bağlı yol:** Şuradan [ilk sunucunuz](../01-first-server/README.md);
ardından öğrenme yoluna [geri dönün](../README.md#your-learning-path).

Bir yapay zekâ aracısı oluştururken mesele yalnızca akıllı yanıtlar üretmek değildir; aracınıza harekete geçme olanağı da vermeniz gerekir. Model Context Protocol (MCP) işte burada devreye girer. MCP, aracıların tutarlı bir şekilde harici araçlara ve hizmetlere erişmesini kolaylaştırır. Bunu, aracınızı gerçekten *kullanabileceği* bir araç kutusuna takmak gibi düşünebilirsiniz.
Bu yalnızca bir benzetmedir; Microsoft Foundry Toolbox ürünü değildir. Şuraya bakın:
[Toolkit, Toolbox ve bridge karşılaştırması](#toolkit-vs-toolbox-vs-bridge).

Bir aracıyı hesap makinesi MCP sunucunuza bağladığınızı düşünün. Birdenbire aracınız, “47 çarpı 89 kaç eder?” gibi bir istem aldığında matematik işlemleri yapabilir; mantığı sabit kodlamaya veya özel API'ler oluşturmaya gerek kalmaz.

## Genel Bakış

Bu derste, bir hesap makinesi MCP sunucusunun şu araçla bir aracıya nasıl bağlanacağı ele alınır:
[Visual Studio Code için Microsoft Foundry Toolkit](https://aka.ms/AIToolkit),
böylece aracınız doğal dil aracılığıyla matematik işlemleri yapabilir.

Microsoft Foundry Toolkit, yerel ve bulutta barındırılan modellerle üretken yapay zekâ
uygulamalarının geliştirilmesini ve test edilmesini kolaylaştırır.

*Not*: Toolkit şu anda Python ve TypeScript MCP şablonlarını destekliyor.

## Toolkit, Toolbox ve bridge karşılaştırması

Birbirine benzeyen üç adın anlamları farklıdır
([sözlük](../../00-Introduction/glossary.md#foundry-toolkit)).

| Ad | Nedir? | Ne zaman kullanılır? | Daha fazla bilgi |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Bu derste kullanılan bir VS Code uzantısı | Düzenleyicinizde aracıları ve MCP sunucularını geliştirirsiniz | [Toolkit'e genel bakış](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Birçok araç için Foundry projesinde yönetilen bir MCP uç noktası: MCP sunucuları, OpenAPI, A2A, web araması ve daha fazlası | Birden fazla aracının tek bir yönetilen uç noktaya ihtiyacı olduğunda; Azure gerektirir (ücretli kaynaklar) | [Toolbox'a genel bakış](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Bir kurs yaklaşımı: barındırıcı kodunuz, MCP araçlarını Foundry aracısına işlev araçları olarak sunar | Her çağrıyı kodunuzun onaylamasını ve yürütmesini istediğinizde | [Ders 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) ve [işlev çağırma](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

Toolkit, bir toolbox için başlangıç kodu oluşturabilir. Toolbox'taki bir araç
`require_approval=always` engellemez `tools/call`, bu nedenle aracınızın kodu
[önce kullanıcıya sormalıdır](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Protokol notu:** Toolbox'ın MCP 2026-07-28 ile uyumluluğu
> test edilmemiştir; bu kurs herhangi bir uyumluluk iddiasında bulunmaz. Takibi şurada yapın:
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Öğrenme Hedefleri

Bu dersin sonunda şunları yapabileceksiniz:

- Microsoft Foundry Toolkit ile bir MCP sunucusunu kullanmak.
- MCP sunucusunun sağladığı araçları keşfedip kullanabilmesi için bir aracı yapılandırmasını ayarlamak.
- MCP araçlarını doğal dil aracılığıyla kullanmak.

## Yaklaşım

Genel olarak yaklaşımımız şöyle olacak:

- Bir aracı oluşturup sistem istemini tanımlayın.
- Hesap makinesi araçları içeren bir MCP sunucusu oluşturun.
- Agent Builder'ı MCP sunucusuna bağlayın.
- Aracının araç çağrısını doğal dil aracılığıyla test edin.

Harika, artık akışı anladığımıza göre, MCP aracılığıyla harici araçlardan yararlanacak ve yeteneklerini artıracak bir yapay zekâ aracısı yapılandıralım!

## Ön Koşullar

- [Visual Studio Code](https://code.visualstudio.com/)
- [Visual Studio Code için Microsoft Foundry Toolkit](https://aka.ms/AIToolkit)
- Python 3.13.17 ve model dağıtımı bulunan bir Microsoft Foundry projesi.
  Model istekleri ücretlendirmeye tabi olabilir.

## Alıştırma: Sunucu kullanma

Bu alıştırmada, Visual Studio Code içinde Microsoft Foundry Toolkit kullanarak
bir MCP sunucusundaki araçlarla bir yapay zekâ aracısı oluşturacak, çalıştıracak ve geliştireceksiniz.

### -0- Ön adım: Microsoft Foundry GPT-5.1 dağıtımı ekleyin

Bir Microsoft Foundry kaynağı oluşturun, **GPT-5.1**, modelini dağıtın ve dağıtımı
şuraya **My Models'a ekleyin**. Dağıtım seçerken
[model kullanım dışı bırakma takvimini](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
inceleyin.

1. Şuradan **Microsoft Foundry Toolkit'i** açın: **Etkinlik Çubuğu**.
1. bölümündeki **Katalog** başlığında, **Modeller'i** seçerek **Model Kataloğu'nu**. açın. **Modeller'in** seçilmesi, **Model Kataloğu'nu** yeni bir düzenleyici sekmesinde açar.
1. Microsoft Foundry projenize bağlanın ve **GPT-5.1** dağıtımınızı seçin.
1. Dağıtımı **+ Ekle** düğmesiyle **My Models** listenize ekleyin.
1. Etkinlik Çubuğu'nda **Etkinlik Çubuğu**, dağıtımın listede göründüğünü doğrulayın.

### -1- Aracı oluşturun

Agent Prompt Builder **Aracı (İstem) Oluşturucusu** kendi yapay zekâ destekli aracılarını oluşturup özelleştirmenizi sağlar. Bu bölümde yeni bir aracı oluşturacak ve konuşmayı yürütmesi için bir model atayacaksınız.

1. Şuradan **Microsoft Foundry Toolkit'i** açın: **Etkinlik Çubuğu**.
1. Araçlar **bölümünde** Aracı **İstem (Oluşturucusu'nu) seçin.**. Aracı **İstem (Oluşturucusu'nun) seçilmesi, Agent Prompt Builder'ı** yeni bir düzenleyici sekmesinde açar. **Aracı (İstem) Oluşturucusu'nda** yeni bir düzenleyici sekmesinde açılır.
1. Şu **+ Yeni Aracı** düğmesine tıklayın. Uzantı, **Komut Paleti**.
1. aracılığıyla bir kurulum sihirbazı başlatır. Ad olarak **Calculator Agent** girin ve **Enter**.
1. tuşuna basın. **Aracı (İstem) Oluşturucusu'nda**, GPT-5.1 **Foundry dağıtımınızı seçin.** Foundry dağıtımınızı seçin.

### -2- Aracı için sistem istemi oluşturun

Aracı oluşturduğunuza göre, kişiliğini ve amacını tanımlama zamanı. Bu bölümde, aracının amaçlanan davranışını (bu durumda bir hesap makinesi aracısını) açıklamak için **Sistem istemi oluştur** özelliğini kullanacak ve modele sistem istemini sizin için yazdıracaksınız.

1. İstemler **bölümünde,** Sistem istemi oluştur **düğmesine tıklayın. Bu düğme, aracı için yapay zekâdan yararlanarak sistem istemi oluşturan istem oluşturucuyu açar.** düğmesine tıklayın.
1. İstem oluştur **penceresinde şunu girin:** Şu düğmeye tıklayın: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Oluştur **düğmesi. Sağ alt köşede, sistem isteminin oluşturulduğunu doğrulayan bir bildirim görünür. İstem oluşturma işlemi tamamlandığında istem,** Sistem istemi **alanında görünür.** Aracı **İstem (Oluşturucusu) Sistem istemini**.
1. gözden geçirin ve gerekirse değiştirin. **gözden geçirin ve gerekirse değiştirin.** gözden geçirip gerekirse değiştirin.

### -3- Bir MCP sunucusu oluşturun

Aracınızın davranışını ve yanıtlarını yönlendirecek sistem istemini tanımladığınıza göre, şimdi araca pratik yetenekler kazandırma zamanı. Bu bölümde toplama, çıkarma, çarpma ve bölme işlemlerini gerçekleştiren araçlara sahip bir hesap makinesi MCP sunucusu oluşturacaksınız. Bu sunucu, doğal dildeki istemlere yanıt olarak aracınızın gerçek zamanlı matematik işlemleri yapmasını sağlayacak.

![Visual Studio Code için Microsoft Foundry Toolkit arayüzünün alt bölümünde Calculator Agent'ın ekran görüntüsü.](../../../../translated_images/tr/aitk-add-mcp-server.9742cfddfe808353.webp)

Microsoft Foundry Toolkit, MCP sunucuları oluşturmaya yönelik şablonlar içerir. Hesap makinesi MCP sunucusu için
Python şablonunu kullanacağız.

Bu yerel alıştırmada sunucuyu loopback adresine bağlı tutun. Hassas verileri istemlere
eklemeyin veya kimlik bilgilerini paylaşmayın; model sağlayıcısı istemleri alır.

*Not*: Toolkit şu anda Python ve TypeScript MCP şablonlarını destekliyor.

1. Araçlar **bölümünde,** Aracı **İstem (Oluşturucusu'nun) MCP Sunucusu**, düğmesine tıklayın. Uzantı, **+ Komut Paleti** aracılığıyla bir kurulum sihirbazı başlatır. **Sunucu Ekle'yi**.
1. seçin. **+ Yeni MCP Sunucusu Oluştur'u**.
1. seçin. **şablon olarak**.
1. python-weather'ı **seçin.** şablon olarak seçin.
1. MCP sunucusu şablonunu kaydetmek için **Varsayılan klasör'ü** seçin.
1. Sunucu için şu adı girin: **Calculator**
1. Yeni bir Visual Studio Code penceresi açılır. Şunu seçin: **Evet, yazarlara güveniyorum**.
1. Terminali kullanarak (**Terminal** > **Yeni Terminal**), bir sanal ortam oluşturun: `python -m venv .venv`
1. Terminali kullanarak sanal ortamı etkinleştirin:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Dosyasını açın: **pyproject.toml** ve bağımlılığın bu derste kullanılan 2.x Python SDK'sına sabitlendiğinden `mcp` emin olun: `"mcp[cli]>=2.3.0,<3"`.
1. Terminali kullanarak bağımlılıkları yükleyin: `pip install -e .[dev]`
1. Etkinlik Çubuğu'ndaki **Gezgin** görünümünde **src**, dizinini genişletin ve **server.py** dosyasını seçerek **dosyayı düzenleyicide açın.** dosyayı düzenleyicide açın.
1. Dosyadaki kodu **server.py** aşağıdakiyle değiştirip kaydedin:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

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
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Dosyasını açın: **src/\_\_init\_\_.py**. mcp 2.x sürümünde, `host` ve `port` öznitelikleri `server.run()` üzerinde ayarlanmak yerine `server.settings`özniteliğine aktarılır. Şablon `server.settings.port = port` ve `server.settings.host = "127.0.0.1"`özniteliklerini içeriyorsa bu iki satırı kaldırın ve sunucunun kullanımdan kaldırılmış SSE aktarımı `server.run(...)` yerine Streamable HTTP aktarımını kullanması için aynı dalda (çağrısını `/mcp`) değiştirin:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Dosyasını açın: **.aitk/mcp.json**. Sunucu girdisi, URL'si şu şekilde biten `"type": "sse"` özniteliğini kullanıyorsa, Agent Builder'ın Streamable HTTP uç noktasına bağlanması için `/sse`bunu değiştirin (şablonun oluşturduğu sunucu adını ve bağlantı noktasını koruyun):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Aracıyı hesap makinesi MCP sunucusuyla çalıştırın

Artık aracınız araçlara sahip olduğuna göre, onları kullanma zamanı! Bu bölümde, aracının hesap makinesi MCP sunucusundaki uygun aracı kullanıp kullanmadığını test edip doğrulamak için aracıya istemler göndereceksiniz.

![Microsoft Foundry Toolkit'te MCP hesap makinesi araçlarını çağıran Calculator Agent'ın ekran görüntüsü.](../../../../translated_images/tr/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Hesap makinesi MCP sunucusunu yerel makinenizde çalıştıracaksınız. **Aracı
Oluşturucusu** sunucuya bağlanan bir MCP istemcisi barındırır.

1. MCP sunucusunda hata ayıklamayı başlatmak için `F5` tuşuna basın. **Aracı (İstem) Oluşturucusu** yeni bir düzenleyici sekmesinde açılır. Sunucunun durumu terminalde görünür.
1. Aracı **Kullanıcı istemi** alanına **İstem (Oluşturucusu'nda) şu istemi girin:**, şu istemi girin: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Aracının yanıtını oluşturmak için **Çalıştır** düğmesine tıklayın.
1. Aracı çıktısını gözden geçirin. Doğru aritmetik sonuç **$55**.
1. Araç çağrısı ayrıntılarını inceleyin. Model farklı araçlar seçebilir veya araç
   kullanmadan yanıt verebilir. Araç tabanlı bir çalıştırma şu adımları izleyebilir:
    - Aracı, **çarpma** ve **çıkarma** araçlarını seçer.
    - İlgili `a` ve `b` değerler, **çarpma** aracına atanır.
    - İlgili `a` ve `b` değerler, **çıkarma** aracına atanır.
    - Her araçtan gelen yanıt, ilgili **Araç Yanıtı**.
    - Modelin son çıktısı, son **Model Yanıtı**.
1. Ek istemler göndererek aracıyı daha fazla test edin. Var olan istemi, **Kullanıcı istemi** alanına tıklayıp mevcut istemi değiştirerek düzenleyebilirsiniz.
1. Aracıyı test etmeyi bitirdiğinizde sunucuyu şu yolla durdurabilirsiniz: **terminalde** çıkmak için **CTRL/CMD+C** girerek.

## Sorun Giderme

Bağımlılık yüklemesi başarısız olursa Python sürümünü ve terminal
çıktısını kontrol edin, ardından sanal ortamı etkinleştirip yeniden deneyin. Aracı
bağlanamıyorsa oluşturulan bağlantı noktasını ve sunucunun terminal çıktısını kontrol edin.

## Ödev

Şu dosyaya ek bir araç girdisi eklemeyi deneyin: **server.py** dosyası (örneğin, bir sayının karekökünü döndürme). Aracının yeni aracınızı (veya var olan araçları)kullanmasını gerektirecek ek istemler gönderin. Eklenen araçların yüklenmesi için sunucuyu yeniden başlatmayı unutmayın.

## Çözüm

[Çözüm](./solution/README.md)

## Önemli Noktalar

Bu bölümden çıkarılacak önemli noktalar şunlardır:

- Microsoft Foundry Toolkit, MCP sunucularını ve araçlarını kullanabilir.
- MCP sunucularına yeni araçlar ekleyerek aracının yeteneklerini değişen gereksinimleri karşılayacak şekilde genişletebilirsiniz.
- Microsoft Foundry Toolkit, özel araçlar oluşturmaya yönelik MCP sunucusu şablonları içerir.

## Anladıklarınızı Kontrol Edin

Çalışan bir sunucuya araç ekledikten sonra ne yapmalısınız? Sunucuyu yeniden başlatın,
ardından barındırıcının yeni aracı keşfedip çağırdığını kontrol edin.

## Ek Kaynaklar

- [Microsoft Foundry Toolkit belgeleri](https://aka.ms/AIToolkit/doc)

## Sırada Ne Var?

Öğrenme yoluna [geri dönerek](../README.md#your-learning-path) devam edin
temel dersler ve güvenlik aşaması.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->