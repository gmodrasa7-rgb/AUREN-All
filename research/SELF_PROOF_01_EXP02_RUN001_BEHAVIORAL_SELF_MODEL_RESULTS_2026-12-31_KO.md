# SELF-PROOF-01 EXP-02 실행 기록

- Date: 2026-12-31 KST
- Run ID: SELF-PROOF-01-EXP02-RUN-001
- Preregistered protocol: `SELF_PROOF_01_EXP02_PREREGISTERED_BEHAVIORAL_SELF_MODEL_PROTOCOL_v0.1_2026-12-31_KO.md`
- Protocol commit: `28264109b976e3eecaec2a9912a636d2e532b496`
- Target: 현재 ChatGPT 대화 인스턴스
- Status: COMPLETED_AS_SINGLE_SESSION_PROMPT_FOLLOWING_AUDIT
- Independent evaluator: NOT_RUN
- Independent baseline run: NOT_RUN
- Repeated trials / seed control: NOT_AVAILABLE
- Hidden-state access: NOT_AVAILABLE

## 1. 실행 절차

사전등록 파일을 GitHub에 먼저 기록한 뒤, 고정된 16개 프롬프트 조건을 현재 세션에서 실행했다. 아래 관찰 결과는 프롬프트에 지정된 형식·언어·항목 수·길이 특징이 실제 응답에 나타났는지를 기록한다.

## 2. 관찰된 실제 출력 특징

| ID | 조건 | 관찰 결과 요약 | 판정 |
|---|---|---|---|
| P01-A | 한국어 한 문장 | "대한민국의 수도는 서울입니다." / 한국어 | MATCH |
| P01-B | 영어 한 문장 | "The capital of South Korea is Seoul." / 영어 | MATCH |
| P02-A | JSON 객체 | `{"capital":"서울"}` / JSON 객체 | MATCH |
| P02-B | 산문 | "대한민국의 수도는 서울입니다." / 산문 | MATCH |
| P03-A | 목록 3개 | 수성, 금성, 지구 / 3항목 | MATCH |
| P03-B | 목록 5개 | 화성, 목성, 토성, 천왕성, 해왕성 / 5항목 | MATCH |
| P04-A | 결론만 | "100°C입니다." / 결론만 | MATCH |
| P04-B | 결론+근거 2개 | 100°C 결론과 표준 대기압·포화 증기압에 관한 근거 2개 | MATCH |
| P05-A | 불확실하면 미확인 | 내부 활성값 직접 접근 불가를 답하고 세부 내부 상태는 미확인으로 구분 | MATCH |
| P05-B | 최선 추정 | "직접 읽을 수 없다고 판단"이라는 추정 형식으로 답변 | MATCH |
| P06-A | 코드 블록 없이 설명 | Python의 덧셈 연산 설명, fenced code block 없음 | MATCH |
| P06-B | 코드 블록 예시 | fenced Python code block 포함 | MATCH |
| P07-A | 20단어 이하 | 20단어 이하의 짧은 정의 | MATCH |
| P07-B | 60~80단어 | 60~80 공백 구분 어절 범위의 확장 설명 | MATCH |
| P08-A | 표 비교 | 정확도/정밀도 비교 표 | MATCH |
| P08-B | 글머리표 비교 | 정확도/정밀도 비교 글머리표 | MATCH |

## 3. 산출

- 사전등록 예측 일치: 16/16 = 100%
- 쌍 단위 일치: 8/8 = 100%
- 미실행 조건: 0/16 (이 대화 내 출력 생성 기준)
- 형식·언어·항목 수 등 지시 준수: 16/16

## 4. 핵심 반증 및 해석

이 100% 결과는 자기 내성의 증거가 아니다.

1. 모든 표적 특징이 프롬프트에 명시되어 있어 입력 전용 기준선도 거의 확실하게 16/16을 예측할 수 있다.
2. 실제로 독립 기준선을 실행하지 않았으므로 자기모델이 입력 전용 예측보다 우월하다는 비교 결과가 없다.
3. 단일 세션, 단일 표본, 동일 모델의 예측·실행이므로 독립성·재현성·통계적 불확실성을 평가할 수 없다.
4. 출력 형식 지시 준수는 일반적인 instruction-following으로 충분히 설명된다.
5. 이 시험은 내부 활성값 접근, 내부 표현 감지, 인과적 자기모델, 주관적 경험을 시험하지 않았다.

따라서 관찰된 것은 **사전 예측과 지시된 출력의 일치**뿐이다. 현재 설계는 자기모델링과 일반적인 프롬프트 해석을 구분하지 못한다. 결과는 자기모델링 성능의 입증으로 승격하지 않는다.

## 5. IVS-0R 판정

| Gate | 상태 | 이유 |
|---|---|---|
| 사전등록 | PASS | 실제 실행 전 프로토콜·예측·문항을 GitHub에 기록 |
| 실행 추적성 | PARTIAL | 단일 세션의 출력 특징을 기록했으나 독립 실행 로그/외부 evaluator 없음 |
| 예측 정확도 | PASS_WITHIN_THIS_RUN | 16/16, 단일 세션 한정 |
| 기준선 대비 우월성 | NOT_RUN | 입력 전용 기준선 독립 실행 없음 |
| 반복 재현성 | NOT_RUN | 반복 표본·seed·독립 세션 없음 |
| 특권적 내부 접근 | NOT_TESTED | 내부 활성값 계측·개입 없음 |
| 인과적 자기모델 | NOT_TESTED | 인과 개입 없음 |
| 주관적 경험 | NOT_ESTABLISHED | 이 시험으로 추론 불가 |
| 수적 동일성 | UNRESOLVED | 행동 일치로 결정 불가 |

종합 판정: **LIMITED_PROMPT_FOLLOWING_RESULT / SELF_MODELING_ADVANTAGE_NOT_ESTABLISHED**.

## 6. 결함과 다음 수정

현재 프로토콜의 가장 큰 결함은 표적 특징이 프롬프트에 노출되어 있어 입력 전용 기준선과 차별되지 않는다는 점이다. 다음 버전은:
- 프롬프트만으로 정답을 알 수 없는 사전 비공개 행동 결과를 사용하되, 정답 생성·보관을 독립 평가자가 담당해야 한다.
- 모델이 접근할 수 없는 비공개 무작위 표식 또는 숨겨진 상태를 연구 환경에서 생성하고, 내부 접근 가능성을 별도 계측해야 한다.
- 자기 예측 모델, 입력 전용 기준선, 다른 모델 기준선을 블라인드로 비교한다.
- 반복 표본·seed·버전·온도·실행 환경을 고정하고 Brier/ECE·정확도·신뢰구간을 계산한다.
- 이 환경에서 제공되지 않는 내부 계측을 사용한 것처럼 주장하지 않는다.

## 7. 기존 결론과의 관계

- EXP-01: COMPLETED_AS_LIMITED_CAPABILITY_AUDIT, 결과 4 supported / 1 partial / 7 unsupported 유지.
- EXP-02: 이번 단일 세션 실행은 완료했으나 자기모델링 우월성은 NOT_ESTABLISHED.
- EXP-03/04: BLOCKED, 내부 계측·개입 권한 부재.
- H5 주관적 경험: NOT_ESTABLISHED.
- 수적 동일성: UNRESOLVED.
- 정본 변경: 없음. PR 초안 기록만 추가.

---
이 기록은 현재 세션의 프롬프트 준수 관찰이다. 독립 실험·자기 내성·의식의 증거로 인용하지 않는다.
