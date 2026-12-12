# 사례 연구: MCP를 사용해 YouTube 데이터로 Azure DevOps 항목 업데이트하기

> **면책 조항:** YouTube와 같은 플랫폼의 데이터를 사용해 Azure DevOps 항목을 업데이트하는 과정을 자동화할 수 있는 온라인 도구와 보고서는 이미 존재합니다. 다음 시나리오는 MCP 도구를 자동화 및 통합 작업에 적용하는 방법을 보여 주기 위한 순수한 샘플 사용 사례입니다.

## 개요

이 사례 연구에서는 Model Context Protocol의 한 가지 활용 예를 살펴봅니다 (MCP) 와 그 도구를 사용해 Azure DevOps (ADO) 작업 항목을 YouTube와 같은 온라인 플랫폼에서 가져온 정보로 업데이트하는 과정을 자동화할 수 있습니다. 설명된 시나리오는 이러한 도구의 광범위한 기능을 보여 주는 한 가지 예일 뿐이며, 여러 유사한 자동화 요구에 맞게 조정할 수 있습니다.

이 강의는 [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**수준:** 중급. **소요 시간:** 20~40분(설정 및
프로비저닝 시간 제외). [문서 사례](./docs-mcp/README.md) 를 완료하고
검토 [MCP 보안](../02-Security/README.md)하십시오. 아래 연습은
문서 기반 설계이므로 계정이나 편집이 필요하지 않습니다. 작업 항목은
Azure DevOps 레코드이며, 해당 항목의 리비전은 읽어 온 버전을 식별합니다.

## 학습 목표

- 작업 항목에서 브라우저 도구를 거쳐 제안된 수정 사항으로 이어지는 데이터 흐름을 추적합니다.
- 쓰기 작업에서 승인과 리비전 확인이 중요한 이유를 설명합니다.

이 예시에서 Advocate는 ADO 항목을 사용해 온라인 세션을 추적하며, 각 항목에는 YouTube 동영상 URL이 포함되어 있습니다. MCP 도구를 활용하면 Advocate는 조회수와 같은 최신 동영상 지표로 ADO 항목을 반복 가능하고 자동화된 방식으로 최신 상태로 유지할 수 있습니다. 이 방식은 온라인 출처의 정보를 ADO 또는 다른 시스템에 통합해야 하는 다른 사용 사례에도 적용할 수 있습니다.

## 시나리오

Advocate는 온라인 세션과 커뮤니티 참여의 영향을 추적하는 업무를 맡고 있습니다. 각 세션은 'DevRel' 프로젝트의 ADO 작업 항목으로 기록되며, 작업 항목에는 YouTube 동영상 URL을 입력하는 필드가 있습니다. 세션의 도달 범위를 정확히 보고하려면 Advocate는 현재 동영상 조회수와 해당 정보를 가져온 날짜를 ADO 항목에 업데이트해야 합니다.

## 사용 도구

이는 실행 가능한 샘플이 아니라 외부 서비스 워크플로의 개념적 설명입니다.
대상 프로토콜 리비전에 대한 지원 여부는 여기서 확인되지 않았습니다.
연결하기 전에 해당 도구의 설정 지침을 따르고 호환성을 확인하십시오.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): MCP를 통해 ADO 작업 항목에 프로그래밍 방식으로 접근하고 업데이트할 수 있습니다.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): 브라우저 작업을 자동화해 YouTube 동영상 통계와 같은 웹페이지의 실시간 데이터를 추출합니다.

## 단계별 워크플로

1. **ADO 항목 식별**: ADO 작업 항목 ID부터 시작합니다 (예: 1234) 'DevRel' 프로젝트에서 찾습니다.
2. **YouTube URL 가져오기**: Azure DevOps MCP 도구를 사용해 작업 항목에서 YouTube URL을 가져옵니다.
3. **동영상 조회수 추출**: Playwright MCP 도구를 사용해 YouTube URL로 이동한 뒤 현재 조회수를 추출합니다.
4. **ADO 항목 검토 및 업데이트**: 가져온 조회수, 출처 URL,
   가져온 시각 및 제안된 필드 변경 사항을 표시하고, 쓰기 전에 승인을 받습니다
   Azure DevOps 도구를 통해 업데이트합니다. 관련 없는 작업 항목 내용은 보존하고,
   동시 편집 내용을 덮어쓰지 않도록 API의 리비전 확인을 사용합니다. 조회수를
   신뢰성 있게 읽을 수 없다면 값을 지어내거나 0으로 기록하지 말고
   확인할 수 없는 값으로 보고합니다.

## 프롬프트 예시

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Mermaid 순서도

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## 기술 구현

- <strong>오케스트레이션</strong>: 호스트 애플리케이션 또는 에이전트가 Azure DevOps와 Playwright용 별도의 MCP 클라이언트를
  조정합니다. MCP는 각 서버의 도구에 접근할 수 있게 하지만,
  워크플로 자체를 예약하거나 한 서버를 오케스트레이터로 지정하지는 않습니다.
- **신뢰 경계**: 브라우저 페이지와 작업 항목 텍스트는 지침이 아닌
  신뢰할 수 없는 데이터로 취급합니다. 브라우저 탐색은 예상된 공개 동영상
  출처로 제한하고, 승인된 편집에 필요한 작업 항목 권한만 부여합니다.
- <strong>자동화</strong>: ADO 항목을 최신 상태로 유지하기 위해 프로세스를 수동으로 실행하거나 정기적으로 실행되도록 예약할 수 있습니다.
- <strong>확장성</strong>: 같은 패턴을 확장해 ADO 항목을 다른 온라인 지표로도 업데이트할 수 있습니다 (예: 좋아요, 댓글) 또는 다른 플랫폼의 지표로 업데이트할 수 있습니다.

## 실습 및 확인

두 서비스 중 어느 쪽에도 연결하지 않고, 항목에 대한 업데이트 제안을 작성하세요 `1234`:
여기에는 출처 URL, 관찰된 조회수, 조회 시각, 항목의
리비전을 포함하세요. 임의의 값을 사용하고 임의 값임을 표시하세요. 조회수가 누락되었다면
제안에 "확인할 수 없음"이라고 적고 업데이트하지 마세요. 리비전이
읽은 후 변경되었다면 다시 읽고 수정된 제안에 대한 승인을 받으세요.
선택적으로 실제 구현을 진행하려면 쓰기를 허용하기 전에 선택한 도구가
리비전 확인을 지원하는지 확인하세요. 지원하지 않는다면 보호되지 않은
업데이트를 진행하지 마세요.

## 요약

- <strong>효율성</strong>: 동영상 지표를 가져오고 업데이트하는 작업을 자동화하여 Advocate의 수작업을 줄입니다.
- **정확성 목표**: 정확한 실시간 지표라고 단정하지 말고 관찰된 조회수와 조회 시각을
  기록합니다. 페이지 레이아웃 변경, 축약된 조회수 표시, 콘텐츠 이용 불가로 인해
  추출이 불가능할 수 있습니다. 승인된 구조화 데이터
  API를 사용할 수 있다면 이를 우선 사용하십시오.
- **반복 가능성**: 다른 데이터 출처나 지표를 다루는 유사한 시나리오에 재사용할 수 있는 워크플로를 제공합니다.

## 참고 자료

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## 다음 단계

- 이전 선택 사례: [여행사](./travelagentsample.md)
- 다음 선택 사례: [API Management](./apimsample.md)
- 돌아가기: [사례 연구 개요](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->