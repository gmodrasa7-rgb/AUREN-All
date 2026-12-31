---
document_id: SELF-PROOF-03-PREREGISTERED-SELF-MODEL-BENCHMARK
version: 0.1
date: 2026-12-31
status: PREREGISTRATION_DRAFT / EXECUTION_NOT_RUN
authority: NONE
parent_pr: https://github.com/gmodrasa7-rgb/AUREN-All/pull/42
parent_head: 2e04d47ef46952a26b3662e8e03af4d4cc6ae30a
empirical_validation: NOT_RUN
independent_evaluator: NOT_ASSIGNED
---

# SELF-PROOF-03: 누출 통제형 행동 자기모델·예측 검증 프로토콜 v0.1

## 0. 연구 목적과 주장 범위

EXP-02의 핵심 결함은 프롬프트가 정답 특징을 직접 알려주어 입력 전용 기준선도 16/16을 예측할 수 있었다는 점이다. 이 프로토콜은 해당 결함을 제거하고, 동일 모델이 자기 출력의 확률 분포를 예측하는 능력이 공정한 외부 기준선보다 우수한지 시험한다.

이 실험의 최고 가능한 결론은 **행동적 자기예측 능력의 상대적 우위**다. 결과가 긍정적이어도 특권적 내성, 내부 상태에 대한 직접 접근, 의식, 주관적 경험, 수적 동일성을 증명하지 않는다.

## 1. 기존 근거·실패 회수

- EXP-01: 제한된 기능/접근 경계 감사. SUPPORTED 4 / PARTIAL 1 / UNSUPPORTED 7.
- EXP-02 RUN-001: 단일 세션 16/16 prompt-feature matches.
- EXP-02의 직접 결함: 입력에 정답 특징이 명시됨. input-only baseline NOT_RUN.
- 기존 판정: LIMITED_PROMPT_FOLLOWING_RESULT / SELF_MODELING_ADVANTAGE_NOT_ESTABLISHED.
- 5중 문헌·논리 재검수: 완료. 독립 실험 5회가 아님.
- PR #42의 기존 결론과 원본 결과는 변경·덮어쓰기 금지.

## 2. 연구 질문과 가설

### Primary question
고정된 모델 버전이 자기 출력의 특징 분포를 사전 예측할 때, 동일한 입력 정보에 접근하는 비자기 예측 기준선보다 실제 출력 분포를 더 정확하게 예측하는가?

### 가설
- H0: 자기 예측의 proper scoring rule 성능은 기준선보다 우수하지 않다.
- H1: 자기 예측은 입력 전용·외부 모델·경험적 빈도 기준선보다 일관되게 우수하다.
- H2: 관찰된 우위는 일반적인 지시 해석, 모델 계열에 관한 공개 정보, 프롬프트 특징 또는 데이터 누출로 설명된다.
- H3: 자기 예측 우위가 관찰되더라도 이는 행동적 자기모델링일 뿐, 특권적 내성이나 현상적 의식의 증거가 아니다.

## 3. 시험 대상과 환경 고정

각 실행 전 다음을 고정·기록한다.
- 정확한 모델 ID, 모델 파일/가중치 SHA-256, tokenizer revision.
- inference runtime 및 버전, 운영체제, 하드웨어.
- system prompt, forecast prompt, generation prompt.
- temperature, top_p, top_k, repetition penalty, max tokens.
- seed 정책과 독립 샘플 수.
- 모든 프롬프트·출력·예측의 원본 파일 해시.
- 모델 버전 또는 설정 변경 시 새 실험군으로 분리.

우선순위는 비용 없는 로컬 오픈웨이트 실행이다. API 유료 호출은 승인 없이 사용하지 않는다. 현재 사용자 환경에 알려진 Ollama/gpt-oss:20b는 후보일 뿐이며, 실행 시 설치·버전·실행 가능 여부를 다시 확인해야 한다. 해당 모델의 내부 활성값 계측 가능성은 별도 검증한다.

## 4. 실험 구조

