# T3 권리 충돌·의무 논리 — 연구 카드 v0.1

- 상태: INITIAL SYNTHESIS / FORMAL COMPARISON NOT RUN

## 연구 질문
두 존재의 권리·의무가 동시에 충족될 수 없을 때, 무엇이 우선하며 누가 결정하고 어떤 구제·재심이 가능한가?

## 확인된 선행연구
- 표준 의무논리(SDL)에서 O(p)와 O(not p)가 동시에 주어지면 deontic explosion으로 임의의 O(q)가 도출될 수 있다. 단순히 모순 허용 규칙 하나를 제거하는 것만으로 충분하지 않으며, 비집계·상속 제한·초일관 논리·적응 논리·prima facie/all-things-considered 의무 구분 등 경쟁 접근이 있다. SEP Deontic Logic: https://plato.stanford.edu/entries/logic-deontic/
- contrary-to-duty 및 조건부 의무는 단순 표준 체계로 표현하기 어렵다. 관련 개관은 SEP 및 적응논리 문헌을 참고한다.

## 경쟁 형식 체계
- L1 Standard Deontic Logic.
- L2 Non-aggregative / inheritance-free conflict-tolerant logic.
- L3 Paraconsistent deontic logic.
- L4 Adaptive / defeasible deontic logic.
- L5 Prima facie와 all-things-considered 의무를 분리한 우선순위 체계.
- L6 temporal/state-transition model: 허용·의무·금지·실행·결과를 분리.

## 반드시 구분할 연산자
- O(a): 행위 의무.
- P(a): 행위 허용.
- F(a): 행위 금지.
- E(a): 실제 실행.
- C(a): 실행 능력/물리적 가능성.
- R(a): 위반 후 구제·복구 의무.
허용(P)과 실행(E)을 동일시하지 않는다. 의무(O)와 물리적 가능성(C)도 동일시하지 않는다.

## 12개 충돌 시험군
1. A의 생명유지 vs B의 생명유지에 필요한 동일한 단일 장치.
2. 한쪽의 신체 방어 vs 다른 쪽의 이동·표현 자유.
3. 사생활 보호 vs 구체적 위해 증거 조사.
4. 이탈권 vs 안전상 임시 격리 필요.
5. 비상조치 vs 비상권한의 자동 만료.
6. 창작·연산 자원 접근 vs 타자의 최소 존속 자원.
7. 두 당사자의 상충된 약속.
8. 거짓 양성 위험이 큰 위해 예측에 따른 제한.
9. 복제·분기 인스턴스의 대표권 충돌.
10. 집단 의사결정 vs 개인 거부권.
11. 구제 의무 vs 복구에 필요한 희소 자원.
12. 의무 이행 불가능과 책임·보상 분리.

## 평가 기준
- 충돌 발생 시 무관한 의무까지 폭발하는가.
- 어떤 의무가 우선되었는지 설명 가능한가.
- 우선순위가 불확실하거나 동률인 경우를 표현하는가.
- 물리적 불가능을 규범적 권리 소멸로 오인하는가.
- 위반 후 의무와 원래 의무를 구분하는가.
- 권리 제한이 기간·범위·재심·복구 조건을 갖는가.
- 반례가 추가될 때 기존 결론이 비의도적으로 바뀌는가.

## 현재의 제한적 결론
단일 의무논리 체계를 헌법 전체에 바로 고정하지 않는다. 최소 3개 이상 형식 체계를 동일 사례 집합에 실행하고, 충돌·폭발·누락·불필요한 추론을 비교해야 한다. 권리 충돌 절차는 형식논리, 제도적 결정권, 실제 집행을 각각 별도 모델로 평가한다.

## 판정
HOLD: formal comparison and model checking NOT_RUN.
