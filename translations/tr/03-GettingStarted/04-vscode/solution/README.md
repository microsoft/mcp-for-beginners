# VS Code yapılandırma örneği

Bu ders şu sürümü hedefler: [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

VS Code'da Copilot için yerel bir sunucu yapılandırın, ardından eski
düzenleyici tarafından yönetilen yapılandırma biçimini karşılaştırın.

## Öğrenecekleriniz

Bir stdio sunucusu ekleyin ve araç çağrısının sonucunu kontrol edin.

## Ön koşullar

Copilot yüklü VS Code'u ve [TypeScript ilk sunucusunu](../../01-first-server/solution/typescript/README.md)
tam bir depo klonunda oluşturmuş olun.

## Güncel Copilot kurulumu

Şunu oluşturun: [TypeScript ilk sunucusu](../../01-first-server/solution/typescript/README.md).
Bir Copilot oturumunda şunu çalıştırın: **MCP: Add Server**, seçin: **Command (stdio)**,
ve ardından şunu girin: `node` ve derlenmiş dosyanın mutlak yolunu belirtin. `build/index.js`.
Adını `hello-mcp` olarak belirleyin ve şunu seçin: **Global** > **Copilot Global**. Copilot'tan
şunu kullanmasını isteyin: `add` aracını kullanıp araç sonucunu kontrol edin. Tüm adımlar için şu [derse](../README.md)
bakın.

## Eski yapılandırma örneği

Aşağıdaki yapılandırma, kullanımdan kaldırılmış
Local harness için düzenleyici tarafından yönetilen eski bir örnektir. Uygun girdiler Copilot'a iletilebilir, ancak .NET örneğindeki
Local'a özgü giriş istemi iletilemez. Yeniden kullanmadan önce
[yapılandırma başvuru belgesine](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
bakın.

### Eski düzenleyici tarafından yönetilen mcp.json

Başvuru amacıyla kullanabileceğiniz bir dosya şöyle: [mcp.json](../../../../../03-GettingStarted/04-vscode/solution/mcp.json). Bunu, VS Code'da açtığınız çalışma alanındaki bir `.vscode` klasöre kopyalayın.

Sunucu girdisini gerektiği gibi değiştirerek sunucunuza yönlendirin; çalıştırmak için tam komut da buna dahildir. Mutlak bir yol ya da `${workspaceFolder}`şu türden göreli bir yol kullanın: `build/index.js` yalnızca açtığınız çalışma alanı sunucunun kendi klasörü olduğunda işe yarar.

Yukarıda belirtilen örnek dosyada sunucu girdisi şöyle görünür. Depoyu çalışma alanı olarak açtığınızı varsayar ve TypeScript sunucusunu şu konumdan başlatır: [01-first-server](../../../../../03-GettingStarted/01-first-server/solution/typescript), bu nedenle önce sunucuyu derleyin:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

<details>
<summary>node.js</summary>

```json
{
    "servers": {
        "hello-mcp": {
            "type": "stdio",
            "command": "node",
            "args": [
                "${workspaceFolder}/03-GettingStarted/01-first-server/solution/typescript/build/index.js"
            ]
        }
    }
}
```

</details>

<details>
<summary>.NET</summary>

Komuttan alınabilecek GitHub depo kök dizinini girmeniz gerekebilir: `git rev-parse --show-toplevel`.

```jsonc
{
  "inputs": [
    {
      "type": "promptString",
      "id": "repository-root",
      "description": "The absolute path to the repository root"
    }
  ],
  "servers": {
    "calculator-mcp-dotnet": {
      "type": "stdio",
      "command": "dotnet",
      "args": [
        "run",
        "--project",
        "${input:repository-root}/03-GettingStarted/02-client/solution/server/server.csproj"
      ]
    }
  }
}
```

</details>

node.js girdisi şunu çalıştırmaya karşılık gelir: `node <repository-root>/03-GettingStarted/01-first-server/solution/typescript/build/index.js`.NET girdisi ayrıca şunu kullanarak da çalışır: `${workspaceFolder}` yerine `${input:repository-root}` depoyu çalışma alanı olarak açtığınızda.

- Sunucu girdisini, sunucu dosyanızın konumuna veya seçtiğiniz çalışma zamanına ve sunucu konumuna bağlı olarak sunucunuzu başlatmak için gerekenlere göre değiştirin.

## Eski sunucudaki özellikleri kullanma

- Şuna tıklayın: `play` simgesi; ekledikten sonra *mcp.json* şuraya: *.vscode* klasörüne,

    Kullanılabilir araç sayısının arttığını görmek için araç simgesindeki değişikliği gözlemleyin. Araç simgesi, GitHub Copilot'ta sohbet alanının hemen üstünde bulunur.

## Eski arayüzde araç çalıştırma

- Sohbet pencerenize, aracınızın açıklamasıyla eşleşen bir istem yazın. Örneğin, aracı tetiklemek için `add` "20'ye 3 ekle" gibi bir şey yazın.

    Sohbet metin kutusunun üstünde, aracı çalıştırmak üzere seçmenizi isteyen bir araç gösterilmelidir; örneği aşağıda görebilirsiniz:

    ![Aracı çalıştırma onayı isteyen eski sohbet arayüzü.](../../../../../translated_images/tr/vscode-agent.d5a0e0b897331060.webp)

    Aracı seçtiğinizde, önceki örnekteki gibi bir istem verdiyseniz "23" sayısal sonucu gösterilmelidir.

## Sorun giderme

Copilot sunucuyu başlatamıyorsa sunucunun derlendiğini ve
yapılandırılmış mutlak yolun şunu gösterdiğini kontrol edin: `build/index.js`.

## Anladığınızı kontrol edin

Şu ifade neyi `${workspaceFolder}` belirtir? Düzenleyici tarafından yönetilen örnekte bu,
VS Code'da açtığınız klasördür; dolayısıyla sunucu yolu bu klasöre göreli olmalıdır.
Yerel Copilot yapılandırması farklı bir biçim kullanır.

## Özet

Güncel Copilot kurulumu ile düzenleyici tarafından yönetilen eski yapılandırma, sunucu kaydetmek için farklı
biçimler kullanır.

## Sırada ne var?

Şununla devam edin: [stdio aktarımı](../../05-stdio-server/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Feragatname**:
Bu belge, AI çeviri hizmeti [Co-op Translator](https://github.com/Azure/co-op-translator) kullanılarak çevrilmiştir. Doğruluk için çaba sarf etsek de, otomatik çevirilerin hata veya yanlışlık içerebileceğini lütfen unutmayınız. Orijinal belge, kendi dilinde yetkili kaynak olarak kabul edilmelidir. Kritik bilgiler için profesyonel insan çevirisi önerilir. Bu çevirinin kullanımı sonucu ortaya çıkabilecek yanlış anlamalardan veya yanlış yorumlamalardan sorumlu değiliz.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->