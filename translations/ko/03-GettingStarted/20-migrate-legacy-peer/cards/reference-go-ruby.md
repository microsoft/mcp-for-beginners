# Go 및 Ruby 참고 사항

> 이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 내용은 학습 경로가 아닌 참고 사항입니다. 과정에는 Go 또는 Ruby
솔루션이 없으므로 공용 트랜스크립트를 대상으로 실행할 내용이 없습니다. 각
참고 사항은 마이그레이션 팀에서 흔히 묻는 질문 하나에 답하고, 답을 확인할 수 있는
릴리스 링크를 제공합니다.

> [!NOTE]
> **검증되지 않음:** 이 실습에서는 Go와 Ruby를 설치하거나 실행하지 않았습니다. 아래의 모든
> 내용은 링크된 태그 소스 및 릴리스 노트에서 인용하거나 요약한
> 것입니다.

## Go 1.9.0: 상태 유지형 HTTP가 조용히 버전을 낮춰 협상함

Go SDK 1.9.0은 수정 및 강화 릴리스입니다. 해당
[릴리스 노트](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
에는 "새 프로토콜 버전을 추가하지 않습니다: `2026-07-28` 가장 최신 버전으로 남아 있습니다
SDK가 협상하는"이라고 되어 있습니다. 2026-07-28 지원은
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
에서 추가되었으며, 해당 릴리스에는 확인할 설정 이름이 나와 있습니다:

> 스트리밍 가능한 HTTP 전송은 프로토콜 버전
> `2026-07-28` 일 때만 요청을 수락합니다 `StreamableHTTPOptions.Stateless = true`. 다음을 원한다면
> HTTP를 통해 새 프로토콜을 노출하려면 `Stateless = true`로 설정하세요. 다음을 원한다면
> 상태 유지 세션을 유지하려면 클라이언트는 다음 버전으로 낮춰 협상합니다 `2025-11-25`.

필드 이름은 `Stateless bool` 입니다 `StreamableHTTPOptions`
([`mcp/streamable.go` v1.9.0의 L146-163](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
주석에서는 이를 세션리스 MCP와 연결합니다
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)).
무상태 모드에서는 핸들러가 다음 항목만 수락하며 `POST`에는 `GET` 및 `DELETE` 에는
`405 Method Not Allowed` (L157, L414-423).

**이 실습에서 중요한 이유.** 상태 유지형 Go 서버라고 해서 최신
클라이언트가 실패하는 것은 아닙니다. 서버는 응답하고, 클라이언트는 2025-11-25 버전을 사용하게 됩니다. Python SDK 2.3.0에도 이 경우에 대한
주석이 있습니다. 서버가 다음에 응답하지만 `server/discover` 현대적인 버전을
알리지 않는 경우입니다 ("go-sdk의 상태 유지형 스트리밍 기본 설정은
이렇게 동작합니다") 대체 버전으로 `initialize` 전환됩니다 (`mcp/client/_probe.py` L104-111). 이것이 바로
이 실습의 `require_modern()` 가드가 잡아내는 조용한 버전 다운그레이드입니다. Go HTTP 서버를
마이그레이션한다면 다음을 설정하고 `Stateless = true` 빌드만 확인하지 말고 트레이스도 확인하세요
.

## Ruby 1.13.0: 여러 프로세스를 위한 구독 버스

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
플러그형 구독 버스를 추가합니다
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). 이 버스가 해결하는
문제는 확장성입니다. `subscriptions/listen` 스트림은
이를 수락한 프로세스 안에 있으므로, 다른 워커나 복제본이 게시한 변경 사항은 해당 스트림에 도달하지 못했습니다. PR에서는 이를 "현대적 수명 주기에 남아 있는 유일한
프로세스 간 상태"라고 부릅니다.
"현대적 수명 주기에 남아 있는 유일한 프로세스 간 상태"라고 부릅니다.

- 스트리밍 가능한 HTTP 전송에 버스를 전달하려면 `subscription_bus:`
  키워드 인수를 사용합니다
  ([`streamable_http_transport.rb` v1.13.0의 L262](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  다음에 응답해야 합니다: `publish` 및 `subscribe`. 그렇지 않으면 전송에서 다음 예외가 발생합니다
  `ArgumentError` (L380-382).
- 기본값은 `MCP::Server::SubscriptionBus` 프로세스 내 방식입니다
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- 의 [구독 가이드](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  에는 Redis 기반 버스의 개략적인 구현이 나와 있습니다. SDK에는 브로커 어댑터가 포함되어 있지 않습니다.

**Python과 비교해 보세요.** 의
[구독 강의](../../19-subscriptions/README.md) 에서는 Python의
`InMemorySubscriptionBus` 을 사용하며, 로드 밸런서 뒤에 있는 복제본에는 다음이 필요하다고 설명합니다:
공유 게시-구독 서비스를 기반으로 하는 `SubscriptionBus` 가 필요합니다. Ruby PR에서는 Python의
과 TypeScript의 `SubscriptionBus` 와 같은 접점을 이식했다고
`ServerEventBus`합니다. 세 가지 모두 설계상의 질문은 같습니다. 스트림을 어떤
프로세스가 보유하며, 다른 곳에서 발생한 변경 사항은 어떻게 스트림에 전달될까요?

## 티어는 기능을 보장하지 않습니다

의 [SDK 목록](https://modelcontextprotocol.io/docs/sdk)에서 Go와 Ruby는
모두 Tier 1입니다. [SDK 티어 페이지](https://modelcontextprotocol.io/community/sdk-tiers)
에는 Tasks와 같은 프로토콜 확장은 "어떤 티어에서도 필수 사항이 아니다"라고 나와 있습니다. 필요한 기능이 있는지 각
릴리스의 노트를 확인하세요.

다음으로 돌아가기: [강의 개요](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->