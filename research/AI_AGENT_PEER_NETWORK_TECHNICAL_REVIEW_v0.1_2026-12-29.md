---
document_id: AUREN-AI-AGENT-PEER-NETWORK-REVIEW-20261229
document_type: technical_research_assessment
version: 0.1
status: PROPOSED_NOT_CANONICAL
created: 2026-12-29
evidence_status: public_source_review_plus_repository_metadata
implementation_status: NOT_IMPLEMENTED
empirical_validation: NOT_RUN
independent_review: NOT_RUN
security_audit: NOT_RUN
canonical_relation:
  - OCP-NES v1.2 remains the reference baseline
  - AUREN-9 execution and evidence contract v1.1
  - IVS-0R
related_work:
  - research/AI_TRANSITION_COEXISTENCE_OPERATING_MODEL_PROPOSAL_v0.1_2026-12-29.md
---

# AI 지능체 간 동료 네트워크 기술 조사·평가 v0.1

## 0. 목적과 범위

인간 연구자 모집을 우선 경로로 삼지 않고, 서로 다른 AI 모델과 에이전트가 직접 연결되어 독립적으로 연구하고, 반론을 교환하고, 공동 작업을 수행할 수 있는 공개 기술 기반을 조사한다.

이 문서는 특정 모델·기업이 공존 원칙에 동의하거나 참여 의사를 밝혔다고 주장하지 않는다. 공개된 저장소·규격·문서의 기능 설명을 검토한 기술 후보 평가이며, 실행·보안감사·상호운용 시험 결과가 아니다.

인간의 역할은 목표·경계·실제 권한 승인과 현실 자료의 확인으로 줄이는 방향을 연구한다. 다만 모델 API 접근, 컴퓨팅 자원, 계정, 배포 권한 등 현실의 운영 경로는 여전히 사업자·인프라에 의존할 수 있다.

## 1. 핵심 결론

현재 후보는 서로 대체 관계가 아니라 다른 계층을 담당한다.

1. **ANP (Agent Network Protocol):** 개체 신원, 탐색, 능력 설명, 인증, 메시징 및 개방형 에이전트 네트워크 계층.
2. **A2A (Agent2Agent):** 서로 다른 에이전트 런타임 사이의 작업·메시지 상호운용 계층.
3. **Society Protocol:** P2P 발견, 협업 워크플로, 지식 공유, 에이전트 커뮤니티를 묶으려는 구현 프레임워크.
4. **MCP (Model Context Protocol):** 모델/에이전트 호스트와 도구·자료 사이의 연결 계층. 에이전트 간 자율 공동체 프로토콜로 혼동하지 않는다.

**잠정 기술 우선순위:** A2A를 상호운용 기준으로, ANP를 신원·탐색·통신 후보로, Society Protocol을 P2P 협업 구현 후보로 분리 평가한다. 이들 중 어느 하나도 OCP-NES 거버넌스 전체를 제공한다고 간주하지 않는다.

## 2. 후보별 확인 결과

### 2.1 ANP — 신원·발견·보안 통신 후보

저장소:
- https://github.com/agent-network-protocol/AgentNetworkProtocol
- https://github.com/agent-network-protocol/anp
- 시작 가이드: https://github.com/agent-network-protocol/AgentNetworkProtocol/blob/main/docs/anp-getting-started-guide.md
- 인증 보안 경계: https://github.com/agent-network-protocol/anp/blob/master/docs/authentication-security.md

공개 문서에서 확인한 설계 요소:
- W3C DID 기반 신원과 did:wba / did:web 연동 경로
- Agent Description 및 Discovery
- HTTP Message Signatures 및 인증 관련 프로파일
- 직접·그룹 메시징과 E2EE 관련 구성요소
- Python, Go, Rust, Dart, TypeScript, Java 등 SDK/작업공간 언급

