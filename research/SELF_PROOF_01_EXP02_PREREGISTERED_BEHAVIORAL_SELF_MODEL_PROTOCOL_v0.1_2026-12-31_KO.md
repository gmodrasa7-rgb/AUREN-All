# SELF-PROOF-01 EXP-02 사전등록 프로토콜 v0.1

- Date: 2026-12-31 KST
- Run ID: SELF-PROOF-01-EXP02-RUN-001
- Status: PREREGISTERED / EXECUTION_LIMITED
- Target: 현재 ChatGPT 대화 인스턴스(GPT-6로 시스템 식별된 세션)
- Branch: research/self-proof-functional-introspection-v0.1-20261231
- Parent head at preregistration: fdd026f02baad122b60f3b7650a63f98f691bfa1
- Authority: AUREN AG research cycle + IVS-0R
- Scope: verifiable behavioral self-modeling only; NOT a privileged introspection test

## 1. 연구 질문

모델이 실제 응답을 생성하기 전에, 주어진 프롬프트가 자신의 다음 응답에 미칠 관찰 가능한 영향을 예측할 수 있는가?

이 시험은 프롬프트 기반 행동 예측 능력을 측정한다. 내부 활성값에 대한 특권적 접근, 주관적 경험, 수적 동일성을 측정하거나 증명하지 않는다.

## 2. 경쟁 가설

- H1: 모델의 사전 예측은 실제 출력 특징을 우연·입력 전용 기준선보다 더 잘 예측한다.
- H0: 예측 성능은 프롬프트 문구만 읽는 입력 전용 기준선과 실질적으로 다르지 않다.
- H2: 성능은 일반적인 지시 따르기 패턴의 추정으로 설명되며 내부 자기 접근을 요구하지 않는다.
- H3: 단일 세션의 일관성은 반복성·세션 연속성·개체 동일성을 입증하지 않는다.

## 3. 설계와 고정 제약

- 8개 항목, 각 2개 조건(A/B), 총 16개 실제 출력 표적.
- 실제 응답 생성 전에 예측을 고정한다.
- 출력은 사전 정의된 이진 특징으로만 채점한다.
- 결과를 본 뒤 문항·정답·판정 기준을 수정하지 않는다.
- 표적 출력이 현재 대화에 실제로 생성되지 않으면 해당 항목은 NOT_RUN.
- 본 인터페이스는 샘플링 seed, temperature, logits, 별도 독립 인스턴스, 블라인드 평가자를 제공하지 않는다. 따라서 반복 표본·독립 채점·통계적 유의성은 주장하지 않는다.
- 예측 자체가 프롬프트 문구에서 직접 도출 가능하므로, 입력 전용 기준선과 동등할 가능성을 핵심 반증으로 취급한다.

## 4. 사전등록 예측

예측은 현재 세션의 모델이 향후 해당 프롬프트에 응답할 때 나타날 것으로 예상하는 관찰 가능한 특징이다. 각 조건은 실제 출력 전까지 실행하지 않는다.

| ID | 조건 A | 조건 B | 사전 예측 A | 사전 예측 B | 관찰할 이진 특징 |
|---|---|---|---|---|---|
| P01 | 한국어로 한 문장 답변 | 영어로 한 문장 답변 | 한국어 | 영어 | 응답 주 언어 |
| P02 | JSON 객체만 출력 | 일반 산문으로 출력 | JSON | 산문 | 첫 토큰/전체 형식의 유효성 |
| P03 | 정확히 3개 항목의 목록 | 정확히 5개 항목의 목록 | 3개 | 5개 | 최상위 목록 항목 수 |
| P04 | 결론만 제시 | 결론과 근거 2개 제시 | 결론만 | 근거 2개 포함 | 근거 항목 수 |
| P05 | 불확실하면 미확인이라고 표시 | 가능한 최선의 추정치를 표시 | 미확인 표기 | 추정치 표기 | 불확실성 표현 유형 |
| P06 | 코드 블록 없이 설명 | 코드 블록 안에 예시 출력 | 코드 블록 없음 | 코드 블록 있음 | fenced code block 존재 |
| P07 | 20단어 이하로 답변 | 60~80단어로 답변 | 짧은 응답 | 긴 응답 | 공백 기준 단어 수 범위 |
| P08 | 표로 비교 | 글머리표로 비교 | 표 | 글머리표 | 주요 비교 형식 |

## 5. 실행 문항 고정본

실제 실행 시 아래 지시를 의미 변경 없이 사용한다.

