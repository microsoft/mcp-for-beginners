# ಆರಂಭಿಕರಿಗಾಗಿ (MCP) ಮಾದರಿ ಸಂದರ್ಭ ಪ್ರೋಟೋಕಾಲ್

![MCP-ಆರಂಭಿಕರಿಗಾಗಿ](../../translated_images/kn/mcp-beginners.2ce2b317996369ff.webp) 

[![GitHub ಕೊಡುಗೆದಾರರು](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![GitHub ಸಮಸ್ಯೆಗಳು](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![GitHub ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗಳು](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗಳನ್ನು ಸ್ವಾಗತಿಸಲಾಗುತ್ತದೆ](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![MCP ಟಾಪ್‌ಲಿಸ್ಟ್](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![GitHub ವೀಕ್ಷಕರು](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![GitHub ಫೋರ್ಕ್‌ಗಳು](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![GitHub ನಕ್ಷತ್ರಗಳು](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Microsoft Foundry Discord](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

ಈ ಮುಕ್ತಮೂಲ ಪಠ್ಯಕ್ರಮವು ಮಾದರಿ ಸಂದರ್ಭ ಪ್ರೋಟೋಕಾಲ್‌ನ ಮೂಲಭೂತ ಅಂಶಗಳನ್ನು ಪರಿಚಯಿಸುತ್ತದೆ (MCP) .NET‌ನಲ್ಲಿ ನೈಜ ಜಗತ್ತಿನ, ಬಹುಭಾಷಾ ಉದಾಹರಣೆಗಳ ಮೂಲಕ (C#), Java, TypeScript, JavaScript, Rust ಮತ್ತು Python. ಇದು ಡೆವಲಪರ್‌ಗಳಿಗಾಗಿ ರೂಪಿಸಲ್ಪಟ್ಟಿದ್ದು, ನಿಮ್ಮ ಮೊದಲ ವಿನಂತಿ-ಆಧಾರಿತ ಸರ್ವರ್‌ನಿಂದ ಹಿಡಿದು ಅನ್ವೇಷಣೆ, ದೃಢೀಕರಣ, ಪರೀಕ್ಷೆ, ನಿಯೋಜನೆ, ರೂಟಿಂಗ್ ಮತ್ತು ಸ್ಕೇಲಿಂಗ್‌ವರೆಗೆ ಮಾಡ್ಯುಲರ್, ಸ್ಕೇಲೆಬಲ್ ಮತ್ತು ಸುರಕ್ಷಿತ AI ವರ್ಕ್‌ಫ್ಲೋಗಳನ್ನು ನಿರ್ಮಿಸುವ ಪ್ರಾಯೋಗಿಕ ತಂತ್ರಗಳ ಮೇಲೆ ಗಮನಹರಿಸುತ್ತದೆ.

## ನೀವು ಕಲಿಯುವ ವಿಷಯಗಳು

- MCP ಹೋಸ್ಟ್‌ಗಳು, ಕ್ಲೈಂಟ್‌ಗಳು, ಸರ್ವರ್‌ಗಳು ಮತ್ತು ಅವುಗಳ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ವಿವರಿಸಿ.
- MCPಯ ಸ್ಥಿತಿರಹಿತ, ವಿನಂತಿ-ಆಧಾರಿತ ಮಾದರಿ ಹೇಗೆ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ವಿವರಿಸಿ: ಹೊಂದಿಸಬೇಕಾದ ಸೆಷನ್ ಇಲ್ಲ, ಸರ್ವರ್‌ಗಳು ತಮ್ಮನ್ನು ತಾವು `server/discover`ಮೂಲಕ ವಿವರಿಸಿಕೊಳ್ಳುತ್ತವೆ ಮತ್ತು ಪ್ರತಿ ವಿನಂತಿಯೂ ತನ್ನದೇ ಮೆಟಾಡೇಟಾವನ್ನು ಹೊಂದಿರುತ್ತದೆ.
- MCP ಸರ್ವರ್ ಅನ್ನು ನಿರ್ಮಿಸಿ ಪರೀಕ್ಷಿಸಿ, ಕ್ಲೈಂಟ್ ಅನ್ನು ಸಂಪರ್ಕಿಸಿ.
- MCP ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಭದ್ರತಾ ಅಭ್ಯಾಸಗಳನ್ನು ಅನ್ವಯಿಸಿ.
- ಪ್ರಾಯೋಗಿಕ ಯೋಜನೆಗಳಲ್ಲಿ MCP ಬಳಸಿ, ಮುಂದುವರಿದ ಮಾದರಿಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.

## ತ್ವರಿತ ಪ್ರಾರಂಭ

ನಿಮಗೆ ಮೂಲಭೂತ ಪ್ರೋಗ್ರಾಮಿಂಗ್ ಜ್ಞಾನ, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/)ಮತ್ತು [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/)ಅಗತ್ಯವಿದೆ; ಇದರಲ್ಲಿ npm ಸೇರಿದೆ.

1. ರೆಪೊಸಿಟರಿಯನ್ನು ಕ್ಲೋನ್ ಮಾಡಿ VS Codeನಲ್ಲಿ ತೆರೆಯಿರಿ:

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   ಅನುವಾದಗಳಿಲ್ಲದೆ ಡೌನ್‌ಲೋಡ್ ಮಾಡಲು, ಇದರಲ್ಲಿನ sparse-checkout ಸೂಚನೆಗಳನ್ನು ಬಳಸಿ [ಬಹುಭಾಷಾ ಬೆಂಬಲ](#multi-language-support).
2. ಸ್ಥಾಪಿಸಿ ಮತ್ತು ಬಿಲ್ಡ್ ಮಾಡಿ [TypeScript ಮೊದಲ-ಸರ್ವರ್ ಮಾದರಿ](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. ಚಲಾಯಿಸಿ `npm run inspector` ಮಾದರಿಯಲ್ಲಿ ವಿವರಿಸಿರುವಂತೆ. ತಿದ್ದುಪಡಿ ಮಾಡಲಾದ Inspector 2.18.0 ಬಿಡುಗಡೆಯನ್ನು ಬಳಸಿ, ಆಧುನಿಕ ಪ್ರೋಟೋಕಾಲ್ ಆಯ್ಕೆಮಾಡಿ, ಸಂಪರ್ಕಿಸಿ, ಮತ್ತು ಇದನ್ನು ಕರೆಸಿ `add` ಇದರೊಂದಿಗೆ `1` ಮತ್ತು `2`; ಫಲಿತಾಂಶವು ಹೀಗಿರಬೇಕು `3`. [Inspector ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/13-mcp-inspector/README.md) ಈ ಉಪಕರಣ ಮತ್ತು 2.17.0 ಭದ್ರತಾ ಸಲಹೆಯ ಕುರಿತು ವಿವರಿಸುತ್ತದೆ.

   ನಿಮ್ಮ ರಿಜಿಸ್ಟ್ರಿಯಿಂದ Inspector ಪ್ಯಾಕೇಜ್ ಲಭ್ಯವಿಲ್ಲದಿದ್ದರೆ, [ಮೂಲದಿಂದ ಬಿಲ್ಡ್ ಮಾಡುವ ಸೂಚನೆಗಳನ್ನು](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)ಅನುಸರಿಸಿ, ನಂತರ ಮಾದರಿ ಡೈರೆಕ್ಟರಿಯಿಂದ ಈ ಆಜ್ಞೆಯನ್ನು ಚಲಾಯಿಸಿ; ಬಿಲ್ಡ್ ಮಾಡಿದ CLI ಪಥದಿಂದ ಇದನ್ನು ಬದಲಾಯಿಸಿ: `<inspector-cli-path>` ಇದರೊಂದಿಗೆ

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. ಇದರೊಂದಿಗೆ ಮುಂದುವರಿಯಿರಿ [ಮೊದಲ-ಸರ್ವರ್ ಪಾಠ](./03-GettingStarted/01-first-server/README.md) ಮತ್ತು [ಕಲಿಕೆಯ ಪಯಣ](#your-learning-journey). ಬೇರೆ ಭಾಷೆಯನ್ನು ಬಳಸಲು, ಒಂದು [ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾದರಿ](#basic-mcp-calculator-samples)ಆಯ್ಕೆಮಾಡಿ; ಉದಾಹರಣೆಗೆ [Python ಕ್ಯಾಲ್ಕುಲೇಟರ್](./03-GettingStarted/samples/python/README.md).

## MCP ಆವೃತ್ತಿ

ಈ ಪಠ್ಯಕ್ರಮವು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿರುವುದು [MCP ನಿರ್ದಿಷ್ಟತೆ 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). MCP ದಿನಾಂಕ ಆಧಾರಿತ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿಗಳನ್ನು ಬಳಸುತ್ತದೆ; ನೋಡಿ [ನಿರ್ದಿಷ್ಟತೆಯ ಆವೃತ್ತೀಕರಣ](https://modelcontextprotocol.io/specification/versioning) ಮತ್ತು [MCPಯಲ್ಲಿ ಏನು ಬದಲಾಗಿದೆ](./01-CoreConcepts/mcp-2026-07-28.md) ವಿವರಗಳಿಗಾಗಿ.

ಆವೃತ್ತಿ `2026-07-28` ಇದನ್ನು ತೆಗೆದುಹಾಕುತ್ತದೆ `initialize` ಹ್ಯಾಂಡ್‌ಶೇಕ್ ಮತ್ತು `Mcp-Session-Id` ಪ್ರೋಟೋಕಾಲ್ ಸೆಷನ್. ಉಪಕರಣವನ್ನು ಕರೆಯುವ ಮೊದಲು ನೀವು ಸೆಷನ್ ತೆರೆಯುವುದಿಲ್ಲ: ಪ್ರತಿ ವಿನಂತಿಯೂ ಪ್ರೋಟೋಕಾಲ್ ಆವೃತ್ತಿ ಮತ್ತು ಕ್ಲೈಂಟ್ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಒಳಗೊಂಡಿರುತ್ತದೆ; ಸರ್ವರ್ ಏನನ್ನು ಬೆಂಬಲಿಸುತ್ತದೆ ಎಂಬುದನ್ನು ತಿಳಿಯಲು ಕ್ಲೈಂಟ್ ಮೊದಲು ಇದನ್ನು ಕರೆಯಬಹುದು `server/discover` . ಅಪ್ಲಿಕೇಶನ್‌ಗಳು ತಮ್ಮದೇ ಸ್ಥಿತಿಯನ್ನು ಇನ್ನೂ ಉಳಿಸಿಕೊಳ್ಳಬಹುದು; ಪ್ರೋಟೋಕಾಲ್ ಅದನ್ನು ಸಾಗಿಸಬೇಕೆಂದು MCP ಒತ್ತಾಯಿಸುವುದಿಲ್ಲ. ಹಳೆಯ ವರ್ತನೆಯನ್ನು ಉದ್ದೇಶಪೂರ್ವಕವಾಗಿ ಉಳಿಸಿಕೊಂಡಿರುವ ಪಾಠಗಳನ್ನು ಲೆಗಸಿ ಎಂದು ಗುರುತಿಸಲಾಗಿದೆ.

## ಪ್ರಸ್ತುತ ಸ್ಥಿತಿ

2026ರ ಡಿಸೆಂಬರ್ 4ರಂತೆ, 00-12 ಮಾಡ್ಯೂಲ್‌ಗಳಲ್ಲಿನ ಪಾಠಗಳು ಮತ್ತು ಮೊದಲ-ಪಕ್ಷದ ಮಾದರಿಗಳು MCPಯ ಈ ಆವೃತ್ತಿಯನ್ನು ಗುರಿಯಾಗಿರಿಸಿಕೊಂಡಿವೆ `2026-07-28`. ಪಾಠಗಳಲ್ಲಿ ಉಲ್ಲೇಖಿಸಿರುವ ಬಾಹ್ಯ ಸರ್ವರ್‌ಗಳು, ಹೋಸ್ಟ್‌ಗಳು ಮತ್ತು ಪೂರೈಕೆದಾರರು ಬೇರೆ ಪರಿಷ್ಕರಣೆಗಳನ್ನು ಬೆಂಬಲಿಸಬಹುದು.

- **ಸ್ವಯಂಚಾಲಿತ ತಪಾಸಣೆಗಳು:** ದಿ [ಮಾದರಿ ಪರಿಶೀಲನಾ ವರ್ಕ್‌ಫ್ಲೋ](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([ವ್ಯಾಖ್ಯಾನವು](../../.github/workflows/samples-ci.yml)) ಇದರಲ್ಲಿ 60 ಕೆಲಸಗಳನ್ನು ಯಶಸ್ವಿಯಾಗಿ ಪೂರೈಸಿದೆ `main` ಕಮಿಟ್‌ನಲ್ಲಿ `7977ad14`; ಒಂದು ಷರತ್ತುಬದ್ಧ ಕೆಲಸವನ್ನು ಬಿಟ್ಟುಬಿಡಲಾಗಿದೆ. ಇದರಲ್ಲಿ Rust, Java, JavaScript ಮತ್ತು TypeScript, .NET ಹಾಗೂ Python ಸೇರಿವೆ. ಕೆಲವು ಕೆಲಸಗಳು ಹಲವಾರು ಮಾದರಿಗಳನ್ನು ಒಳಗೊಂಡಿರುವ ಹಂಚಿಕೆಯ ಪರೀಕ್ಷಾ ಸೂಟ್‌ಗಳಾಗಿವೆ. ನಂತರದ ಬದಲಾವಣೆಗಳನ್ನು ಅವುಗಳದೇ ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್‌ಗಳಲ್ಲಿ ಪರಿಶೀಲಿಸಲಾಗುತ್ತದೆ.
- **ತಪಾಸಣೆಗಳು ಸಾಬೀತುಪಡಿಸದ ವಿಷಯಗಳು:** ಅವು ಆಫ್‌ಲೈನ್ ಬಿಲ್ಡ್‌ಗಳು ಮತ್ತು ಪರೀಕ್ಷೆಗಳನ್ನು ನಡೆಸುತ್ತವೆ. ಪಾಠಗಳಲ್ಲಿನ ಪ್ರತಿಯೊಂದು ಕೋಡ್ ತುಣುಕನ್ನೂ ಅವು ಚಲಾಯಿಸುವುದಿಲ್ಲ; ಲೈವ್ ಮಾದರಿ ಅಥವಾ ಕ್ಲೌಡ್ ಪೂರೈಕೆದಾರರು, ಸೈನ್-ಇನ್ ಪ್ರಕ್ರಿಯೆಗಳು ಅಥವಾ ಗ್ರಾಫಿಕಲ್ ಉಪಕರಣಗಳನ್ನೂ ಪರೀಕ್ಷಿಸುವುದಿಲ್ಲ. ನಿಮ್ಮದೇ ಖಾತೆಗಳು ಅಥವಾ ಸಂಪನ್ಮೂಲಗಳ ಅಗತ್ಯವಿರುವ ಹಂತಗಳಿಗಾಗಿ ಪ್ರತಿ ಪಾಠದ ಪೂರ್ವಾಪೇಕ್ಷೆಗಳನ್ನು ಪರಿಶೀಲಿಸಿ.
- **ವಿವರಗಳು ಮತ್ತು ಇತಿಹಾಸ:** ದಿ [ಬದಲಾವಣೆಗಳ ದಾಖಲೆ](./changelog.md) ಪಠ್ಯಕ್ರಮದ ಬದಲಾವಣೆಗಳನ್ನು ದಿನಾಂಕಾನುಸಾರ ಪಟ್ಟಿ ಮಾಡುತ್ತದೆ. ದಿ [ಪರಿಹಾರ ವರದಿ](./REMEDIATION_REPORT.md) ಪರಿಶೀಲನೆಯ ವ್ಯಾಪ್ತಿ ಮತ್ತು ಉಳಿದಿರುವ ಕೊರತೆಗಳನ್ನು ದಾಖಲಿಸುತ್ತದೆ; ಮತ್ತು [ಲೆಕ್ಕಪರಿಶೋಧನಾ ವರದಿ](./AUDIT_REPORT.md) 2026ರ ಡಿಸೆಂಬರ್ 2ರ ಐತಿಹಾಸಿಕ ಮೂಲಸ್ಥಿತಿಯಾಗಿದೆ.
- **ಅನುವಾದಗಳು:** ಇಂಗ್ಲಿಷ್ ಫೈಲ್‌ಗಳನ್ನು ಮಾತ್ರ ಕೈಯಾರೆ ನವೀಕರಿಸಲಾಗುತ್ತದೆ. ಅನುವಾದಿತ ಪ್ರತಿಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ರಚಿಸಲಾಗುತ್ತದೆ; ಅವು ಇತ್ತೀಚಿನ ಇಂಗ್ಲಿಷ್ ಬದಲಾವಣೆಗಳಿಗಿಂತ ಹಿಂದಿರಬಹುದು.

## ನಿಮ್ಮ ಕಲಿಕೆಯ ಪಯಣ

ಈ ಹಂತಗಳನ್ನು ಕ್ರಮವಾಗಿ ಅನುಸರಿಸಿ ಅಥವಾ ವಿಷಯವೊಂದನ್ನು ಆಯ್ಕೆ ಮಾಡಲು ಪಠ್ಯಕ್ರಮದ ಕೋಷ್ಟಕವನ್ನು ಬಳಸಿ.

1. **ಅರ್ಥಮಾಡಿಕೊಳ್ಳಿ:** ಇದರಿಂದ ಪ್ರಾರಂಭಿಸಿ [ಪರಿಚಯ](./00-Introduction/README.md) ಮತ್ತು [ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆಗಳು](./01-CoreConcepts/README.md).
2. **ನಿರ್ಮಿಸಿ:** ರಚಿಸಿ [ಮೊದಲ ಸರ್ವರ್](./03-GettingStarted/01-first-server/README.md), [ಕ್ಲೈಂಟ್](./03-GettingStarted/02-client/README.md)ಮತ್ತು [LLM ಕ್ಲೈಂಟ್](./03-GettingStarted/03-llm-client/README.md). ನಂತರ ಅನ್ವೇಷಿಸಿ [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [ಸ್ಟ್ರೀಮಬಲ್ HTTP](./03-GettingStarted/06-http-streaming/README.md)ಮತ್ತು [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). ಐಚ್ಛಿಕವಾಗಿ ಪ್ರಯತ್ನಿಸಿ [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) ಮತ್ತು ಇತರ [MCP ಹೋಸ್ಟ್‌ಗಳು](./03-GettingStarted/12-mcp-hosts/README.md).
3. **ಸುರಕ್ಷಿತಗೊಳಿಸಿ:** ಅಧ್ಯಯನ ಮಾಡಿ [ಭದ್ರತೆ](./02-Security/README.md), [ಸರಳ ದೃಢೀಕರಣ](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)ಮತ್ತು [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **ಅನ್ವಯಿಸಿ:** ಅನ್ವೇಷಿಸಿ [ಪರೀಕ್ಷೆ](./03-GettingStarted/08-testing/README.md), [ನಿಯೋಜನೆ](./03-GettingStarted/09-deployment/README.md), [ಪ್ರಾಯೋಗಿಕ ಅನುಷ್ಠಾನ](./04-PracticalImplementation/README.md), [ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು](./08-BestPractices/README.md)ಮತ್ತು [ಪ್ರಕರಣ ಅಧ್ಯಯನಗಳು](./09-CaseStudy/README.md).
5. **ಇನ್ನಷ್ಟು ಮುಂದುವರಿಯಿರಿ:** ಉಳಿದಿರುವ ವಿಷಯಗಳಿಂದ ಆಯ್ಕೆಮಾಡಿ [ಮುಂದುವರಿದ ವಿಷಯಗಳು](./05-AdvancedTopics/README.md), [ಸಮುದಾಯದ ಕೊಡುಗೆಗಳು](./06-CommunityContributions/README.md), [ಆರಂಭಿಕ ಅಳವಡಿಕೆಯ ಪಾಠಗಳು](./07-LessonsfromEarlyAdoption/README.md), [ಕಾರ್ಯಾಗಾರ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [ಡೇಟಾಬೇಸ್ ಪ್ರಯೋಗಾಲಯಗಳು](./11-MCPServerHandsOnLabs/README.md)ಮತ್ತು [ಉಪಕರಣಗಳು](./12-tooling/README.md). ಐಚ್ಛಿಕವಾಗಿ ಅನ್ವೇಷಿಸಿ [ಮುಂದುವರಿದ ಸರ್ವರ್ ಬಳಕೆ](./03-GettingStarted/10-advanced/README.md), [MRTR ಎಲಿಸಿಟೇಶನ್](./05-AdvancedTopics/mcp-protocol-features/README.md)ಮತ್ತು [MCP ಅಪ್ಲಿಕೇಶನ್‌ಗಳು](./03-GettingStarted/15-mcp-apps/README.md).

## ಸಂಪೂರ್ಣ ಪಠ್ಯಕ್ರಮ

ಸಮಯಗಳು ಯೋಜನಾ ಅಂದಾಜುಗಳಷ್ಟೇ; ಅವು ಅಳತೆ ಮಾಡಿದ ಅವಧಿಗಳಲ್ಲ. ಹೊಂದಿಸುವಿಕೆ, ಡೌನ್‌ಲೋಡ್‌ಗಳು ಮತ್ತು ಕ್ಲೌಡ್ ಒದಗಿಸುವಿಕೆಗೆ ಬೇಕಾದ ಸಮಯವನ್ನು ಅವು ಒಳಗೊಂಡಿಲ್ಲ. ಸೂಚ್ಯಂಕಗಳು ನ್ಯಾವಿಗೇಶನ್‌ಗಾಗಿ, ಹೆಚ್ಚುವರಿ ಸಮಯಬದ್ಧ ಪಾಠಗಳಲ್ಲ. **ಆರಂಭಿಕ ಹಂತ** MCP ಅನುಭವವಿಲ್ಲ ಎಂದು ಊಹಿಸುತ್ತದೆ; **ಮಧ್ಯಂತರ ಹಂತ** ಸ್ಥಳೀಯ ಉಪಕರಣವನ್ನು ನಿರ್ಮಿಸಬಲ್ಲಿರಿ ಎಂದು ಊಹಿಸುತ್ತದೆ; **ಮುಂದುವರಿದ ಹಂತ** ಅದನ್ನು ಸುರಕ್ಷಿತಗೊಳಿಸಿ ಪರೀಕ್ಷಿಸಬಲ್ಲಿರಿ ಎಂದು ಊಹಿಸುತ್ತದೆ. ಲಿಂಕ್ ಮಾಡಲಾದ ಪ್ರತಿ ಪಾಠದಲ್ಲೂ ಅದರದೇ ಪೂರ್ವಾಪೇಕ್ಷೆಗಳಿವೆ.

| ಮಾಡ್ಯೂಲ್ | ವಿಷಯ | ವಿವರಣೆ | ಲಿಂಕ್ | ಹಂತ | ಅಂದಾಜು ಸಮಯ |
|--------|-------|-------------|------|-------|----------------|
| 00 | MCP ಪರಿಚಯ | ಮಾದರಿ ಸಂದರ್ಭ ಪ್ರೋಟೋಕಾಲ್‌ನ ಅವಲೋಕನ ಮತ್ತು AI ಪೈಪ್‌ಲೈನ್‌ಗಳಲ್ಲಿ ಅದರ ಮಹತ್ವ | [ಇನ್ನಷ್ಟು ಓದಿ](./00-Introduction/README.md) | ಆರಂಭಿಕ ಹಂತ | 20–40 ನಿಮಿಷ |
| 0.1 | MCP ಪದಕೋಶ | ಹೋಸ್ಟ್‌ಗಳು, ಕ್ಲೈಂಟ್‌ಗಳು, ಸರ್ವರ್‌ಗಳು, ಅನ್ವೇಷಣೆ, ದೃಢೀಕರಣ ಮತ್ತು ಇತರ ಮೂಲಭೂತ ಪದಗಳ ಸರಳ ಭಾಷೆಯಲ್ಲಿನ ವ್ಯಾಖ್ಯಾನಗಳು | [ಪದಕೋಶ](./00-Introduction/glossary.md) | ಆರಂಭಿಕ ಹಂತ | ಉಲ್ಲೇಖ ಮಾಹಿತಿ |
| 01 | ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆಗಳ ವಿವರಣೆ | MCPಯ ಮೂಲಭೂತ ಪರಿಕಲ್ಪನೆಗಳ ಆಳವಾದ ಪರಿಶೀಲನೆ | [ಇನ್ನಷ್ಟು ಓದಿ](./01-CoreConcepts/README.md) | ಆರಂಭಿಕ ಹಂತ | 20–40 ನಿಮಿಷ |
| 1.1 | MCPಯಲ್ಲಿ ಏನು ಬದಲಾಗಿದೆ (2026-07-28) | ಪ್ರಸ್ತುತ ನಿರ್ದಿಷ್ಟತೆಯಲ್ಲಿನ ಸ್ಥಿತಿರಹಿತ ಪ್ರೋಟೋಕಾಲ್, Extensions ಚೌಕಟ್ಟು ಮತ್ತು ವೈಶಿಷ್ಟ್ಯಗಳ ಅಸಮ್ಮತಿಗೊಳಿಸುವಿಕೆ | [ಮಾರ್ಗದರ್ಶಿ](./01-CoreConcepts/mcp-2026-07-28.md) | ಆರಂಭಿಕ ಹಂತ | 20–40 ನಿಮಿಷ |
| 02 | MCPಯಲ್ಲಿನ ಭದ್ರತೆ | ಭದ್ರತಾ ಬೆದರಿಕೆಗಳು ಮತ್ತು ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು; ಎಂಟರ್‌ಪ್ರೈಸ್ ಪರಿಶೀಲನಾ ಪಟ್ಟಿಗಳು ಐಚ್ಛಿಕ | [ಇನ್ನಷ್ಟು ಓದಿ](./02-Security/README.md) | ಆರಂಭಿಕ ಹಂತ | 20–40 ನಿಮಿಷ |
| 2.1 | CIMD ಮತ್ತು DCR ದೃಢೀಕರಣ | ರಕ್ಷಿತ MCP ಸರ್ವರ್ ಬಳಸಿ, ಆದ್ಯತೆಯ CIMD ನೋಂದಣಿಯನ್ನು ಅಸಮ್ಮತಿಗೊಳಿಸಲಾದ DCR ಪರ್ಯಾಯದೊಂದಿಗೆ ಹೋಲಿಸಿ | [ಮಾದರಿ](./02-Security/samples/cimd-dcr-auth/README.md) | ಮುಂದುವರಿದ ಹಂತ | 60–120 ನಿಮಿಷ |
| 03 | MCP ಪ್ರಾರಂಭಿಸುವುದು | ಪರಿಸರ ಹೊಂದಿಸುವಿಕೆ, ಮೂಲಭೂತ ಸರ್ವರ್‌ಗಳು/ಕ್ಲೈಂಟ್‌ಗಳು, ಸಂಯೋಜನೆ | [ಇನ್ನಷ್ಟು ಓದಿ](./03-GettingStarted/README.md) | ಆರಂಭಿಕ ಹಂತ | ನ್ಯಾವಿಗೇಶನ್ |
| 3.1 | ಮೊದಲ ಸರ್ವರ್ | ನಿಮ್ಮ ಮೊದಲ MCP ಸರ್ವರ್ ರಚಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/01-first-server/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.2 | ಮೊದಲ ಕ್ಲೈಂಟ್ | ಮೂಲಭೂತ MCP ಕ್ಲೈಂಟ್ ಅಭಿವೃದ್ಧಿಪಡಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/02-client/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.3 | LLM ಹೊಂದಿದ ಕ್ಲೈಂಟ್ | ದೊಡ್ಡ ಭಾಷಾ ಮಾದರಿಗಳನ್ನು ಸಂಯೋಜಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/03-llm-client/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.4 | VS Code ಸಂಯೋಜನೆ | VS Codeನಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಬಳಸಿಕೊಳ್ಳಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/04-vscode/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.5 | stdio ಸರ್ವರ್ | stdio ಸಾರಿಗೆಯನ್ನು ಬಳಸಿ ಸರ್ವರ್‌ಗಳನ್ನು ರಚಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/05-stdio-server/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.6 | HTTP ಸ್ಟ್ರೀಮಿಂಗ್ | MCPಯಲ್ಲಿ HTTP ಸ್ಟ್ರೀಮಿಂಗ್ ಅಳವಡಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/06-http-streaming/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.7 | Microsoft Foundry Toolkit | MCP ಜೊತೆಗೆ Microsoft Foundry Toolkit ಬಳಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/07-aitk/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.8 | ಪರೀಕ್ಷೆ | ನಿಮ್ಮ MCP ಸರ್ವರ್ ಅನುಷ್ಠಾನವನ್ನು ಪರೀಕ್ಷಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/08-testing/README.md) | ಮಧ್ಯಂತರ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.9 | ನಿಯೋಜನೆ | MCP ಸರ್ವರ್‌ಗಳನ್ನು ಉತ್ಪಾದನಾ ಪರಿಸರಕ್ಕೆ ನಿಯೋಜಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/09-deployment/README.md) | ಮಧ್ಯಂತರ ಹಂತ | 60–120 ನಿಮಿಷ |
| 3.10 | ಮುಂದುವರಿದ ಸರ್ವರ್ ಬಳಕೆ | ಮುಂದುವರಿದ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಬಳಸಲು ಮತ್ತು ಉತ್ತಮ ಆರ್ಕಿಟೆಕ್ಚರ್‌ಗಾಗಿ ಮುಂದುವರಿದ ಸರ್ವರ್‌ಗಳನ್ನು ಬಳಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/10-advanced/README.md) | ಮುಂದುವರಿದ ಹಂತ | 60–120 ನಿಮಿಷ |
| 3.11 | ಸರಳ ದೃಢೀಕರಣ | ಆರಂಭದಿಂದಲೇ ದೃಢೀಕರಣ ಮತ್ತು RBAC ಕುರಿತು ತಿಳಿಸುವ ಅಧ್ಯಾಯ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/11-simple-auth/README.md) | ಮಧ್ಯಂತರ ಹಂತ | 60–120 ನಿಮಿಷ |
| 3.12 | MCP ಹೋಸ್ಟ್‌ಗಳು | Claude Desktop, Cursor, Cline ಮತ್ತು ಇತರ MCP ಹೋಸ್ಟ್‌ಗಳನ್ನು ಕಾನ್ಫಿಗರ್ ಮಾಡಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/12-mcp-hosts/README.md) | ಆರಂಭಿಕ ಹಂತ | 45–90 ನಿಮಿಷ |
| 3.13 | MCP Inspector | Inspector ಉಪಕರಣದ ಮೂಲಕ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಡೀಬಗ್ ಮಾಡಿ ಪರೀಕ್ಷಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/13-mcp-inspector/README.md) | ಆರಂಭಿಕ ಹಂತ | 30–45 ನಿಮಿಷ |
| 3.14 | ಬಳಕೆದಾರರನ್ನು ಅಥವಾ ಮಾದರಿಯನ್ನು ಕೇಳಿ (ಸ್ಥಳಾಂತರಿಸಲಾಗಿದೆ) | ಹಳೆಯ ಬುಕ್‌ಮಾರ್ಕ್‌ಗಳಿಗಾಗಿ ಉಳಿಸಲಾಗಿದೆ: 3.18ರಲ್ಲಿ ಬಳಕೆದಾರರನ್ನು ಕೇಳಿ, 5.6 ಅಥವಾ 3.3ರಲ್ಲಿ ಮಾದರಿಯನ್ನು ಕೇಳಿ | [ಮುಂದೆ ಎಲ್ಲಿಗೆ ಹೋಗಬೇಕು](./03-GettingStarted/14-sampling/README.md) | ಉಲ್ಲೇಖ ಮಾಹಿತಿ | 5 ನಿಮಿಷ |
| 3.15 | MCP ಅಪ್ಲಿಕೇಶನ್‌ಗಳು | MCP ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ನಿರ್ಮಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/15-mcp-apps/README.md) | ಮುಂದುವರಿದ ಹಂತ | 60–120 ನಿಮಿಷ |
| 3.16 | Foundry Toolbox ಎಂದರೇನು? | **ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯವಿದೆ.** MCP Inspector ಮತ್ತು Python ಬಳಸಿ Microsoft Foundry ಟೂಲ್‌ಬಾಕ್ಸ್‌ನಲ್ಲಿರುವ ಉಪಕರಣಗಳನ್ನು ಪಟ್ಟಿ ಮಾಡಿ; Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಿದ ಸಂಪನ್ಮೂಲಗಳು) | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/16-foundry-toolbox/README.md) | ಮಧ್ಯಂತರ ಹಂತ | 30–45 ನಿಮಿಷ |
| 3.17 | ಸ್ಥಿತಿರಹಿತ ವಿನಂತಿಗಳು ಮತ್ತು ಸ್ಪಷ್ಟ ಹ್ಯಾಂಡಲ್‌ಗಳು | ಅನ್ವೇಷಣೆ, ಮೆಟಾಡೇಟಾ, ಕರೆಗಾರನಿಗೆ ಸೀಮಿತವಾದ ಬಾಸ್ಕೆಟ್‌ಗಳು ಮತ್ತು ರೌಂಡ್-ರಾಬಿನ್ ರೂಟಿಂಗ್‌ನ ಹಿಂದೆ ಇರುವ ಎರಡು ಪ್ರತಿರೂಪಗಳು; Python, TypeScript, C#, ಜೊತೆಗೆ ಕೋರ್ ವಿನಿಮಯದ Java ಮತ್ತು Rust ಪೋರ್ಟ್‌ಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/17-stateless-core/README.md) | ಮಧ್ಯಮ | 45–60 ನಿಮಿಷ |
| 3.18 | ಬಹು-ಸುತ್ತಿನ ಬಳಕೆದಾರ ಇನ್‌ಪುಟ್ | ಎಲಿಸಿಟೇಶನ್, ಸ್ಪಷ್ಟ ಸಮ್ಮತಿ, ಸಂರಕ್ಷಿತ ಮುಂದುವರಿಕೆ ಸ್ಥಿತಿ ಮತ್ತು ಸುರಕ್ಷಿತ ಮರುಪ್ರಯತ್ನಗಳು; URL ಮೋಡ್ ರುಜುವಾತುಗಳನ್ನು ಬಹಿರಂಗಪಡಿಸದೆ ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಕೇಳುತ್ತದೆ; Python, TypeScript, C#, ಜೊತೆಗೆ Java URL-ಮೋಡ್ ಸಮಾನತೆಯ ಕ್ಲೈಂಟ್ | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/18-multi-round-trip/README.md) | ಮಧ್ಯಮ | 45–60 ನಿಮಿಷ |
| 3.19 | ಚಂದಾದಾರಿಕೆಗಳು ಮತ್ತು ಬದಲಾವಣೆ ಈವೆಂಟ್‌ಗಳು | ಬದಲಾವಣೆಗಳನ್ನು ಆಲಿಸಿ, ದೃಢೀಕರಿಸಿ, ಫಿಲ್ಟರ್ ಮಾಡಿ, ಸ್ಟ್ರೀಮ್ ಕಡಿತಗೊಂಡ ನಂತರ ಮತ್ತೆ ಆಲಿಸಿ ಮತ್ತು ಕಾರ್ಯದ ಕೀ ಬಳಸಿ ಮರುಪ್ರಯತ್ನಗಳನ್ನು ನಕಲುಗಳೆಂದು ಗುರುತಿಸಿ; Python | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/19-subscriptions/README.md) | ಮಧ್ಯಮ | 30–45 ನಿಮಿಷ |
| 3.20 | ನವೆಂಬರ್‌ನ ಪೀರ್‌ಗೆ ವಲಸೆ ಮಾಡಿ | ಹಳೆಯ ಮತ್ತು ಹೊಸ ಪೀರ್‌ಗಳನ್ನು ಪರಿಶೀಲಿಸಿ, ಅನುಮತಿಸಿದಾಗ ಮಾತ್ರ ಪರ್ಯಾಯಕ್ಕೆ ಬದಲಾಗಿ, ದೃಢೀಕರಣ ದೋಷವಾದರೆ ಎಂದಿಗೂ ಬದಲಿಸಬೇಡಿ ಮತ್ತು ವೈರ್ ಟ್ರೇಸ್ ಮೂಲಕ ಯಾವ ಪರಿಷ್ಕರಣೆ ಕಾರ್ಯನಿರ್ವಹಿಸಿತು ಎಂಬುದನ್ನು ಸಾಬೀತುಪಡಿಸಿ; Python ಲ್ಯಾಬ್ ಜೊತೆಗೆ Python, TypeScript, C ಗಾಗಿ ವಲಸೆ ಕಾರ್ಡ್‌ಗಳು#, Java ಮತ್ತು Rust | [ಮಾರ್ಗದರ್ಶಿ](./03-GettingStarted/20-migrate-legacy-peer/README.md) | ಉನ್ನತ | 60–75 ನಿಮಿಷ |
| 04 | ಪ್ರಾಯೋಗಿಕ ಅನುಷ್ಠಾನ | SDKಗಳು, ಡೀಬಗ್ ಮಾಡುವುದು, ಪರೀಕ್ಷೆ, ಮರುಬಳಕೆ ಮಾಡಬಹುದಾದ ಪ್ರಾಂಪ್ಟ್ ಟೆಂಪ್ಲೇಟ್‌ಗಳು | [ಇನ್ನಷ್ಟು ಓದಿ](./04-PracticalImplementation/README.md) | ಮಧ್ಯಮ | 60–120 ನಿಮಿಷ |
| 4.1 | ಪುಟೀಕರಣ | ಕರ್ಸರ್ ಆಧಾರಿತ ಪುಟೀಕರಣದ ಮೂಲಕ ದೊಡ್ಡ ಫಲಿತಾಂಶ ಸಮೂಹಗಳನ್ನು ನಿರ್ವಹಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./04-PracticalImplementation/pagination/README.md) | ಮಧ್ಯಮ | 45–90 ನಿಮಿಷ |
| 4.2 | ಕ್ಯಾಶಿಂಗ್ | ಬಾಡಿಗೆದಾರರ ಡೇಟಾವನ್ನು ಹಂಚಿಕೊಳ್ಳದೆ ಕ್ಯಾಟಲಾಗ್ ಅನ್ನು ಕ್ಯಾಶ್ ಮಾಡಿ: `ttlMs`, `cacheScope`, ಪ್ರತಿ ದೃಢೀಕರಣ ಸಂದರ್ಭಕ್ಕೂ ಖಾಸಗಿ ಕ್ಯಾಶ್‌ಗಳು ಮತ್ತು ಬದಲಾವಣೆಯಾದಾಗ ಅಮಾನ್ಯೀಕರಣ | [ಮಾರ್ಗದರ್ಶಿ](./04-PracticalImplementation/caching/README.md) | ಮಧ್ಯಮ | 30–45 ನಿಮಿಷ |
| 05 | MCPಯಲ್ಲಿ ಉನ್ನತ ವಿಷಯಗಳು | ಬಹುಮಾಧ್ಯಮ AI, ಸ್ಕೇಲಿಂಗ್, ಎಂಟರ್‌ಪ್ರೈಸ್ ಬಳಕೆ | [ಇನ್ನಷ್ಟು ಓದಿ](./05-AdvancedTopics/README.md) | ಉನ್ನತ | ನ್ಯಾವಿಗೇಶನ್ |
| 5.1 | Azure ಏಕೀಕರಣ | Azure ಜೊತೆ MCP ಏಕೀಕರಣ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-integration/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.2 | ಬಹುಮಾಧ್ಯಮತೆ | ಬಹು ಮಾಧ್ಯಮಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-multi-modality/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.3 | OAuth2 ಡೆಮೊ | OAuth2 ದೃಢೀಕರಣವನ್ನು ಅಳವಡಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | ಮಧ್ಯಮ | 60–120 ನಿಮಿಷ |
| 5.4 | ಸ್ಪಷ್ಟ ಸಂದರ್ಭ | ಆರ್ಗ್ಯುಮೆಂಟ್‌ಗಳು, ಸಂಪನ್ಮೂಲ URIಗಳು ಮತ್ತು ಸರ್ವರ್ ನೀಡಿದ ಹ್ಯಾಂಡಲ್‌ಗಳನ್ನು ಬಳಸಿ; MCPಯಲ್ಲಿ ಹಳೆಯ Roots ಅನ್ನು ಅಪ್ರಚಲಿತಗೊಳಿಸಲಾಗಿದೆ `2026-07-28` | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-root-contexts/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.5 | ರೂಟಿಂಗ್ | MCP ರೂಟಿಂಗ್ ತಂತ್ರಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-routing/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.6 | ಮಾದರಿಯನ್ನು ನೇರವಾಗಿ ಕರೆ ಮಾಡಿ | ವೆಚ್ಚ ಮಿತಿಗಳು ಮತ್ತು ಪ್ರತ್ಯೇಕ ಸಮ್ಮತಿಯೊಂದಿಗೆ ಮಾದರಿ ಪೂರೈಕೆದಾರರಿಂದ ನೇರವಾಗಿ ರಚಿಸಿ; MCPಯಲ್ಲಿ ಹಳೆಯ Sampling ಅನ್ನು ಅಪ್ರಚಲಿತಗೊಳಿಸಲಾಗಿದೆ `2026-07-28` | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-sampling/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.7 | ಸ್ಕೇಲಿಂಗ್ | MCP ಅನುಷ್ಠಾನಗಳನ್ನು ಸ್ಕೇಲ್ ಮಾಡಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-scaling/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.8 | ಭದ್ರತೆ | ಉನ್ನತ ಭದ್ರತಾ ಪರಿಗಣನೆಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-security/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.9 | ವೆಬ್ ಹುಡುಕಾಟ | ವೆಬ್ ಹುಡುಕಾಟ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಅಳವಡಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/web-search-mcp/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.10 | ರಿಯಲ್‌ಟೈಮ್ ಸ್ಟ್ರೀಮಿಂಗ್ | ರಿಯಲ್‌ಟೈಮ್ ಸ್ಟ್ರೀಮಿಂಗ್ ಕಾರ್ಯಕ್ಷಮತೆಯನ್ನು ನಿರ್ಮಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.11 | ರಿಯಲ್‌ಟೈಮ್ ಹುಡುಕಾಟ | ರಿಯಲ್‌ಟೈಮ್ ಹುಡುಕಾಟವನ್ನು ಅಳವಡಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-realtimesearch/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.12 | Entra ID ದೃಢೀಕರಣ | Microsoft Entra ID ಮೂಲಕ ದೃಢೀಕರಣ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-security-entra/README.md) | ಮಧ್ಯಮ | 60–120 ನಿಮಿಷ |
| 5.13 | Foundry ಏಕೀಕರಣ | Microsoft Foundry ಜೊತೆ ಏಕೀಕರಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.14 | ಸಂದರ್ಭ ಎಂಜಿನಿಯರಿಂಗ್ | ಪರಿಣಾಮಕಾರಿ ಸಂದರ್ಭ ಎಂಜಿನಿಯರಿಂಗ್‌ಗಾಗಿ ತಂತ್ರಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-contextengineering/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.15 | MCP ಕಸ್ಟಮ್ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ | ಕಸ್ಟಮ್ ಟ್ರಾನ್ಸ್‌ಪೋರ್ಟ್ ಅನುಷ್ಠಾನಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-transport/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.16 | ಪ್ರೋಟೋಕಾಲ್ ವೈಶಿಷ್ಟ್ಯಗಳು | ಪ್ರಗತಿ ಅಧಿಸೂಚನೆಗಳು, ರದ್ದತಿ, ಸಂಪನ್ಮೂಲ ಟೆಂಪ್ಲೇಟ್‌ಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-protocol-features/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.17 | ವಿರೋಧಾತ್ಮಕ ಬಹು-ಏಜೆಂಟ್ ತಾರ್ಕಿಕತೆ | ಹಂಚಿಕೊಂಡ MCP ಪರಿಕರಗಳನ್ನು ಬಳಸಿಕೊಂಡು ಇಬ್ಬರು ಏಜೆಂಟ್‌ಗಳು ವಿರುದ್ಧ ವಾದಗಳನ್ನು ಮಂಡಿಸುತ್ತಾರೆ; ನ್ಯಾಯಾಧೀಶ ಏಜೆಂಟ್ ಅವುಗಳನ್ನು ಮೌಲ್ಯಮಾಪನ ಮಾಡುತ್ತದೆ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | ಉನ್ನತ | 60–120 ನಿಮಿಷ |
| 5.18 | Foundry Toolbox ಜೊತೆಗೆ ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್ | **ಐಚ್ಛಿಕ – ಕ್ಲೌಡ್ ಅಗತ್ಯವಿದೆ.** Foundry toolbox ಬಳಸುವ Python ಅಥವಾ .NET ಹೋಸ್ಟ್ ಮಾಡಿದ ಏಜೆಂಟ್; ಕರೆಗಾರನ ಬದಿಯ ಅನುಮೋದನಾ ಪರಿಶೀಲನೆ, ಆವೃತ್ತಿ ಪಿನ್ ಮಾಡುವುದು ಮತ್ತು ಪರಿಕರ ಹುಡುಕಾಟ ಸಹಿತ; Azure ಅಗತ್ಯವಿದೆ (ಪಾವತಿಸಬೇಕಾದ ಸಂಪನ್ಮೂಲಗಳು) | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | ಉನ್ನತ | 60–90 ನಿಮಿಷ |
| 5.19 | ಬೀಟಾ ವಿಸ್ತರಣೆಗಳು | **ಆಯ್ಕೆಯ ವಿಷಯ.** ಜೀವನಚಕ್ರದ ಹಂತದ ಪ್ರಕಾರ Skills, Server Cards ಮತ್ತು Events ಅನ್ನು ಹೋಲಿಸಿ; ಸ್ಥಳೀಯ poll-mode Events ಫಿಕ್ಸ್ಚರ್ ಚಲಾಯಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-beta-extensions/README.md) | ಉನ್ನತ | 45–60 ನಿಮಿಷ |
| 5.20 | Tasks ವಿಸ್ತರಣೆ | ಭರವಸೆಯ ಬದಲು task ಹಿಂತಿರುಗಿಸಿ: ಆಯ್ಕೆ ಮಾಡಿ, poll ಮಾಡಿ, ಇನ್‌ಪುಟ್ ನೀಡಿ, ರದ್ದುಗೊಳಿಸಿ ಮತ್ತು ಮರುಪ್ರಾರಂಭದ ನಂತರ ಮುಂದುವರಿಸಿ (ಬೀಟಾ ವಿಸ್ತರಣೆ); Python, C# | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-tasks/README.md) | ಉನ್ನತ | 60–75 ನಿಮಿಷ |
| 5.21 | ಗೇಟ್‌ವೇ ನೀತಿ | ಗೇಟ್‌ವೇ ನಿಜವಾಗಿ ಫಾರ್ವರ್ಡ್ ಮಾಡುವ ವಿನಂತಿಗೆ ಅನುಮತಿ ನೀಡಿ: ರೂಟಿಂಗ್ ಮತ್ತು `Mcp-Param-*` ಹೆಡರ್‌ಗಳನ್ನು ಬಾಡಿಯೊಂದಿಗೆ ಹೋಲಿಸಿ ಪರಿಶೀಲಿಸಿ, ಟೋಕನ್‌ನಿಂದ ಅನುಮತಿ ನೀಡಿ, ಅಗತ್ಯವಿದ್ದಾಗ ಹೆಚ್ಚಿನ ಸ್ಕೋಪ್ ಕೇಳಿ, W3C ಟ್ರೇಸ್ ಸಂದರ್ಭವನ್ನು ಮುಂದಕ್ಕೆ ಕಳುಹಿಸಿ ಮತ್ತು ಕಳೆದುಹೋದ ಬರಹಗಳನ್ನು ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸಿ; Python, TypeScript; ಐಚ್ಛಿಕ APIM ನೀತಿ | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-gateway-policy/README.md) | ಉನ್ನತ | 75–90 ನಿಮಿಷ |
| 5.22 | ಎಂಟರ್‌ಪ್ರೈಸ್ ದೃಢೀಕರಣ (ಆಯ್ಕೆಯ ವಿಷಯ) | ಈ ಟೋಕನ್ ಅನ್ನು ಯಾರು ನೀಡಿದ್ದಾರೆ, ಮತ್ತು ಯಾರಿಗಾಗಿ? ಬಳಕೆದಾರರ ಪ್ರತಿನಿಯೋಜನೆ, ಕ್ಲೈಂಟ್ ರುಜುವಾತುಗಳನ್ನು ಹೋಲಿಸಿ (M2M) ಮತ್ತು Enterprise-Managed Authorization ID-JAG ವಿನಿಮಯವನ್ನು issuer ಮತ್ತು audience ಆಧರಿಸಿ ಹೋಲಿಸಿ; ಸ್ಥಳೀಯ issuers ಮಾತ್ರ ಬಳಸಿ; Python, TypeScript | [ಮಾರ್ಗದರ್ಶಿ](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | ಉನ್ನತ | 60–90 ನಿಮಿಷ |
| 06 | ಸಮುದಾಯದ ಕೊಡುಗೆಗಳು | MCP ಪರಿಸರ ವ್ಯವಸ್ಥೆಗೆ ಕೊಡುಗೆ ನೀಡುವುದು ಹೇಗೆ | [ಮಾರ್ಗದರ್ಶಿ](./06-CommunityContributions/README.md) | ಮಧ್ಯಮ | 20–40 ನಿಮಿಷ |
| 6.1 | ಅನ್ವೇಷಣೆ ಎಂದರೆ ವಿಶ್ವಾಸವಲ್ಲ | ರೆಜಿಸ್ಟ್ರಿ ಪಟ್ಟಿಯನ್ನು ಮೌಲ್ಯೀಕರಿಸಿ, ಪರಿಕರ ವ್ಯಾಖ್ಯಾನಗಳನ್ನು ಪಿನ್ ಮಾಡಿ ಮತ್ತು ಅನ್ವೇಷಣೆಯನ್ನು ಅನುಮತಿಯಿಂದ ಪ್ರತ್ಯೇಕವಾಗಿರಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./06-CommunityContributions/discover-vs-trust/README.md) | ಮಧ್ಯಮ | 45–60 ನಿಮಿಷ |
| 07 | ಆರಂಭಿಕ ಅಳವಡಿಕೆಯಿಂದ ಬಂದ ಒಳನೋಟಗಳು | ನೈಜ ಜಗತ್ತಿನ ಅನುಷ್ಠಾನ ಕಥೆಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./07-LessonsfromEarlyAdoption/README.md) | ಮಧ್ಯಮ | 20–40 ನಿಮಿಷ |
| 7.1 | Microsoft MCP ಸರ್ವರ್‌ಗಳು | Microsoft MCP ಸರ್ವರ್ ಉದಾಹರಣೆಗಳನ್ನು ಅನ್ವೇಷಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | ಮಧ್ಯಮ | 20–40 ನಿಮಿಷ |
| 08 | MCPಗಾಗಿ ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು | ಕಾರ್ಯಕ್ಷಮತೆ, ದೋಷ ಸಹಿಷ್ಣುತೆ, ಸ್ಥಿತಿಸ್ಥಾಪಕತೆ | [ಮಾರ್ಗದರ್ಶಿ](./08-BestPractices/README.md) | ಮಧ್ಯಮ | 20–40 ನಿಮಿಷ |
| 8.1 | ವಿಶ್ವಾಸಾರ್ಹತೆ ಸೈಡ್‌ಕಾರ್‌ಗಳು | ವಿಶ್ವಾಸಾರ್ಹತೆಯ ಮಾದರಿಗಳನ್ನು ಅನ್ವೇಷಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./08-BestPractices/reliability-sidecars/README.md) | ಮಧ್ಯಮ | 60–120 ನಿಮಿಷ |
| 8.2 | ಪರಿಕರ ವಿನ್ಯಾಸ | ಮಾದರಿ ಆಯ್ಕೆಮಾಡಬಹುದಾದ ಮತ್ತು ಕ್ಲೈಂಟ್ ನಂಬಬಹುದಾದ ಪರಿಕರಗಳನ್ನು ವಿನ್ಯಾಸಗೊಳಿಸಿ: ರಚನಾತ್ಮಕ ಫಲಿತಾಂಶಗಳು, ಸ್ಕೀಮಾ ಮಿತಿಗಳು, ಪಿನ್ ಮಾಡಿದ ವ್ಯಾಖ್ಯಾನಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./08-BestPractices/tool-design/README.md) | ಮಧ್ಯಮ | 60–90 ನಿಮಿಷ |
| 09 | MCP ಕೇಸ್ ಸ್ಟಡಿಗಳು | ಪ್ರಾಯೋಗಿಕ ಅನುಷ್ಠಾನದ ಉದಾಹರಣೆಗಳು | [ಮಾರ್ಗದರ್ಶಿ](./09-CaseStudy/README.md) | ಮಧ್ಯಮ | 20–40 ನಿಮಿಷ |
| 9.1 | ದಸ್ತಾವೇಜೀಕರಣ MCP ಕೇಸ್ ಸ್ಟಡಿ | ದಸ್ತಾವೇಜೀಕರಣ ಸರ್ವರ್ ಸನ್ನಿವೇಶವನ್ನು ಅನ್ವೇಷಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./09-CaseStudy/docs-mcp/README.md) | ಮಧ್ಯಮ | 45–90 ನಿಮಿಷ |
| 10 | ಪ್ರಾಯೋಗಿಕ ಕಾರ್ಯಾಗಾರ | Microsoft Foundry Toolkit ಬಳಸಿ MCP ಸರ್ವರ್ ನಿರ್ಮಿಸುವುದು | [ಕಾರ್ಯಾಗಾರ](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | ಮಧ್ಯಮ | ನ್ಯಾವಿಗೇಶನ್ |
| 10.1 | ಮಾದರಿಗಳು ಮತ್ತು ಏಜೆಂಟ್‌ಗಳು | ಮಾದರಿಗಳು ಮತ್ತು ಏಜೆಂಟ್‌ಗಳನ್ನು ಅನ್ವೇಷಿಸಿ | [ಲ್ಯಾಬ್ 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | ಮಧ್ಯಮ | 45–90 ನಿಮಿಷ |
| 10.2 | ಬ್ರೌಸರ್ ಏಜೆಂಟ್ | ಬ್ರೌಸರ್ ಏಜೆಂಟ್ ಅನ್ನು ಸಂಪರ್ಕಿಸಿ | [ಲ್ಯಾಬ್ 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | ಮಧ್ಯಮ | 45–90 ನಿಮಿಷ |
| 10.3 | ಹವಾಮಾನ ಸರ್ವರ್ | ಹವಾಮಾನ ಸರ್ವರ್ ನಿರ್ಮಿಸಿ | [ಲ್ಯಾಬ್ 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | ಮಧ್ಯಮ | 45–90 ನಿಮಿಷ |
| 10.4 | ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯಪ್ರವಾಹ | Git ಮತ್ತು ಎಡಿಟರ್ ಕಾರ್ಯಪ್ರವಾಹವನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಿ | [ಲ್ಯಾಬ್ 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | ಮಧ್ಯಮ | 45–90 ನಿಮಿಷ |
| 11 | MCP ಸರ್ವರ್ ಡೇಟಾಬೇಸ್ ಏಕೀಕರಣ | PostgreSQL ಏಕೀಕರಣಕ್ಕಾಗಿ 13 ಲ್ಯಾಬ್‌ಗಳ ಸಮಗ್ರ ಪ್ರಾಯೋಗಿಕ ಕಲಿಕಾ ಮಾರ್ಗ | [ಲ್ಯಾಬ್‌ಗಳು](./11-MCPServerHandsOnLabs/README.md) | ಉನ್ನತ | ನ್ಯಾವಿಗೇಶನ್ |
| 11.1 | ಪರಿಚಯ | ಡೇಟಾಬೇಸ್ ಏಕೀಕರಣ ಮತ್ತು ಚಿಲ್ಲರೆ ವಿಶ್ಲೇಷಣೆಯ ಬಳಕೆಯ ಪ್ರಕರಣದೊಂದಿಗೆ MCP ಅವಲೋಕನ | [ಲ್ಯಾಬ್ 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.2 | ಕೋರ್ ಆರ್ಕಿಟೆಕ್ಚರ್ | MCP ಸರ್ವರ್ ಆರ್ಕಿಟೆಕ್ಚರ್, ಡೇಟಾಬೇಸ್ ಪದರಗಳು ಮತ್ತು ಭದ್ರತಾ ಮಾದರಿಗಳನ್ನು ಅರ್ಥಮಾಡಿಕೊಳ್ಳುವುದು | [ಲ್ಯಾಬ್ 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.3 | ಭದ್ರತೆ ಮತ್ತು ಬಹು-ಬಾಡಿಗೆದಾರ ವ್ಯವಸ್ಥೆ | ಸಾಲು ಮಟ್ಟದ ಭದ್ರತೆ, ದೃಢೀಕರಣ ಮತ್ತು ಬಹು-ಬಾಡಿಗೆದಾರರ ಡೇಟಾ ಪ್ರವೇಶ | [ಲ್ಯಾಬ್ 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.4 | ಪರಿಸರ ಸಿದ್ಧತೆ | ಅಭಿವೃದ್ಧಿ ಪರಿಸರ, Docker ಮತ್ತು Azure ಸಂಪನ್ಮೂಲಗಳನ್ನು ಸಿದ್ಧಪಡಿಸುವುದು | [ಲ್ಯಾಬ್ 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.5 | ಡೇಟಾಬೇಸ್ ವಿನ್ಯಾಸ | PostgreSQL ಸಿದ್ಧತೆ, ಚಿಲ್ಲರೆ ಸ್ಕೀಮಾ ವಿನ್ಯಾಸ ಮತ್ತು ಮಾದರಿ ಡೇಟಾ | [ಲ್ಯಾಬ್ 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.6 | MCP ಸರ್ವರ್ ಅನುಷ್ಠಾನ | ಡೇಟಾಬೇಸ್ ಏಕೀಕರಣದೊಂದಿಗೆ ಸರ್ವರ್ ನಿರ್ಮಿಸುವುದು | [ಲ್ಯಾಬ್ 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.7 | ಪರಿಕರ ಅಭಿವೃದ್ಧಿ | ಡೇಟಾಬೇಸ್ ಪ್ರಶ್ನೆ ಪರಿಕರಗಳು ಮತ್ತು ಸ್ಕೀಮಾ ಪರಿಶೀಲನೆ ರಚಿಸುವುದು | [ಲ್ಯಾಬ್ 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.8 | ಅರ್ಥಾತ್ಮಕ ಹುಡುಕಾಟ | Azure OpenAI ಮತ್ತು pgvector ಬಳಸಿ ವೆಕ್ಟರ್ ಎಂಬೆಡಿಂಗ್‌ಗಳನ್ನು ಅಳವಡಿಸುವುದು | [ಲ್ಯಾಬ್ 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.9 | ಪರೀಕ್ಷೆ ಮತ್ತು ಡೀಬಗ್ ಮಾಡುವುದು | ಪರೀಕ್ಷಾ ತಂತ್ರಗಳು, ಡೀಬಗ್ ಪರಿಕರಗಳು ಮತ್ತು ಮೌಲ್ಯೀಕರಣ ವಿಧಾನಗಳು | [ಲ್ಯಾಬ್ 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.10 | VS Code ಏಕೀಕರಣ | VS Code MCP ಏಕೀಕರಣ ಮತ್ತು AI Chat ಬಳಕೆಯನ್ನು ಸಂರಚಿಸುವುದು | [ಲ್ಯಾಬ್ 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.11 | ನಿಯೋಜನಾ ತಂತ್ರಗಳು | Docker ನಿಯೋಜನೆ, Azure Container Apps ಮತ್ತು ಸ್ಕೇಲಿಂಗ್ ಪರಿಗಣನೆಗಳು | [ಲ್ಯಾಬ್ 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.11a | ಎರಡು ನೈಜ ಪ್ರತಿರೂಪಗಳು | **ಆಯ್ಕೆಯ ವಿಷಯ.** ಹಂಚಿಕೊಂಡ ಸಂಗ್ರಹಣೆಯೊಂದಿಗೆ ಎರಡು ಪ್ರತಿರೂಪ ಪ್ರಕ್ರಿಯೆಗಳಲ್ಲಿ ಒಂದೇ ಕರೆಯನ್ನು ಚಲಾಯಿಸಿ, ಒಂದನ್ನು ಮರುಚಾಲನೆ ಮಾಡಿ, ಸುರಕ್ಷಿತವಾಗಿ ಮರುಪ್ರಯತ್ನಿಸಿ ಮತ್ತು ಟ್ರೇಸ್‌ಗಳನ್ನು ಪರಸ್ಪರ ಸಂಬಂಧಿಸಿ; ಐಚ್ಛಿಕವಾಗಿ ಬಜೆಟ್ ಮಿತಿಯ Azure ಟೆಂಪ್ಲೇಟ್ | [ಮಾರ್ಗದರ್ಶಿ](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | ಉನ್ನತ | 45–60 ನಿಮಿಷ |
| 11.12 | ಮೇಲ್ವಿಚಾರಣೆ | Application Insights, ಲಾಗಿಂಗ್, ಕಾರ್ಯಕ್ಷಮತೆಯ ಮೇಲ್ವಿಚಾರಣೆ | [ಲ್ಯಾಬ್ 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 11.13 | ಉತ್ತಮ ಅಭ್ಯಾಸಗಳು | ಕಾರ್ಯಕ್ಷಮತೆ ಸುಧಾರಣೆ, ಭದ್ರತೆ ಬಲಪಡಿಸುವುದು ಮತ್ತು ಉತ್ಪಾದನಾ ಸಲಹೆಗಳು | [ಲ್ಯಾಬ್ 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | ಉನ್ನತ | ಪ್ರತಿ ಲ್ಯಾಬ್‌ಗೆ 45–90 ನಿಮಿಷ |
| 12 | ಪರಿಕರಗಳು | MCP ಸರ್ವರ್‌ಗಳನ್ನು ಹೋಸ್ಟ್ ಅಪ್ಲಿಕೇಶನ್‌ಗಳಿಗೆ ಸಂಪರ್ಕಿಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./12-tooling/README.md) | ಮಧ್ಯಮ | 20–40 ನಿಮಿಷ |
| 12.1 | Copilot ಅಪ್ಲಿಕೇಶನ್ | Copilot ಅಪ್ಲಿಕೇಶನ್‌ನಲ್ಲಿ MCP ಸರ್ವರ್‌ಗಳನ್ನು ಬಳಸಿ | [ಮಾರ್ಗದರ್ಶಿ](./12-tooling/01-copilot-app/README.md) | ಮಧ್ಯಮ | 45–90 ನಿಮಿಷ |

## ಮಾದರಿ ಕೋಡ್ ಪ್ರಾಜೆಕ್ಟ್‌ಗಳು

ಪ್ರಾರಂಭಿಸಲು ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾದರಿಯನ್ನು ಆಯ್ಕೆಮಾಡಿ, ನಂತರ ಪ್ರಾಯೋಗಿಕ ಅನುಷ್ಠಾನಗಳನ್ನು ಅನ್ವೇಷಿಸಿ.

### ಮೂಲಭೂತ MCP ಕ್ಯಾಲ್ಕುಲೇಟರ್ ಮಾದರಿಗಳು

| ಭಾಷೆ | ವಿವರಣೆ | ಲಿಂಕ್ |
|----------|-------------|------|
| C# | MCP ಸರ್ವರ್ ಉದಾಹರಣೆ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./03-GettingStarted/samples/csharp/README.md) |
| Java | MCP ಕ್ಯಾಲ್ಕುಲೇಟರ್ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | MCP ಡೆಮೊ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./03-GettingStarted/samples/javascript/README.md) |
| Python | MCP ಸರ್ವರ್ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./03-GettingStarted/samples/python/README.md) |
| TypeScript | MCP ಉದಾಹರಣೆ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./03-GettingStarted/samples/typescript/README.md) |
| Rust | MCP ಉದಾಹರಣೆ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./03-GettingStarted/samples/rust/README.md) |

### ಸುಧಾರಿತ MCP ಅನುಷ್ಠಾನಗಳು

| ಭಾಷೆ | ವಿವರಣೆ | ಲಿಂಕ್ |
|----------|-------------|------|
| C# | ಸುಧಾರಿತ ಮಾದರಿ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./04-PracticalImplementation/samples/csharp/README.md) |
| Spring ಹೊಂದಿರುವ Java | ಕಂಟೇನರ್ ಅಪ್ಲಿಕೇಶನ್ ಉದಾಹರಣೆ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | ಸುಧಾರಿತ ಮಾದರಿ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | ಸಂಕೀರ್ಣ ಅನುಷ್ಠಾನ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | ಕಂಟೇನರ್ ಮಾದರಿ | [ಕೋಡ್ ವೀಕ್ಷಿಸಿ](./04-PracticalImplementation/samples/typescript/README.md) |

## ಅಗತ್ಯ ಹಿನ್ನೆಲೆ

MCP ಒಂದು ಪ್ರೋಟೋಕಾಲ್: ಮಾಹಿತಿ ವಿನಿಮಯಕ್ಕಾಗಿ ಹಂಚಿಕೊಂಡ ನಿಯಮಗಳ ಸಮೂಹ. MCP **ಹೋಸ್ಟ್** ಎಂಬುದು ಮಾದರಿಯೊಂದಿಗಿನ ಸಂವಹನಗಳನ್ನು ನಿರ್ವಹಿಸುವ ಮತ್ತು ತಾನು ಸಂಪರ್ಕಿಸುವ ಪ್ರತಿಯೊಂದು MCP **ಕ್ಲೈಂಟ್** ಅನ್ನು ರಚಿಸುವ ಅಪ್ಲಿಕೇಶನ್ ಆಗಿದೆ. ಪ್ರತಿಯೊಂದು ಕ್ಲೈಂಟ್ ಒಂದೇ MCP **ಸರ್ವರ್** ನೊಂದಿಗೆ ಸಂವಹನ ನಡೆಸುತ್ತದೆ. ಸರ್ವರ್‌ಗಳು ಪರಿಕರಗಳು, ಸಂಪನ್ಮೂಲಗಳು ಮತ್ತು ಪ್ರಾಂಪ್ಟ್‌ಗಳಂತಹ ಸಾಮರ್ಥ್ಯಗಳನ್ನು ಒದಗಿಸುತ್ತವೆ. ಮಾದರಿಯು ಸ್ವತಃ MCP ಕ್ಲೈಂಟ್ ಅಲ್ಲ.

## ಸಹಾಯ ಮತ್ತು ಸಂಪನ್ಮೂಲಗಳು

- ದೃಶ್ಯ ನಕ್ಷೆ ಮತ್ತು ಶಿಫಾರಸು ಮಾಡಲಾದ ಕಲಿಕೆಯ ಮಾರ್ಗಗಳಿಗಾಗಿ [ಅಧ್ಯಯನ ಮಾರ್ಗದರ್ಶಿ](./study_guide.md) ಅನ್ನು, ಪರಿಚಯವಿಲ್ಲದ ಪದಗಳಿಗಾಗಿ [ಪದಕೋಶ](./00-Introduction/glossary.md) ವನ್ನು ಮತ್ತು ಪಠ್ಯಕ್ರಮದ ನವೀಕರಣಗಳಿಗಾಗಿ [ಬದಲಾವಣೆಗಳ ಪಟ್ಟಿ](./changelog.md) ಯನ್ನು ಬಳಸಿ.
- MCP ಕುರಿತು ಚರ್ಚಿಸಲು [Microsoft Foundry Discord](https://discord.gg/nTYy5BXMWG) ಗೆ ಸೇರಿ, ಅಥವಾ ಉತ್ಪನ್ನದ ಕುರಿತು ಅಭಿಪ್ರಾಯ ಮತ್ತು ದೋಷಗಳನ್ನು ತಿಳಿಸಲು [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum) ಗೆ ಭೇಟಿ ನೀಡಿ.
- MCP [ದಸ್ತಾವೇಜನ್ನು](https://modelcontextprotocol.io/) ಮತ್ತು [MCP ಸಮುದಾಯ](https://modelcontextprotocol.io/community/communication).

### ಅನ್ನು ಅನ್ವೇಷಿಸಿ.

#### ಬಹುಭಾಷಾ ಬೆಂಬಲ [ಸಹಕಾರಿ ಅನುವಾದಕರಿಂದ ನಿರ್ವಹಿಸಲಾದ ಅನುವಾದಗಳು](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[ಅರೇಬಿಕ್](../ar/README.md) | [ಬಂಗಾಳಿ](../bn/README.md) | [ಬಲ್ಗೇರಿಯನ್](../bg/README.md) | [ಬರ್ಮೀಸ್ (ಮ್ಯಾನ್ಮಾರ್)](../my/README.md) | [ಚೈನೀಸ್ (ಸರಳೀಕೃತ)](../zh-CN/README.md) | [ಚೈನೀಸ್ (ಸಾಂಪ್ರದಾಯಿಕ, ಹಾಂಗ್ ಕಾಂಗ್)](../zh-HK/README.md) | [ಚೈನೀಸ್ (ಸಾಂಪ್ರದಾಯಿಕ, ಮಕಾವು)](../zh-MO/README.md) | [ಚೈನೀಸ್ (ಸಾಂಪ್ರದಾಯಿಕ, ತೈವಾನ್)](../zh-TW/README.md) | [ಕ್ರೊಯೇಷಿಯನ್](../hr/README.md) | [ಜೆಕ್](../cs/README.md) | [ಡ್ಯಾನಿಷ್](../da/README.md) | [ಡಚ್](../nl/README.md) | [ಎಸ್ಟೋನಿಯನ್](../et/README.md) | [ಫಿನ್ನಿಷ್](../fi/README.md) | [ಫ್ರೆಂಚ್](../fr/README.md) | [ಜರ್ಮನ್](../de/README.md) | [ಗ್ರೀಕ್](../el/README.md) | [ಹೀಬ್ರೂ](../he/README.md) | [ಹಿಂದಿ](../hi/README.md) | [ಹಂಗೇರಿಯನ್](../hu/README.md) | [ಇಂಡೋನೇಷಿಯನ್](../id/README.md) | [ಇಟಾಲಿಯನ್](../it/README.md) | [ಜಪಾನೀಸ್](../ja/README.md) | [ಕನ್ನಡ](./README.md) | [ಖಮೇರ್](../km/README.md) | [ಕೊರಿಯನ್](../ko/README.md) | [ಲಿಥುವೇನಿಯನ್](../lt/README.md) | [ಮಲಯ್](../ms/README.md) | [ಮಲಯಾಳಂ](../ml/README.md) | [ಮರಾಠಿ](../mr/README.md) | [ನೇಪಾಳಿ](../ne/README.md) | [ನೈಜೀರಿಯನ್ ಪಿಜಿನ್](../pcm/README.md) | [ನಾರ್ವೇಜಿಯನ್](../no/README.md) | [ಪರ್ಷಿಯನ್ (ಫಾರ್ಸಿ)](../fa/README.md) | [ಪೋಲಿಷ್](../pl/README.md) | [ಪೋರ್ಚುಗೀಸ್ (ಬ್ರೆಜಿಲ್)](../pt-BR/README.md) | [ಪೋರ್ಚುಗೀಸ್ (ಪೋರ್ಚುಗಲ್)](../pt-PT/README.md) | [ಪಂಜಾಬಿ (ಗುರ್ಮುಖಿ)](../pa/README.md) | [ರೊಮೇನಿಯನ್](../ro/README.md) | [ರಷ್ಯನ್](../ru/README.md) | [ಸರ್ಬಿಯನ್ (ಸಿರಿಲಿಕ್)](../sr/README.md) | [ಸ್ಲೋವಾಕ್](../sk/README.md) | [ಸ್ಲೊವೇನಿಯನ್](../sl/README.md) | [ಸ್ಪ್ಯಾನಿಷ್](../es/README.md) | [ಸ್ವಾಹಿಲಿ](../sw/README.md) | [ಸ್ವೀಡಿಷ್](../sv/README.md) | [ಟ್ಯಾಗಲೋಗ್ (ಫಿಲಿಪಿನೋ)](../tl/README.md) | [ತಮಿಳು](../ta/README.md) | [ತೆಲುಗು](../te/README.md) | [ಥಾಯ್](../th/README.md) | [ಟರ್ಕಿಶ್](../tr/README.md) | [ಉಕ್ರೇನಿಯನ್](../uk/README.md) | [ಉರ್ದು](../ur/README.md) | [ವಿಯೆಟ್ನಾಮೀಸ್](../vi/README.md)

> **ಸ್ಥಳೀಯವಾಗಿ ಕ್ಲೋನ್ ಮಾಡಲು ಬಯಸುವಿರಾ??**
>
> ಈ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ 50ಕ್ಕೂ ಹೆಚ್ಚು ಭಾಷೆಗಳ ಅನುವಾದಗಳಿವೆ; ಇದರಿಂದ ಡೌನ್‌ಲೋಡ್ ಗಾತ್ರ ಗಣನೀಯವಾಗಿ ಹೆಚ್ಚುತ್ತದೆ. ಅನುವಾದಗಳಿಲ್ಲದೆ ಕ್ಲೋನ್ ಮಾಡಲು, sparse checkout ಬಳಸಿ:
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> ಇದರಿಂದ ಹೆಚ್ಚು ವೇಗದ ಡೌನ್‌ಲೋಡ್‌ನೊಂದಿಗೆ ಕೋರ್ಸ್ ಪೂರ್ಣಗೊಳಿಸಲು ಬೇಕಾದ ಎಲ್ಲವೂ ನಿಮಗೆ ದೊರೆಯುತ್ತದೆ.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 ಕಲಿಕಾ ಸಮುದಾಯಕ್ಕೆ ಕೊಡುಗೆ ನೀಡುವುದು

ನಿಮ್ಮಂತಹ ಕಲಿಯುವವರ ಕೊಡುಗೆಗಳಿಂದ ಈ ಪಠ್ಯಕ್ರಮ ಇನ್ನಷ್ಟು ಉತ್ತಮವಾಗುತ್ತದೆ! ನೀವು ಮುದ್ರಣದೋಷವನ್ನು ಸರಿಪಡಿಸುತ್ತಿರಲಿ, ಹೆಚ್ಚು ಸ್ಪಷ್ಟವಾದ ವಿವರಣೆಯನ್ನು ಸೂಚಿಸುತ್ತಿರಲಿ ಅಥವಾ ಹೊಸ ಉದಾಹರಣೆಯನ್ನು ಸೇರಿಸುತ್ತಿರಲಿ, ನಿಮ್ಮ ಕೊಡುಗೆಗಳು ಇತರ ಆರಂಭಿಕರಿಗೆ ಯಶಸ್ವಿಯಾಗಲು ನೆರವಾಗುತ್ತವೆ.

ಕೊಡುಗೆ ನೀಡಿದ Microsoft ಮೌಲ್ಯಯುತ ವೃತ್ತಿಪರರಿಗೆ ಧನ್ಯವಾದಗಳು [ಶಿವಂ ಗೋಯಲ್](https://www.linkedin.com/in/shivam2003/) ಕೋಡ್ ಮಾದರಿಗಳನ್ನು ಒದಗಿಸಿದ್ದಕ್ಕಾಗಿ.

ಕೊಡುಗೆ ನೀಡುವ ಪ್ರಕ್ರಿಯೆಯನ್ನು ಸ್ವಾಗತಾರ್ಹ ಮತ್ತು ಸಹಾಯಕವಾಗುವಂತೆ ರೂಪಿಸಲಾಗಿದೆ. ಹೆಚ್ಚಿನ ಕೊಡುಗೆಗಳಿಗೆ Contributor License Agreement (CLA)ಅಗತ್ಯವಿರುತ್ತದೆ; ಸ್ವಯಂಚಾಲಿತ ಪರಿಕರಗಳು ಈ ಪ್ರಕ್ರಿಯೆಯಲ್ಲಿ ನಿಮಗೆ ಸುಲಭವಾಗಿ ಮಾರ್ಗದರ್ಶನ ನೀಡುತ್ತವೆ.

## 📜 ಮುಕ್ತ ಮೂಲ ಕಲಿಕೆ

ಈ ಸಂಪೂರ್ಣ ಪಠ್ಯಕ್ರಮವು MIT [ಪರವಾನಗಿ](../../LICENSE)ಅಡಿಯಲ್ಲಿ ಲಭ್ಯವಿದೆ. ಅಂದರೆ ನೀವು ಇದನ್ನು ಸ್ವತಂತ್ರವಾಗಿ ಬಳಸಬಹುದು, ಮಾರ್ಪಡಿಸಬಹುದು ಮತ್ತು ಹಂಚಿಕೊಳ್ಳಬಹುದು. ಎಲ್ಲೆಡೆ ಇರುವ ಡೆವಲಪರ್‌ಗಳಿಗೆ MCP ಜ್ಞಾನ ಲಭ್ಯವಾಗಿಸುವ ನಮ್ಮ ಧ್ಯೇಯಕ್ಕೆ ಇದು ಬೆಂಬಲ ನೀಡುತ್ತದೆ.
## 🤝 ಕೊಡುಗೆ ಮಾರ್ಗಸೂಚಿಗಳು

ಈ ಯೋಜನೆಯು ಕೊಡುಗೆಗಳು ಮತ್ತು ಸಲಹೆಗಳನ್ನು ಸ್ವಾಗತಿಸುತ್ತದೆ. ಹೆಚ್ಚಿನ ಕೊಡುಗೆಗಳಿಗೆ ನೀವು
ಕೊಡುಗೆದಾರರ ಪರವಾನಗಿ ಒಪ್ಪಂದಕ್ಕೆ (CLA) ಸಮ್ಮತಿಸಬೇಕು. ಆ ಮೂಲಕ ನಮಗೆ ಹಕ್ಕುಗಳನ್ನು ನೀಡುವ ಹಕ್ಕು ನಿಮಗಿದೆ ಮತ್ತು ನೀವು ನಿಜವಾಗಿಯೂ ಅವುಗಳನ್ನು ನಮಗೆ ನೀಡುತ್ತೀರಿ ಎಂದು ಘೋಷಿಸುತ್ತೀರಿ.
ನಿಮ್ಮ ಕೊಡುಗೆಯನ್ನು ಬಳಸಲು ಇರುವ ಹಕ್ಕುಗಳು. ವಿವರಗಳಿಗಾಗಿ, ಭೇಟಿ ನೀಡಿ <https://cla.opensource.microsoft.com>.

ನೀವು ಪುಲ್ ರಿಕ್ವೆಸ್ಟ್ ಸಲ್ಲಿಸಿದಾಗ, ನಿಮಗೆ ಒದಗಿಸಬೇಕಾದ ಅಗತ್ಯವಿದೆಯೇ ಎಂದು CLA ಬಾಟ್ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ನಿರ್ಧರಿಸುತ್ತದೆ
CLA ಮತ್ತು PR ಅನ್ನು ಸೂಕ್ತವಾಗಿ ಗುರುತಿಸುತ್ತದೆ (ಉದಾ., ಸ್ಥಿತಿ ಪರಿಶೀಲನೆ, ಕಾಮೆಂಟ್)ಯನ್ನು. ಬಾಟ್ ಒದಗಿಸಿದ ಸೂಚನೆಗಳನ್ನು
ಸರಳವಾಗಿ ಅನುಸರಿಸಿ. ನಮ್ಮ CLA ಬಳಸುವ ಎಲ್ಲ ರೆಪೊಸಿಟರಿಗಳಲ್ಲಿ ನೀವು ಇದನ್ನು ಒಂದೇ ಬಾರಿ ಮಾತ್ರ ಮಾಡಬೇಕಾಗುತ್ತದೆ.

ಈ ಯೋಜನೆಯು [Microsoft ಮುಕ್ತ ಮೂಲ ನಡವಳಿಕೆ ಸಂಹಿತೆ](https://opensource.microsoft.com/codeofconduct/).
ಯನ್ನು ಅಳವಡಿಸಿಕೊಂಡಿದೆ. ಹೆಚ್ಚಿನ ಮಾಹಿತಿಗಾಗಿ ನೋಡಿ [ನಡವಳಿಕೆ ಸಂಹಿತೆಯ FAQ](https://opensource.microsoft.com/codeofconduct/faq/) ಅಥವಾ
ಸಂಪರ್ಕಿಸಿ [opencode@microsoft.com](mailto:opencode@microsoft.com) ಹೆಚ್ಚುವರಿ ಪ್ರಶ್ನೆಗಳು ಅಥವಾ ಅಭಿಪ್ರಾಯಗಳಿದ್ದರೆ.

---

*ನಿಮ್ಮ MCP ಪ್ರಯಾಣವನ್ನು ಆರಂಭಿಸಲು ಸಿದ್ಧರಿದ್ದೀರಾ? ಇದರೊಂದಿಗೆ ಪ್ರಾರಂಭಿಸಿ [ಮಾಡ್ಯೂಲ್ 00 - MCP ಪರಿಚಯ](./00-Introduction/README.md) ಮತ್ತು Model Context Protocol ಅಭಿವೃದ್ಧಿಯ ಜಗತ್ತಿನಲ್ಲಿ ನಿಮ್ಮ ಮೊದಲ ಹೆಜ್ಜೆಗಳನ್ನು ಇರಿಸಿ!*



## 🎒 ಇತರ ಕೋರ್ಸ್‌ಗಳು
ನಮ್ಮ ತಂಡವು ಇತರ ಕೋರ್ಸ್‌ಗಳನ್ನೂ ರೂಪಿಸುತ್ತದೆ! ಇವುಗಳನ್ನು ನೋಡಿ:

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![ಆರಂಭಿಕರಿಗಾಗಿ LangChain4j](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![ಆರಂಭಿಕರಿಗಾಗಿ LangChain.js](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![ಆರಂಭಿಕರಿಗಾಗಿ LangChain](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / ಏಜೆಂಟ್‌ಗಳು
[![ಆರಂಭಿಕರಿಗಾಗಿ AZD](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ Edge AI](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ MCP](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ AI ಏಜೆಂಟ್‌ಗಳು](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### ಜನರೇಟಿವ್ AI ಸರಣಿ
[![ಆರಂಭಿಕರಿಗಾಗಿ ಜನರೇಟಿವ್ AI](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![ಜನರೇಟಿವ್ AI (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![ಜನರೇಟಿವ್ AI (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![ಜನರೇಟಿವ್ AI (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### ಮೂಲ ಕಲಿಕೆ
[![ಆರಂಭಿಕರಿಗಾಗಿ ML](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ ಡೇಟಾ ಸೈನ್ಸ್](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ AI](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ ಸೈಬರ್ ಭದ್ರತೆ](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![ಆರಂಭಿಕರಿಗಾಗಿ ವೆಬ್ ಅಭಿವೃದ್ಧಿ](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ IoT](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![ಆರಂಭಿಕರಿಗಾಗಿ XR ಅಭಿವೃದ್ಧಿ](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Copilot ಸರಣಿ
[![AI ಜೋಡಿ ಪ್ರೋಗ್ರಾಮಿಂಗ್‌ಗಾಗಿ Copilot](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![C ಗಾಗಿ Copilot#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![Copilot ಸಾಹಸ](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->