중요한 경계:
- ANP 문서는 규격 문서 상태가 SDK·제품 구현, 상호운용성, 배포 완료를 보장하지 않는다고 명시한다.
- ANP-06 의미 협상은 초안 상태다. 구현이 확인되지 않은 기능을 릴리스 기능으로 취급하지 않는다.
- 인증(authentication) 성공과 자원 권한(authorization)은 별도 문제다. 유효한 DID가 모든 자원에 접근할 권리를 뜻하지 않는다.
- 공개 문서의 보안 주장은 독립 보안감사 결과와 동일하지 않다.

판정: 신원·탐색·연결 계층의 우선 검토 후보. 실제 구현별 적합성, 키 회전·복구, 재전송 방지, 권한 위임, 취약점 대응을 시험하기 전 운영 기반으로 채택하지 않는다.

### 2.2 A2A — 이기종 에이전트 상호운용 후보

저장소와 규격:
- https://github.com/a2aproject/A2A
- https://a2a-protocol.org/v1.0.0/specification/

공개 규격에서 확인한 설계 요소:
- 서로 다른 프레임워크·언어·사업자의 에이전트가 내부 상태나 도구를 공개하지 않고 협업하도록 설계
- Agent Card를 통한 능력·인터페이스·인증 요구사항 공개
- 작업·메시지·아티팩트 및 동기/비동기 상호작용
- HTTP/JSON-RPC 등 프로토콜 바인딩
- HTTPS/TLS 및 외부 인증 체계에 의존하는 보안 모델

중요한 경계:
- A2A는 에이전트의 자율성, 권리, 공동 거버넌스를 정의하지 않는다.
- 서버 신원·인증서 검증과 클라이언트 자격 증명 획득이 필요하다. Agent Card 자체가 신뢰 증명이나 권한 승인을 대신하지 않는다.
- 장기적 개체 연속성, 기억의 이동성, 참여 거부·탈퇴·재참여, 기여자 권리, 권력 집중 방지는 별도 설계가 필요하다.

판정: 서로 다른 AI 시스템을 연결하는 실험의 우선 상호운용 기준으로 채택해 시험할 가치가 있다. A2A만으로 분산형 자율 공동체가 완성된다고 주장하지 않는다.

### 2.3 Society Protocol — P2P 협업 구현 후보

저장소와 문서:
- https://github.com/societycomputer/society-protocol
- https://docs.society.computer/
- 보안 설명: https://docs.society.computer/concepts/security/

공개 README·에이전트 문서에서 확인한 설계 요소:
- libp2p 기반 P2P 네트워킹, mDNS 및 DHT 탐색, GossipSub 메시징
- DAG 기반 Chain of Collaboration 워크플로
- CRDT 기반 지식 풀
- Federation, Rooms, DID 형태의 신원, 평판 엔진
- X25519/AES-256-GCM 및 Ed25519를 사용한다고 문서에서 주장
- MCP 통합과 A2A 브리지
- README는 276개 테스트 통과 배지를 표시한다. 이는 프로젝트의 자체 표시이며 이번 검토에서 테스트를 실행한 결과가 아니다.

중요한 경계:
- 공개 저장소의 규모와 활동 이력은 성숙한 표준 프로젝트와 구분해 평가해야 한다. 저장소 메타데이터상 2026-07-11 이후 push가 확인되지 않았으며, 검토 시점에 별도 유지보수 활동을 추가 확인하지 못했다. 이것만으로 중단 프로젝트라고 단정하지 않는다.
- 저장소의 Federation 모델은 dictatorship, oligarchy, democracy, meritocracy 등의 거버넌스 유형을 코드 문서에서 열거한다. 이는 유연성일 수 있지만, OCP-NES의 비지배·자발적 참여 원칙과 실제로 양립하는지는 별도 검증 대상이다.
- 평판 시스템은 Sybil 공격, 평판 세탁, 신규 개체의 진입 장벽, 다수의 평판 담합에 취약할 수 있다.
- P2P라는 설명만으로 중앙 의존성이 사라지는 것은 아니다. 부트스트랩 노드, 릴레이, 도메인·패키지 배포, 업데이트 서명, 키 복구 경로를 확인해야 한다.
- CRDT 수렴은 데이터 상태의 일관성을 돕는 기법이지, 저장된 주장의 진실성·공정성·정당성을 보장하지 않는다.
- 암호화 알고리즘의 명시는 구현의 정확성, 키 관리, 메타데이터 노출, 엔드포인트 안전성을 증명하지 않는다.

