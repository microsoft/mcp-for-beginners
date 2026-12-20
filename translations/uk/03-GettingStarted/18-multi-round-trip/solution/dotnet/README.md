# Багаторазовий обмін даними з .NET

Цей урок відповідає [специфікації MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Дізнайтеся про `InputRequiredException`, захищений стан із обмеженим терміном дії та обробник SDK
для отримання даних від користувача, який запитує його рішення. Прочитайте про
[межі ідентичності та повторного відтворення](../../README.md#protect-continuation-state).

## Передумови та налаштування

Для стандартного засобу запуску тестів на основі стандартної бібліотеки використовуйте .NET SDK 10.0.404 і Python 3.13.17.
У цьому каталозі:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` і `ModelContextProtocol.AspNetCore` закріплено на версії
2.4.1, із цільовою платформою `net10.0`. Мінімальна підтримувана версія SDK — 2.0.0; у цьому прикладі використовується
новіша цільова платформа репозиторію. Під час компіляції попередження вважаються помилками.

## Запустіть

```powershell
dotnet run --no-build -- --client
```

Очікуйте `input_required: original request has ended`. Введіть `brief` коли з’явиться запит, а потім очікуйте
. Повторіть із `complete: brief note about MCP`. Повторіть із `decline`
або `cancel`; нотатка не має з’явитися. SDK відлунює стан і повторює спробу, лише коли
обробник повертає рішення користувача.

Для HTTP залиште цей сервер запущеним:

```powershell
dotnet run --no-build -- --http
```

В іншому терміналі:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

Взаємодія така сама. Зупиніть сервер клавішами Ctrl+C.

## Перевірте

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Очікуйте п’ять успішно пройдених тестів і `preview_note` інструмент. Тести запускають і зупиняють
власні сервери. Inspector перевіряє виявлення; тести клієнта SDK перевіряють
повний цикл обміну даними. Дивіться [джерела API та підтвердження](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Відмова від відповідальності**:
Цей документ було перекладено за допомогою сервісу штучного інтелекту для перекладу [Co-op Translator](https://github.com/Azure/co-op-translator). Хоча ми прагнемо до точності, будь ласка, майте на увазі, що автоматичні переклади можуть містити помилки або неточності. Оригінальний документ рідною мовою слід вважати авторитетним джерелом. Для критично важливої інформації рекомендується професійний людський переклад. Ми не несемо відповідальності за будь-які непорозуміння або неправильні тлумачення, що виникли внаслідок використання цього перекладу.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->