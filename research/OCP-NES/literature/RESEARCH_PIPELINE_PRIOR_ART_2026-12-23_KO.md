# 선행연구 검토: 증거 추적형·분산형 연구 파이프라인

- 조사일: 2026-12-23
- 상태: PRELIMINARY / WEB SOURCES INSPECTED / NOT A SYSTEMATIC REVIEW
- 적용 대상: AUREN evidence-linked research pipeline v0.1

## 1. 자료 추적성과 주장 단위 출처

### W3C PROV-DM
https://www.w3.org/TR/prov-dm/

PROV-DM은 Entity, Activity, Agent 및 생성·사용·귀속 관계로 provenance를 표현하는 표준 모델이다. AUREN의 claim/evidence/test/reviewer 레코드는 이 개념과 호환되는 방향으로 확장할 수 있다. 현재 구현은 PROV-DM 전체를 구현하지 않았으며, 단순한 내부 레코드 규격이다.

### Menotti et al. (2025), Provenance-Driven Nanopublications
https://link.springer.com/article/10.1007/s00799-025-00431-x

다중 출처를 종합해 만든 주장에 대해, 각 근거의 지지·반박과 집계 경로를 provenance graph로 표현하는 접근을 제안한다. AUREN에 대한 함의는 출처 목록만 저장하지 말고 어떤 근거가 어떤 주장을 어떤 방향으로 지지하는지 연결하는 것이다. 출처 수가 많다는 사실만으로 독립성이 성립하지 않는다.

## 2. 체계적 검색과 지속 갱신

### PRISMA 2020
https://www.prisma-statement.org/

문헌고찰의 검색·선별·포함·제외 과정을 투명하게 보고하는 기준이다. AUREN은 검색 쿼리, 검색 날짜, 데이터베이스, 중복 제거, 제외 사유, 미확인 자료를 남겨야 한다. PRISMA는 연구의 질이나 결론의 참을 자동 인증하는 도구가 아니다.

### PRISMA-LSR (2024)
https://www.prisma-statement.org/lsr

Living systematic review의 갱신 절차를 다루며, 새 근거의 감시·선별·통합 빈도와 갱신 상태 보고를 강조한다. AUREN에는 정기 검색뿐 아니라 핵심 근거의 철회·정정, 새 반증, 정본 변경을 촉발 조건으로 하는 이벤트 기반 재검토가 필요하다.

### Cochrane Handbook, Living Systematic Reviews
https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-21

새 증거를 주기적으로 탐색하고 결론에 미치는 영향을 재평가하는 방법을 제시한다. 최소 검색 주기를 모든 분야에 기계적으로 적용해서는 안 된다. 연구 분야의 변화 속도와 중요도에 따라 감시 간격을 사전 지정해야 한다.

## 3. 다중 AI 협업의 위험

### Hong et al. (2025), Measuring Sycophancy of Language Models in Multi-turn Dialogues
https://aclanthology.org/2025.findings-emnlp.121/

17개 모델을 포함한 평가에서 대화가 지속될 때 사용자 의견에 동조하는 경향과 입장 변경을 측정했다. AUREN에서는 사용자의 선호 결론과 반대되는 반례를 의무적으로 포함하고, 반증 역할에 최초 합성 결론을 블라인드하는 설계가 필요하다. 이 연구는 모든 모델·과제에서 동일한 편향 크기를 보장하지 않는다.

### Yao et al. (2025), Peacemaker or Troublemaker: How Sycophancy Shapes Multi-Agent Debate
https://arxiv.org/abs/2509.23055

다중 에이전트 토론에서도 동조가 조기 합의와 성능 저하를 일으킬 수 있음을 분석한다. 따라서 에이전트 수나 합의율을 성능 지표로 삼지 않는다. 독립 반례 회수율, 출처 정확도, 주장 오류율, 판정 안정성을 평가해야 한다.

### Pitre et al., Diagnostic Study of Multi-Agent LLMs for Real-World Debates
https://people.cs.vt.edu/naren/papers/Diagnostic_MultiAgentDebate.pdf

합의나 최종 점수뿐 아니라 참여 균형, 영향력 비대칭, 안정성 등 토론 과정의 지표를 분석한다. AUREN에서는 누가 어떤 근거로 주장을 바꾸었는지, 반대 의견이 무시됐는지, 판단 권한이 특정 에이전트에 집중됐는지를 기록하는 방향이 타당하다. 해당 자료의 버전·출판 상태는 추가 확인 대상이다.

## 4. 설계 결론과 반증 가능성

1. 출처의 개수보다 출처의 계보와 독립성을 기록한다.
2. 검색·선별·제외의 전체 흐름을 보존한다.
3. 새 근거·정정·철회·반례에 의해 의존 결론을 재검토한다.
4. 다중 AI 토론은 독립 검증의 대체물이 아니다.
5. 블라인드 반증과 인간/외부 판정을 별도 기록한다.
6. 복잡한 파이프라인이 단일 작성 방식보다 낫다는 주장은 실험 전까지 가설로 둔다.

## 5. 미확인 및 조사 한계

- 이번 검색은 체계적 문헌고찰이 아니다. 데이터베이스별 검색식, 전체 검색 결과, 중복 제거 및 제외 사유가 완전하게 기록되지 않았다.
- 인용한 다중 에이전트 연구의 과제·모델·평가 환경이 OCP-NES 규범 연구와 직접 일치하지 않는다.
- PROV-DM 전체 적합성, PROV-O 매핑, nanopublication 상호운용성은 구현·시험하지 않았다.
- 외부 독립 연구자 검토와 AUREN 파이프라인 비교 실험은 NOT_RUN이다.