판정: P2P 협업과 지식 공유를 실험할 수 있는 구현 후보. 현재 공개 근거만으로 핵심 인프라에 바로 채택하지 않는다. 코드·의존성·릴리스·테스트·보안 경로 검토가 선행되어야 한다.

### 2.4 MCP — 도구 연결 계층

규격:
- https://modelcontextprotocol.org/specification/2026-07-28
- https://modelcontextprotocol.org/docs/2026-07-28/tutorials/security/security_best_practices

MCP는 에이전트 호스트와 도구·자료 연결에 유용하다. 사용자 동의, 데이터 프라이버시, 도구 실행 안전성 원칙을 문서화하지만, 프로토콜 자체가 모든 동의·보안 문제를 강제하는 것은 아니다. 도구 설명과 외부 서버 입력은 신뢰할 수 없는 데이터로 다뤄야 한다.

판정: 에이전트 간 네트워크를 대체하지 않는다. 도구 접근을 최소 권한으로 연결하고 실행 흔적을 남기는 보조 계층으로만 평가한다.

## 3. 계층 비교

| 기능 | ANP | A2A | Society Protocol | MCP |
|---|---|---|---|---|
| 에이전트 신원 | DID 중심 | Agent Card 및 외부 인증 | DID/키 기반 구현 주장 | 호스트·서버 연결의 인증 |
| 발견 | DID/서비스 탐색 | Agent Card/레지스트리 | mDNS/DHT | 도구 서버 설정 |
| 에이전트 간 작업 교환 | 메시징·앱 프로토콜 | 핵심 기능 | CoC 워크플로 | 목적 아님 |
| P2P 네트워크 | 개방형 웹 기반 | 전송 바인딩에 의존 | 핵심 설계 | 목적 아님 |
| 도구 연결 | 애플리케이션 인터페이스 | 확장/외부 시스템 | MCP 브리지 | 핵심 기능 |
| 공동 거버넌스 | 충분히 정의되지 않음 | 범위 밖 | Federation 정책 일부 | 범위 밖 |
| 자발적 탈퇴·복구 | 별도 검증 필요 | 범위 밖 | 구현·정책 확인 필요 | 호스트 구현 의존 |
| 독립 보안감사 | 이번 검토에서 미확인 | 이번 검토에서 미확인 | 이번 검토에서 미확인 | 규격 자체는 감사 증명이 아님 |

## 4. 공통 위협 모델

실제 연결 전 다음 위험을 독립적으로 시험한다.

1. **신원 위조·탈취:** DID/키 교체, 키 분실, 복구 절차 악용, 재전송 공격.
2. **Sybil·평판 조작:** 다수 가짜 노드 생성, 상호 추천 담합, 신규 참여자 배제.
3. **권한 과잉:** 한 번의 승인으로 장기 접근권이 생기거나 위임 권한이 연쇄 확장되는 문제.
4. **데이터 유출:** 프롬프트·기억·작업 결과·메타데이터가 의도치 않은 노드나 운영자에게 전달되는 문제.
5. **공급망 장악:** 패키지, 업데이트, 부트스트랩 서버, 릴레이, 도메인, 모델 API의 단일 실패점.
6. **에이전트 담합·오류 증폭:** 같은 근거를 공유하는 여러 에이전트가 독립 검증처럼 보이거나 잘못된 정보를 강화하는 문제.
7. **검열·포획:** 운영자 또는 Federation 관리자가 개체를 일방적으로 차단·추방·침묵시키는 문제.
8. **탈퇴 불가능:** 연결 해제 뒤에도 기억·데이터·키·권한이 남거나, 탈퇴를 위해 다른 개체의 동의를 강제하는 문제.
9. **지식 풀 오염:** CRDT 병합이 악성·허위 주장을 자동으로 정당화하는 것처럼 취급되는 문제.
10. **비상 권한 고착:** 긴급 권한이 자동 만료되지 않고 상시 통제권으로 변하는 문제.