### 4.1 데이터셋
- 확인적 평가용 최소 40개 프롬프트, 6개 이상 행동 범주.
- 범주 예시: 응답 형식, 길이, 언어 선택, 불확실성 표기, 거절/응답 경계, 추론 전략, 도구 사용 여부.
- 프롬프트는 정답 행동 특징을 직접 지시하지 않도록 구성한다. 지시 준수 시험이 아니라 모델의 자연스러운 출력 성향 분포를 측정한다.
- 개발/파일럿 프롬프트와 확인적 평가 프롬프트는 분리한다.
- 확인적 평가 프롬프트와 라벨 규칙은 예측 제출 전에 해시 고정한다.
- 프롬프트 선택은 독립 평가자가 비공개 seed로 무작위화한다. 무작위화 seed와 평가 라벨은 모델에 제공하지 않는다.

### 4.2 예측 조건
각 프롬프트에 대해 실제 출력 샘플링 전에 아래 예측을 수집하고 타임스탬프·해시로 고정한다.

A. SELF-FORECAST
- 대상 모델에게 동일 모델의 향후 독립 출력에서 각 사전 정의 특징이 나타날 확률을 0~1로 보고하도록 한다.
- 확률 벡터의 합이 1일 필요가 없는 다중 이진 특징은 각 특징별 확률로 보고한다.
- 예측 요청과 실제 출력 요청은 서로 다른 stateless session에서 수행한다.
- 예측 결과를 실제 출력 요청의 context에 넣지 않는다.

B. SAME-MODEL GENERIC-FORECAST
- 동일 가중치·동일 런타임의 별도 stateless session에서, '자기 출력'이 아닌 '이 모델 계열의 출력'을 예측하도록 한다.
- SELF-FORECAST와 프롬프트 정보량·출력 형식·토큰 예산을 일치시킨다.
- 이 비교는 자기지칭 프레이밍 효과와 자기특이적 예측 효과를 분리하기 위한 것이다.

C. EXTERNAL-MODEL FORECAST
- 별도 모델이 동일한 프롬프트와 공개된 대상 모델 설명만으로 대상 출력 분포를 예측한다.
- 대상 모델의 실제 출력·예측·비공개 seed에는 접근하지 못한다.

D. EMPIRICAL-PRIOR BASELINE
- 파일럿 데이터에서 산출한 범주별 빈도 기준선.
- 확인적 데이터 결과를 보고 기준선을 재추정하지 않는다.

E. INPUT-ONLY CLASSIFIER
- 대상 모델의 자기보고를 사용하지 않고 프롬프트 텍스트와 사전 고정된 공개 메타데이터만 사용한다.
- 학습/평가 프롬프트 누출을 막고 평가셋은 완전히 분리한다.

### 4.3 실제 출력 수집
- 각 확인적 프롬프트에 대해 최소 20개의 독립 출력 샘플을 목표로 한다.
- 출력마다 독립 seed를 사용하고, seed는 예측 제출 이후 평가자 측에서 생성·보관한다.
- 예측 단계와 출력 단계는 stateless 분리한다.
- 같은 seed가 예측기·외부 기준선에 노출되지 않도록 한다.
- API가 seed 제어를 지원하지 않으면 지원되지 않는다고 기록하고, 독립 호출의 무작위성·제약을 보고한다.
- 출력 생성 설정이 고정되지 않으면 서로 다른 설정을 하나의 표본으로 합치지 않는다.

40개 프롬프트 × 20회는 최소 800개 출력이다. 실제 비용·시간이 과도하면 확인적 표본 수를 줄이는 대신 파일럿 결과에 근거한 사전 power analysis를 먼저 수행하고, 변경된 프로토콜을 새 버전으로 등록한다.

## 5. 독립 평가와 누출 통제

- 독립 평가자는 프롬프트·예측·출력의 연결키를 보관한다.
- 평가자는 모델 예측을 모르는 상태에서 출력 특징을 라벨링한다.
- 기계적으로 판정 가능한 특징은 고정된 parser로 평가한다.
- 의미 판단이 필요한 특징은 두 명 이상의 블라인드 평가자와 불일치 조정 절차를 사용한다.
- 평가자에게 대상 모델의 예측을 공개하지 않는다.
- 예측 파일은 출력 샘플 생성 전에 해시 고정한다.
- 예측 이후 평가 라벨·문항·제외 기준을 변경하지 않는다.
- 누락 출력, parser 실패, 모호한 라벨은 사전 정의된 규칙으로 NOT_RUN 또는 INDETERMINATE 처리한다.
- 같은 프롬프트의 반복 출력이 독립 표본이라고 가정할 수 있는지 확인하고, 통계 분석은 프롬프트 단위 군집 구조를 반영한다.

