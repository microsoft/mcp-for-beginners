# ការដំឡើងកម្មវិធីម៉ាស៊ីនភ្ញៀវ MCP ដែលពេញនិយម

មេរៀននេះផ្តោតលើ [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**កម្រិត:** កម្រិតដំបូង; ជាជម្រើស។ **ការប៉ាន់ស្មានពេលវេលា:** ៤៥–៩០ នាទី ដោយមិនរាប់បញ្ចូល
ការដំឡើង។ **តម្រូវការជាមុន:** [ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../01-first-server/README.md).

**ផ្លូវស្រេចចិត្ត:** ចាប់ពី [ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../01-first-server/README.md);
បន្ទាប់មកត្រឡប់ទៅ [ផ្លូវសិក្សា](../README.md#your-learning-path).

> [!NOTE]
> ឧទាហរណ៍ HTTP ក្នុងមគ្គុទ្ទេសក៍នេះប្រើ **Streamable HTTP** transport ដែលបម្រើនៅ
> របស់ម៉ាស៊ីនមេ `/mcp` ចំណុចបញ្ចប់ (ឧទាហរណ៍ `http://localhost:8080/mcp`)។
> transport HTTP+SSE ចាស់ (`/sse` ចំណុចបញ្ចប់) ត្រូវបានដកចេញពី MCP spec
> `2025-03-26`; ប្រើវាតែជាមួយម៉ាស៊ីនមេចាស់ៗដែលមិនទាន់បានប្ដូរទៅប្រើ transport ថ្មីប៉ុណ្ណោះ។
> ឧទាហរណ៍ `localhost` ប្រើតែក្នុងម៉ាស៊ីនមូលដ្ឋានប៉ុណ្ណោះ។ ម៉ាស៊ីនមេពីចម្ងាយត្រូវការ HTTPS និង
> ការផ្ទៀងផ្ទាត់អត្តសញ្ញាណ និងការអនុញ្ញាតដែលសមស្រប។

មគ្គុទ្ទេសក៍នេះបង្ហាញពីរបៀបកំណត់រចនាសម្ព័ន្ធ និងប្រើម៉ាស៊ីនមេ MCP ជាមួយកម្មវិធីម៉ាស៊ីន AI ដែលពេញនិយម
នីមួយៗ។ ម៉ាស៊ីននីមួយៗមានវិធីកំណត់រចនាសម្ព័ន្ធផ្ទាល់ខ្លួន។ សូមពិនិត្យមើល
ឯកសាររបស់វា ដើម្បីដឹងថាគាំទ្រកំណែពិធីការ និងលក្ខណៈពិសេសរបស់ម៉ាស៊ីនមេដែរឬទេ។

## អ្វីដែលអ្នកនឹងរៀន

កំណត់អត្តសញ្ញាណម៉ាស៊ីន និងម៉ាស៊ីនភ្ញៀវ MCP របស់វា ជ្រើសរើសការតភ្ជាប់ក្នុងម៉ាស៊ីនមូលដ្ឋាន ឬតាម HTTP ហើយ
ពិនិត្យមើលសិទ្ធិដែលម៉ាស៊ីនមេត្រូវការ មុនពេលតភ្ជាប់។

## តើ MCP Host ជាអ្វី?

ជា **MCP host** គឺជាកម្មវិធី AI ដែលបង្កើតម៉ាស៊ីនភ្ញៀវ MCP មួយសម្រាប់ម៉ាស៊ីនមេនីមួយៗដែលវា
តភ្ជាប់ទៅ។ Host គឺជាចំណុចប្រទាក់ដែលអ្នកប្រើ; ម៉ាស៊ីនភ្ញៀវ
ផ្លាស់ប្ដូរសារជាមួយម៉ាស៊ីនមេ ដែលផ្ដល់ឧបករណ៍ និងទិន្នន័យ។

```mermaid
flowchart LR
    User[👤 User] --> Host[🖥️ MCP Host]
    Host --> C1[MCP Client A] --> S1[MCP Server A]
    Host --> C2[MCP Client B] --> S2[MCP Server B]
    Host --> C3[MCP Client C] --> S3[MCP Server C]
    
    subgraph "Popular Hosts"
        H1[Claude Desktop]
        H2[VS Code]
        H3[Cursor]
        H4[Cline]
        H5[Windsurf]
    end
```

## តម្រូវការជាមុន

- ម៉ាស៊ីនមេ MCP សម្រាប់តភ្ជាប់ (សូមមើល [Module 3.1 - First Server](../01-first-server/README.md))
- កម្មវិធី host បានដំឡើងនៅលើប្រព័ន្ធរបស់អ្នក
- ការយល់ដឹងជាមូលដ្ឋានអំពីឯកសារកំណត់រចនាសម្ព័ន្ធ JSON

---

## ១. Claude Desktop

**Claude Desktop** គឺជាកម្មវិធីកុំព្យូទ័រផ្លូវការរបស់ Anthropic ដែលគាំទ្រ MCP ដោយផ្ទាល់។

### ដំឡើង Claude Desktop

1. ទាញយក Claude Desktop ពី [claude.ai/ទាញយក](https://claude.ai/download)
2. ដំឡើង ហើយចូលដោយប្រើគណនី Anthropic របស់អ្នក

### កំណត់រចនាសម្ព័ន្ធ Claude Desktop

Claude Desktop ប្រើឯកសារកំណត់រចនាសម្ព័ន្ធ JSON ដើម្បីកំណត់ម៉ាស៊ីនមេ MCP។
ទីតាំង និងឈ្មោះម៉ាស៊ីនមេក្នុងឧទាហរណ៍ខាងក្រោមគ្រាន់តែជាតម្លៃជំនួសប៉ុណ្ណោះ; ជំនួសវាដោយ
ពាក្យបញ្ជាសម្រាប់ម៉ាស៊ីនមេដែលអ្នកបានដំឡើង។ ពិនិត្យពាក្យបញ្ជានីមួយៗមុនពេលដំណើរការវា។

**ទីតាំងឯកសារកំណត់រចនាសម្ព័ន្ធ:**
- **macOS**: `~/Library/Application Support/Claude/claude_desktop_config.json`
- **Windows**: `%APPDATA%\Claude\claude_desktop_config.json`
- **Linux**: `~/.config/Claude/claude_desktop_config.json`

**ឧទាហរណ៍ការកំណត់រចនាសម្ព័ន្ធ:**

```json
{
  "mcpServers": {
    "calculator": {
      "command": "python",
      "args": ["-m", "mcp_calculator_server"],
      "env": {
        "PYTHONPATH": "/path/to/your/server"
      }
    },
    "weather": {
      "command": "node",
      "args": ["/path/to/weather-server/build/index.js"]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

### ជម្រើសកំណត់រចនាសម្ព័ន្ធ

| វាល | ការពិពណ៌នា | ឧទាហរណ៍ |
|-------|-------------|---------|
| `command` | កម្មវិធីដែលត្រូវដំណើរការ | `"python"`, `"node"`, `"npx"` |
| `args` | អាគុយម៉ង់បន្ទាត់ពាក្យបញ្ជា | `["-m", "my_server"]` |
| `env` | អថេរបរិស្ថាន | `{"API_KEY": "xxx"}` |
| `cwd` | ថតធ្វើការ | `"/path/to/server"` |

> **ម៉ាស៊ីនមេពីចម្ងាយ:** `claude_desktop_config.json` បើកដំណើរការ (stdio)
> ម៉ាស៊ីនមេក្នុងម៉ាស៊ីនមូលដ្ឋាន។ ដើម្បីតភ្ជាប់ Claude Desktop ទៅម៉ាស៊ីនមេ Streamable HTTP ពីចម្ងាយ សូមបើក
> **ការកំណត់ → Connectors → Add custom connector** ហើយបញ្ចូល
> `https://.../mcp` URL របស់ម៉ាស៊ីនមេ។ សូមមើល [តភ្ជាប់ទៅម៉ាស៊ីនមេ MCP ពីចម្ងាយ](https://modelcontextprotocol.io/docs/develop/connect-remote-servers).

### សាកល្បងការដំឡើងរបស់អ្នក

1. រក្សាទុកឯកសារកំណត់រចនាសម្ព័ន្ធ
2. ចាប់ផ្ដើម Claude Desktop ឡើងវិញទាំងស្រុង (បិទហើយបើកឡើងវិញ)
3. បើកការសន្ទនាថ្មី
4. រកមើលរូបតំណាង 🔌 ដែលបង្ហាញថាម៉ាស៊ីនមេបានតភ្ជាប់
5. សាកសួរ Claude ឱ្យប្រើឧបករណ៍ណាមួយរបស់អ្នក

### ការដោះស្រាយបញ្ហា Claude Desktop

**ម៉ាស៊ីនមេមិនបង្ហាញឡើយ:**
- ពិនិត្យវាក្យសម្ពន្ធឯកសារកំណត់រចនាសម្ព័ន្ធដោយប្រើកម្មវិធីផ្ទៀងផ្ទាត់ JSON
- ប្រាកដថាផ្លូវពាក្យបញ្ជាត្រឹមត្រូវ
- ពិនិត្យកំណត់ហេតុ Claude Desktop៖ Help → Show Logs

**ម៉ាស៊ីនមេគាំងពេលចាប់ផ្ដើម:**
- សាកល្បងម៉ាស៊ីនមេដោយដៃក្នុង terminal ជាមុនសិន
- ពិនិត្យថាអថេរបរិស្ថានត្រូវបានកំណត់ត្រឹមត្រូវ
- ប្រាកដថាបានដំឡើងភាពអាស្រ័យទាំងអស់

---

## ២. VS Code ជាមួយ GitHub Copilot

VS Code គាំទ្រ MCP តាមរយៈផ្នែកបន្ថែម GitHub Copilot Chat។

### តម្រូវការជាមុនរបស់ VS Code

1. បានដំឡើង VS Code 1.99 ឬថ្មីជាងនេះ
2. បានដំឡើងផ្នែកបន្ថែម GitHub Copilot
3. បានដំឡើងផ្នែកបន្ថែម GitHub Copilot Chat

### កំណត់រចនាសម្ព័ន្ធ VS Code

សម្រាប់វគ្គ Copilot ថ្មី សូមអនុវត្តតាម [មេរៀន VS Code](../04-vscode/README.md)
ហើយប្រើការកំណត់រចនាសម្ព័ន្ធ Copilot ដើម។ ឧទាហរណ៍ខាងក្រោមប្រើទម្រង់ចាស់
ដែលកម្មវិធីកែសម្រួលគ្រប់គ្រង សម្រាប់ Local harness ដែលបានលែងប្រើ; ធាតុដែលមានសិទ្ធិប្រើប្រាស់
អាចបញ្ជូនបន្តទៅ Copilot បាន។ សូមមើល [ឯកសារយោងការកំណត់រចនាសម្ព័ន្ធ](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
សម្រាប់ទម្រង់ និងដែនកំណត់ផ្សេងៗ។

**ការកំណត់រចនាសម្ព័ន្ធ workspace ចាស់** (`.vscode/mcp.json`):

```json
{
  "servers": {
    "my-calculator": {
      "type": "stdio",
      "command": "python",
      "args": ["-m", "mcp_calculator_server"]
    },
    "my-remote-server": {
      "type": "http",
      "url": "http://localhost:8080/mcp"
    }
  }
}
```

ប្រើ `"type": "http"` សម្រាប់ម៉ាស៊ីនមេដែលប្រើ transport Streamable HTTP និង `"type": "sse"` ប្រើតែជាមួយម៉ាស៊ីនមេដែលនៅតែប្រើ transport HTTP+SSE ចាស់ប៉ុណ្ណោះ។

**ការកំណត់រចនាសម្ព័ន្ធអ្នកប្រើចាស់:** ធាតុអ្នកប្រើដែលកម្មវិធីកែសម្រួលគ្រប់គ្រង ប្រើទម្រង់
`servers` ដូចគ្នា ឧទាហរណ៍៖

```json
{
  "servers": {
    "memory": {
      "type": "stdio",
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    }
  }
}
```

សូមមើល [ប្រើម៉ាស៊ីនមេ MCP ក្នុង VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers) សម្រាប់ជម្រើសទាំងអស់។

### ប្រើ MCP ក្នុង VS Code

1. បើកវគ្គជជែក ហើយជ្រើសរើស **Copilot** ជាគោលដៅវគ្គ។
2. ជ្រើសរើស **Configure Tools** ក្នុងប្រអប់បញ្ចូលការជជែក ដើម្បីមើលឧបករណ៍ MCP ហើយបើក ឬបិទឧបករណ៍ទាំងនោះ
3. ប្រើភាសាធម្មតាដើម្បីហៅឧបករណ៍៖ «គណនា ២៥ * គុណនឹង ៤៨ ដោយប្រើម៉ាស៊ីនគិតលេខ»

### ការដោះស្រាយបញ្ហា VS Code

**ម៉ាស៊ីនមេ MCP មិនដំណើរការ:**
- ពិនិត្យផ្ទាំង Output → "MCP" ដើម្បីមើលកំណត់ហេតុកំហុស
- ផ្ទុកបង្អួចឡើងវិញ៖ Ctrl+Shift+P → "Developer: Reload Window"
- ផ្ទៀងផ្ទាត់ថាម៉ាស៊ីនមេដំណើរការដាច់ដោយឡែកជាមុនសិន

---

## ៣. Cursor

**Cursor** គឺជាកម្មវិធីកែសម្រួលកូដដែលផ្ដោតលើ AI និងមានការគាំទ្រ MCP ស្រាប់។

### ដំឡើង Cursor

1. ទាញយក Cursor ពី [cursor.com](https://cursor.com)
2. ដំឡើង ហើយចូលគណនី

### កំណត់រចនាសម្ព័ន្ធ Cursor

Cursor ប្រើទម្រង់កំណត់រចនាសម្ព័ន្ធស្រដៀងនឹង Claude Desktop។

**ទីតាំងឯកសារកំណត់រចនាសម្ព័ន្ធ:**
- **macOS**: `~/.cursor/mcp.json`
- **Windows**: `%USERPROFILE%\.cursor\mcp.json`
- **Linux**: `~/.cursor/mcp.json`

**ឧទាហរណ៍ការកំណត់រចនាសម្ព័ន្ធ:**

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/path/to/allowed/directory"]
    },
    "github": {
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${env:GITHUB_PAT}"
      }
    }
  }
}
```

ធាតុ `github` ប្រើម៉ាស៊ីនមេ MCP ពីចម្ងាយផ្លូវការរបស់ GitHub ([github/github-mcp-server](https://github.com/github/github-mcp-server)); កញ្ចប់ npm ចាស់ `@modelcontextprotocol/server-github` ត្រូវបានទុកចោលក្នុងប័ណ្ណសារ និងលែងមានការថែទាំ។ `${env:GITHUB_PAT}` អាន GitHub personal access token ពីបរិស្ថានរបស់អ្នក ដូច្នេះ token មិនត្រូវបានរក្សាទុកក្នុងឯកសារទេ។

### ប្រើ MCP ក្នុង Cursor

1. បើកការជជែក AI របស់ Cursor (Ctrl+L / Cmd+L)
2. ឧបករណ៍ MCP បង្ហាញដោយស្វ័យប្រវត្តិក្នុងការណែនាំ
3. ស្នើឱ្យ AI បំពេញកិច្ចការដោយប្រើម៉ាស៊ីនមេដែលបានតភ្ជាប់

---

## ៤. Cline

**Cline** គឺជាភ្នាក់ងារសរសេរកូដប្រភពបើកចំហ ដែលដំណើរការជាផ្នែកបន្ថែម VS Code ជាកម្មវិធីជំនួយ JetBrains និងជាឧបករណ៍បន្ទាត់ពាក្យបញ្ជា។ ទាំងអស់នេះប្រើការគាំទ្រ MCP ដូចគ្នា។ ផ្នែកខាងក្រោមប្រើ CLI។

### ដំឡើង Cline

```bash
npm install -g cline
```

### កំណត់រចនាសម្ព័ន្ធ Cline

ចូលគណនី ឬកំណត់រចនាសម្ព័ន្ធអ្នកផ្ដល់ម៉ូដែលជាមុនសិន៖

```bash
cline auth
```

បន្ថែមម៉ាស៊ីនមេ MCP ដោយប្រើអ្នកជំនួយការអន្តរកម្ម។ សម្រាប់ម៉ាស៊ីនមេ stdio អ្វីៗទាំងអស់បន្ទាប់ពី `--` គឺជាពាក្យបញ្ជា និងអាគុយម៉ង់របស់វា; ម៉ាស៊ីនមេពីចម្ងាយត្រូវកំណត់ transport និង URL៖

```bash
# stdio server started by Cline
cline mcp install calculator -- python /path/to/server.py

# remote Streamable HTTP server
cline mcp install my-remote-server --transport http http://localhost:8080/mcp

# open the MCP settings wizard
cline mcp
```

អ្នកជំនួយការនេះត្រូវការស្ថានីយអន្តរកម្ម (TTY).

### ប្រើ Cline

```bash
# Start an interactive session
cline -i

# Single task
cline "Calculate the square root of 144 using the calculator"
```

សូមមើល `cline --help` និង [cline.bot](https://cline.bot) សម្រាប់ជម្រើសទាំងអស់។

---

## ៥. Windsurf

**Windsurf** គឺជាកម្មវិធីកែសម្រួលកូដមួយទៀតដែលដំណើរការដោយ AI និងគាំទ្រ MCP។

### កំណត់រចនាសម្ព័ន្ធ Windsurf

Windsurf ឥឡូវនេះជាផ្នែកមួយរបស់ Devin Desktop ហើយការដំឡើង MCP របស់វាបានផ្លាស់ប្ដូរ។ ម៉ាស៊ីនមេ MCP ត្រូវបានកំណត់រចនាសម្ព័ន្ធក្នុងឯកសារ `mcp_config.json` មួយ សម្រាប់គម្រោង ឬ (ដែលបានដាក់បញ្ចូលទៅក្នុងឃ្លាំងកូដ) ឬសម្រាប់អ្នកប្រើ។ ទីតាំង និងទម្រង់ឯកសារត្រូវបានពិពណ៌នានៅក្នុង [ឯកសារ MCP](https://docs.windsurf.com/windsurf/cascade/mcp)។ វាគាំទ្រ transport stdio, Streamable HTTP និង SSE។

---

## ការប្រៀបធៀបប្រភេទ Transport

ពិនិត្យឯកសារបច្ចុប្បន្នរបស់ host ដើម្បីដឹងថា transport និងកំណែពិធីការណាខ្លះ
ត្រូវបានគាំទ្រ។ MCP កំណត់ transport ស្តង់ដារពីរគឺ៖

- **stdio** (ច្រកបញ្ចូលស្តង់ដារ/និងច្រកលទ្ធផលស្តង់ដារ) តភ្ជាប់ host ទៅដំណើរការមូលដ្ឋានដែលវាចាប់ផ្ដើម។
- **Streamable HTTP** អាចតភ្ជាប់ទៅម៉ាស៊ីនមេក្នុងម៉ាស៊ីនមូលដ្ឋាន ឬពីចម្ងាយ (ចំណុចបញ្ចប់ជាទូទៅ
  `/mcp`).

HTTP+SSE ចាស់ (`/sse`) ត្រូវបានលែងប្រើ។ Host មួយចំនួននៅតែទទួលយកវាសម្រាប់
ម៉ាស៊ីនមេចាស់ៗ ប៉ុន្តែម៉ាស៊ីនមេថ្មីគួរតែប្រើ Streamable HTTP។

---

## ការដោះស្រាយបញ្ហាទូទៅ

### ម៉ាស៊ីនមេមិនចាប់ផ្ដើម

1. **សាកល្បងម៉ាស៊ីនមេដោយដៃជាមុនសិន:**
   ```bash
   # For Python
   python -m your_server_module
   
   # For Node.js
   node /path/to/server/index.js
   ```

2. **ពិនិត្យផ្លូវពាក្យបញ្ជា:**
   - ប្រើផ្លូវពេញលេញនៅពេលអាចធ្វើបាន
   - ប្រាកដថាឯកសារប្រតិបត្តិមានក្នុង PATH របស់អ្នក

3. **ផ្ទៀងផ្ទាត់ភាពអាស្រ័យ:**
   ```bash
   # Python
   pip list | grep mcp
   
   # Node.js
   npm list @modelcontextprotocol/server @modelcontextprotocol/client @modelcontextprotocol/core
   ```

### ម៉ាស៊ីនមេតភ្ជាប់ហើយ ប៉ុន្តែឧបករណ៍មិនដំណើរការ

1. **ពិនិត្យកំណត់ហេតុម៉ាស៊ីនមេ** - Host ភាគច្រើនមានជម្រើសកំណត់ហេតុ
2. **ផ្ទៀងផ្ទាត់ការចុះឈ្មោះឧបករណ៍** - ប្រើ MCP Inspector ដើម្បីសាកល្បង
3. **ពិនិត្យសិទ្ធិ** - ឧបករណ៍មួយចំនួនត្រូវការសិទ្ធិចូលប្រើឯកសារ/និងបណ្ដាញ

### មិនបានបញ្ជូនអថេរបរិស្ថាន

- Host មួយចំនួនត្រួតពិនិត្យ និងកំណត់អថេរបរិស្ថាន
- ប្រើវាល `env` កំណត់រចនាសម្ព័ន្ធនេះដោយផ្ទាល់
- ជៀសវាងទិន្នន័យរសើបក្នុងឯកសារកំណត់រចនាសម្ព័ន្ធ (ប្រើការគ្រប់គ្រងសម្ងាត់)

---

## ការអនុវត្តល្អបំផុតផ្នែកសុវត្ថិភាព

1. **កុំដាក់សោ API** ក្នុងឯកសារកំណត់រចនាសម្ព័ន្ធ
2. **ប្រើអថេរបរិស្ថាន** សម្រាប់ទិន្នន័យរសើប
3. **កំណត់សិទ្ធិម៉ាស៊ីនមេ** ឱ្យនៅត្រឹមតែអ្វីដែលចាំបាច់
4. **ពិនិត្យកូដម៉ាស៊ីនមេ** មុនពេលអនុញ្ញាតឱ្យចូលប្រើប្រព័ន្ធរបស់អ្នក
5. **ប្រើបញ្ជីអនុញ្ញាត** សម្រាប់ការចូលប្រើប្រព័ន្ធឯកសារ និងបណ្ដាញ

## ពិនិត្យការយល់ដឹងរបស់អ្នក

ហេតុអ្វីត្រូវពិនិត្យម៉ាស៊ីនមេ មុនពេលបន្ថែមវាទៅ host? ឧបករណ៍របស់ម៉ាស៊ីនមេអាចចូលប្រើ
ឯកសារ ឬបណ្ដាញ ដោយប្រើសិទ្ធិដែលបានផ្ដល់លើម៉ាស៊ីនរបស់អ្នក។

## សេចក្ដីសង្ខេប

MCP host តភ្ជាប់ទៅម៉ាស៊ីនមេនីមួយៗតាមរយៈម៉ាស៊ីនភ្ញៀវ។ ជ្រើសរើស transport
ដែលភាគីទាំងពីរគាំទ្រ ហើយពិនិត្យសិទ្ធិរបស់ម៉ាស៊ីនមេមុនពេលតភ្ជាប់។

---

## បន្ទាប់មក

ត្រឡប់ទៅ [ផ្លូវសិក្សា](../README.md#your-learning-path)។ សម្រាប់ឯកសារពាក់ព័ន្ធ
សូមមើល [MCP Inspector](../13-mcp-inspector/README.md),
[ម៉ាស៊ីនមេដំបូងរបស់អ្នក](../01-first-server/README.md)ឬ
[ប្រធានបទកម្រិតខ្ពស់](../../05-AdvancedTopics/README.md).

---

## ធនធានបន្ថែម

- [ឯកសារ MCP របស់ Claude Desktop](https://docs.anthropic.com/en/docs/claude-desktop/mcp)
- [ប្រើម៉ាស៊ីនមេ MCP ក្នុង VS Code](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)
- [MCP Specification - Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/)
- [ឯកសារ MCP របស់ Cursor](https://cursor.com/docs/context/mcp)
- [បញ្ជីម៉ាស៊ីនមេ MCP ផ្លូវការ](https://github.com/modelcontextprotocol/servers)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->