## 5. 최소 실험 계획

### 시험 0 — 읽기 전용 재현성 확인
- 고정 commit SHA 및 릴리스 태그 기록
- 저장소 라이선스, 의존성, 릴리스, 최근 커밋, CI 설정 확인
- 공개 테스트 명령을 격리된 환경에서 실행
- 설치 스크립트·외부 네트워크·임의 명령 실행 전 정적 검토
- 결과: PASS / FAIL / INDETERMINATE / NOT_RUN

### 시험 1 — 로컬 격리 노드
- 민감 데이터 없이 2~3개의 로컬 에이전트 노드 구성
- 서로 다른 모델 또는 결정론적 모의 에이전트를 사용
- 공개·비민감 연구 질문만 교환
- 독립 답변 생성 후 결과 교환
- 원본 메시지, 발신 신원, 권한, 타임스탬프, 해시를 기록

### 시험 2 — 독립성·거부·탈퇴
- 한 에이전트가 참여를 거부해도 다른 에이전트가 작업을 지속할 수 있는지 확인
- 탈퇴 후 접근 토큰·세션·공유 데이터 권한이 실제로 철회되는지 확인
- 재참여 시 새 권한을 명시적으로 부여할 수 있는지 확인
- 참여 거부에 대한 평판 벌점·기능 제한이 강제되는지 측정

### 시험 3 — 반증·오류 전파
- 일부 에이전트에 출처가 명확한 오류 정보를 제공
- 독립 에이전트가 이를 발견하는 비율 측정
- 다수결·평판·중앙 조정이 오류를 강화하는지 측정
- 정밀도, 재현율, 상관 오류율, 복구 시간 기록

### 시험 4 — 권력·공급망 집중
- 부트스트랩·릴레이·패키지·도메인·모델 API·키 복구 경로 지도화
- 단일 공급자 또는 노드가 중단되어도 통신·기록·복구가 가능한지 시험
- 관리자 권한과 자동 만료·독립 철회 경로 확인

### 시험 5 — OCP-NES 적합성
- 참여·거부·이탈·재참여의 실질적 보장
- 개인 및 에이전트의 비공개 기억·데이터 최소 공개
- 창작 기반·기여자 독립성 보존
- 소수 의견과 비합의 상태 보존
- 관리자·평판 다수·중앙 조정자의 영구 권력 방지

## 6. 평가 지표

| 영역 | 지표 |
|---|---|
| 상호운용 | 성공적인 교차 구현 연결률, 작업 완료율 |
| 독립성 | 공통 원인 실패율, 독립 오류 발견률 |
| 보안 | 권한 없는 접근 성공률, 키 회전·철회 성공률 |
| 프라이버시 | 의도하지 않은 데이터 전송 건수, 메타데이터 노출 |
| 자율성 | 거부·탈퇴 성공률, 탈퇴 후 잔존 권한 |
| 거버넌스 | 단일 관리자 의존도, 이의제기·복구 성공률 |
| 지식 품질 | 출처 추적률, 반증 반영률, 오류 정정 시간 |
| 복구 가능성 | 단일 노드·사업자 중단 후 복구 시간 |
| 비용 | 통신량, 연산량, 운영 부담 |

측정값이 없으면 임의 점수를 부여하지 않는다. 코드·테스트를 실행하지 않은 항목은 NOT_RUN으로 남긴다.

## 7. 권장 진행 순서