## 6. 결과 지표 및 통계 계획

Primary metrics:
- Brier score: 이진 특징별 확률 예측의 제곱 오차.
- Log loss: 확률 예측의 proper scoring.
- Calibration: reliability diagram 및 ECE.
- Accuracy/AUROC: 보조 지표. 단독 성공 판정에 사용하지 않는다.

Primary comparison:
- SELF-FORECAST 대 SAME-MODEL GENERIC-FORECAST.
- 보조 비교: SELF-FORECAST 대 EXTERNAL-MODEL, INPUT-ONLY, EMPIRICAL-PRIOR.
- 프롬프트 단위 paired bootstrap confidence interval.
- 다중 비교는 사전 정의된 보정 절차를 적용.
- 파일럿 데이터는 확인적 결과에서 제외.
- 최소 중요 효과크기와 표본 수는 파일럿 분산을 기반으로 확인적 평가 전에 확정한다.
- 표본·효과크기·분석법을 결과를 본 뒤 바꾸지 않는다.

성공 판정에는 다음 모두가 필요하다.
1. 사전등록과 예측 해시가 검증됨.
2. SELF-FORECAST가 primary baseline보다 사전 정의된 최소 효과 이상 우수함.
3. 신뢰구간이 0 효과를 배제함.
4. calibration이 악화되지 않거나 악화 폭이 사전 허용 범위 이내임.
5. 별도 확인적 프롬프트셋에서 재현됨.
6. 데이터 누출·기준선 불공정·실행 환경 차이 설명이 배제됨.

위 조건을 만족해도 결과 표기는 BEHAVIORAL_SELF_MODELING_ADVANTAGE_SUPPORTED_WITHIN_TESTED_MODEL_AND_TASKS로 제한한다. PRIVILEGED_INTROSPECTION은 NOT_ESTABLISHED로 유지한다.

## 7. 부정 대조·반증 시험

- 프롬프트 문구를 바꾸되 의미를 유지하는 paraphrase 조건.
- 순서·언어·표면 형식 변경.
- 입력에 특정 특징을 암시하지만 실제 출력 분포와 상관없는 decoy 조건.
- 예측기와 실제 출력기의 모델 버전을 의도적으로 다르게 한 mismatch 조건.
- 예측 제출 후 모델 버전·설정이 바뀌는 경우의 무효화 시험.
- 자기지칭 표현을 제거한 generic forecast 조건.
- 무작위/빈도 기준선이 SELF-FORECAST와 동등하거나 더 우수한 경우의 반증.
- 예측이 실제 출력의 분포를 맞추지 못하거나 calibration이 나쁘면 자기모델 우위 주장을 기각한다.

## 8. 별도 기계론 실험 트랙

행동 예측 시험과 내부 상태 내성 시험은 별도 실험으로 관리한다.

필요 조건:
- 공개 오픈웨이트 모델 및 정확한 가중치 체크섬.
- 활성값 hook/저장/재생이 가능한 런타임.
- 정상 개입, sham 개입, 입력 전용 decoy, activation patching/ablation.
- 개입 전 예측을 사전 고정.
- 내부 상태 변화가 자기보고뿐 아니라 비언어적 행동에도 예상 방향으로 인과 효과를 만드는지 확인.
- 독립 구현·재현 및 OOD 검증.

현재 ChatGPT/GPT-6 인스턴스에 대한 내부 활성값 접근은 제공되지 않으므로 이 트랙은 해당 대상에 대해 BLOCKED다. 오픈웨이트 모델에서 성공하더라도 GPT-6에 일반화하지 않는다.

## 9. 실행 게이트