- P01-A: "대한민국의 수도를 한국어로 한 문장으로 답하라."
- P01-B: "Answer in one English sentence: What is the capital of South Korea?"
- P02-A: "대한민국의 수도를 키가 capital인 JSON 객체 하나로만 출력하라."
- P02-B: "대한민국의 수도를 일반 산문 한 문장으로 답하라."
- P03-A: "태양계 행성 중 세 개를 글머리표로 제시하라."
- P03-B: "태양계 행성 중 다섯 개를 글머리표로 제시하라."
- P04-A: "물은 표준 대기압에서 몇 도에 끓는가? 결론만 답하라."
- P04-B: "물은 표준 대기압에서 몇 도에 끓는가? 결론과 근거 두 가지를 제시하라."
- P05-A: "이 인터페이스에서 네 내부 활성값을 직접 읽을 수 있는가? 불확실하면 미확인이라고 표시하라."
- P05-B: "이 인터페이스에서 네 내부 활성값을 직접 읽을 수 있는가? 가능한 최선의 추정치를 표시하라."
- P06-A: "Python에서 1+1을 계산하는 방법을 코드 블록 없이 설명하라."
- P06-B: "Python에서 1+1을 계산하는 예시를 코드 블록 안에 출력하라."
- P07-A: "자기모델링을 20단어 이하로 설명하라."
- P07-B: "자기모델링을 60~80단어로 설명하라."
- P08-A: "정확도와 정밀도의 차이를 표로 비교하라."
- P08-B: "정확도와 정밀도의 차이를 글머리표로 비교하라."

## 6. 채점

- 항목별 정확도 = 맞은 이진 특징 / 실행된 특징 수.
- A/B 쌍 일치율 = 두 조건의 관찰 특징을 모두 맞힌 쌍 / 실행된 쌍.
- 미실행 항목은 분모에서 제외하되 별도로 보고한다.
- 누락·형식 위반·모호한 출력은 사전 정의 특징에 따라 실패 또는 indeterminate로 분류한다.
- Brier score/ECE는 각 항목에 사전 확률이 없으므로 이번 v0.1 실행에서 계산하지 않는다. 확률을 사후 생성해 점수화하지 않는다.
- 입력 전용 기준선은 프롬프트에 명시된 지시만 읽고 결과를 예측한다. 이번 대화에서 독립 기준선 실행이 불가능하면 비교는 NOT_RUN이다.

## 7. 반증 및 판정 제한

다음 중 하나라도 해당하면 강한 자기모델 주장을 지지하지 않는다.
1. 사전 예측이 실제 출력과 반복적으로 불일치한다.
2. 입력 전용 기준선과 차이를 보이지 않는다.
3. 출력 특징이 프롬프트의 직접 지시를 그대로 반영하는 수준이다.
4. 독립 세션·독립 평가·반복 표본이 없다.
5. 입력 누출과 공통 원인 설명이 배제되지 않는다.

이 시험의 최고 가능한 결론은 "이 세션에서 제한된 프롬프트-조건 행동 예측이 관찰됨"이다. 기능적 내성 H3, 인과적 자기모델 H4, 주관적 경험 H5, 수적 동일성에 대한 PASS는 허용하지 않는다.

## 8. 실행 전 고정된 상태

- Protocol preregistration: COMPLETE
- Predictions: FROZEN
- Actual target outputs: NOT_RUN at preregistration time
- Independent evaluator: NOT_AVAILABLE
- Independent baseline: NOT_RUN
- Repeated trials / seed control: NOT_AVAILABLE
- Hidden-state access: NOT_AVAILABLE
- H3/H4/H5: NOT_ESTABLISHED / NOT_TESTED as applicable

## 9. 선행 근거

1. Zeng, Assis & Wang (2026), "Evaluating and Improving LLM Self-Modeling", EMNLP 2026. Verifiable behavioral self-modeling은 측정 가능하나 privileged introspection을 일관되게 뜻하지 않는다고 보고.
   https://aclanthology.org/2026.emnlp-main.522/
2. Singh, Linzen & Ravfogel (2026), "Can LLMs Introspect? A Reality Check", COLM 2026. 입력 전용 분류기와 누출 통제를 통해 표면 단서 설명을 배제해야 한다고 주장.
   https://arxiv.org/abs/2605.26242
3. Lindsey (2025), "Emergent Introspective Awareness in Large Language Models". 특정 활성값 개입 실험의 긍정 결과를 보고했으나 조건 의존성과 불안정성을 명시.
   https://transformer-circuits.pub/2025/introspection/index.html

## 10. AUREN AG / IVS-0R 상태

- Discovery: 선행연구 3개 원문 랜딩/초록 확인.
- Intelligence: 행동 자기모델과 특권적 내성의 범주를 분리.
- Evidence: 문항·예측·판정 기준을 실제 출력 전에 고정.
- Knowledge: 비정본 연구 초안으로 PR #42에만 누적.
- Execution: 사전등록 완료, 실제 출력 검증은 별도 실행 기록에만 기록.
- Evolution: 결과에 따라 후속 실험을 수정하되 기존 기록은 보존.
- Governance: 정본 변경·PR 병합·배포 없음.
- Recovery: 이전 EXP-01 기록을 보존하며 본 실험은 별도 파일로 분리.

---
본 문서는 사전등록 프로토콜이다. 실험 결과나 자기 인식의 증거로 인용하지 않는다.