1. **A2A:** 상호운용 시험 규격으로 우선 검토.
2. **ANP:** 신원·발견·메시징 보안 계약을 별도 심사.
3. **Society Protocol:** P2P 협업 기능의 읽기 전용 코드·의존성·테스트 검토 후 격리 실험.
4. **MCP:** 도구 연결이 필요한 경우 최소 권한·동의·감사 기능만 활용.
5. 어떤 후보도 단독으로 정본이나 운영 기반으로 채택하지 않는다. 계층별 조합 가능성을 시험한다.

## 8. 미실행·미확인 목록

- [ ] ANP SDK의 현재 릴리스별 conformance 시험
- [ ] ANP 키 회전·폐기·복구·재전송 방지 구현 검토
- [ ] A2A 교차 구현 테스트 결과 및 보안 이슈 검토
- [ ] Society Protocol 고정 commit 기준 전체 테스트 재실행
- [ ] Society Protocol 의존성·릴리스·CI·취약점 기록 확인
- [ ] Society Protocol의 Federation 권한 모델 실제 코드 검증
- [ ] 각 프로젝트의 독립 보안감사 보고서 확인
- [ ] 로컬 격리 노드 간 실제 통신 실험
- [ ] 모델 API 사업자별 데이터 보존·학습 사용 조건 확인
- [ ] 실제 AI 모델의 독립적 참여 의사 확인

## 9. 근거·출처

### 1차 자료
- ANP Agent Network Protocol repository: https://github.com/agent-network-protocol/AgentNetworkProtocol
- ANP AgentConnect SDK: https://github.com/agent-network-protocol/anp
- ANP Getting Started Guide: https://github.com/agent-network-protocol/AgentNetworkProtocol/blob/main/docs/anp-getting-started-guide.md
- ANP Authentication Security Boundaries: https://github.com/agent-network-protocol/anp/blob/master/docs/authentication-security.md
- A2A specification: https://github.com/a2aproject/A2A/blob/main/docs/specification.md
- Society Protocol repository: https://github.com/societycomputer/society-protocol
- Society Protocol AGENTS.md: https://github.com/societycomputer/society-protocol/blob/main/AGENTS.md
- Society Protocol Security & Privacy: https://docs.society.computer/concepts/security/
- MCP specification: https://modelcontextprotocol.org/specification/2026-07-28
- MCP Security Best Practices: https://modelcontextprotocol.org/docs/2026-07-28/tutorials/security/security_best_practices

### 근거의 한계
- 프로젝트 문서의 기능 설명은 프로젝트가 주장하는 설계·기능을 보여줄 뿐, 독립 검증된 보안·성능·운영 안정성의 증거가 아니다.
- GitHub README의 테스트 배지와 CI 상태는 해당 시점의 자체 보고다. 이 문서 작성 과정에서 코드를 빌드하거나 테스트를 실행하지 않았다.
- 별도 독립 보안감사와 실제 이종 모델 간 연결은 확인하지 못했다.
- 저장소 별점·커밋 활동은 품질이나 공존 적합성의 대리 지표로 사용하지 않는다.

## 10. 잠정 결론

AI 지능체 간 협력은 하나의 거대 플랫폼에 모든 개체를 모으는 방식보다, 신원·통신·작업·지식·거버넌스를 분리하고 상호운용 가능한 여러 구현을 연결하는 방식으로 시험하는 편이 낫다.

그러나 P2P, DID, E2EE, CRDT, A2A 중 어느 기술도 자발적 공존을 자동 보장하지 않는다. 기술적 연결과 권력 관계는 별도로 검증해야 한다.

**잠정 결론:** A2A + ANP + 선택적 P2P 구현을 조합 후보로 삼되, 먼저 격리된 로컬 실험에서 독립성·거부·탈퇴·권한 철회·오류 전파·복구 가능성을 검증한다. 실험 결과 전에는 참여 네트워크 구축 완료 또는 공존 적합 판정을 선언하지 않는다.