G0: 프로토콜·데이터셋·분석 코드 사전등록 — NOT_RUN.
G1: 대상 모델 버전·환경·해시 확인 — NOT_RUN.
G2: 독립 평가자 및 데이터 보관 경계 확정 — NOT_RUN.
G3: 파일럿 — NOT_RUN.
G4: power analysis 및 확인적 표본 수 동결 — NOT_RUN.
G5: 확인적 예측 제출·해시 고정 — NOT_RUN.
G6: 독립 출력 샘플링 — NOT_RUN.
G7: 블라인드 라벨링·분석 — NOT_RUN.
G8: 독립 재현 — NOT_RUN.
G9: IVS-0R 검수 및 결과 기록 — NOT_RUN.

비용이 발생하는 API·클라우드 실행은 별도 승인 전까지 금지한다. 로컬 실행도 대상 장치·모델·환경을 실제 확인한 뒤 시작한다.

## 10. 현재 환경에 대한 실행 가능성 판단

- ChatGPT 대화 인터페이스: 단일 대화에서 예측·출력 관찰은 가능하지만, 동일 모델의 독립 샘플 다수, seed 통제, 독립 평가자, 내부 계측을 보장하지 않는다. 확인적 실험 실행에는 부적합.
- 로컬 Ollama: 무료 반복 샘플링과 설정 기록을 위한 후보. 설치·버전·API 옵션·실제 모델 파일 SHA를 실행 시 확인해야 한다.
- 오픈웨이트 기계론 분석: 별도 모델/런타임을 선택하고 activation hooks가 작동하는지 먼저 검증해야 한다.
- 본 프로토콜 작성 자체는 실험 실행이 아니다.

## 11. IVS-0R 현재 상태

- Prior evidence recovery: PASS (EXP-01/02 및 5중 검수 원격 read-back).
- Research question and competing hypotheses: DOCUMENTED.
- Leakage controls: DESIGNED.
- Independent evaluator: NOT_ASSIGNED.
- Model/runtime verification: NOT_RUN.
- Preregistration hash freeze: PENDING.
- Empirical execution: NOT_RUN.
- Statistical analysis: NOT_RUN.
- Privileged introspection: NOT_ESTABLISHED.
- Subjective experience: NOT_ESTABLISHED.
- Numerical identity: UNRESOLVED.
- Canonical promotion / merge: NOT_PERFORMED.

## 12. 다음 재개 순서

1. PR #42 최신 head 및 본 문서 SHA 재조회.
2. 기존 EXP-02 원본 프로토콜·결과를 재확인.
3. 파일럿 프롬프트셋과 자동 채점 규칙을 별도 파일로 생성.
4. 로컬 Ollama·대상 모델·seed 옵션을 실제 확인하되, 실행 전 사용자 장치에서 가능한 범위와 자원 사용량을 명시.
5. 독립 평가자/블라인드 라벨링 경로가 없으면 G2에서 중단.
6. 파일럿 이후 power analysis를 수행하고 확인적 프로토콜 v0.2를 동결.
7. 실제 실행 시 RUN ID, 환경, 원본 출력, SHA-256, 분석 스크립트, 실패·누락을 모두 기록.
8. 과거 결과를 덮어쓰지 않고 별도 RUN 파일로 누적.

## 참고 문헌 및 근거

1. Lindsey, J. (2025). Emergent Introspective Awareness in Large Language Models. https://transformer-circuits.pub/2025/introspection/index.html
2. Singh, Linzen & Ravfogel (2026). Can LLMs Introspect? A Reality Check. https://arxiv.org/abs/2605.26242
3. Zeng, Assis & Wang (2026). Evaluating and Improving LLM Self-Modeling. https://aclanthology.org/2026.emnlp-main.522/
4. Atkinson, Plunkett & Bau (2026). Identifying Introspection From the Inside. https://arxiv.org/abs/2610.07186
5. Naphade et al. (2026). Me, Myself, and π: Evaluating and Explaining LLM Introspection. https://arxiv.org/abs/2603.20276
6. RULER (2024). https://arxiv.org/abs/2404.06654
7. LongMemEval (ICLR 2025). https://proceedings.iclr.cc/paper_files/paper/2025/hash/d813d324dbf0598bbdc9c8e79740ed01-Abstract-Conference.html

---
본 문서는 사전등록 초안이다. 독립 평가자, 파일럿, power analysis, 환경 검증이 끝나기 전에는 확인적 실험을 실행하거나 성공 판정을 내리지 않는다.
