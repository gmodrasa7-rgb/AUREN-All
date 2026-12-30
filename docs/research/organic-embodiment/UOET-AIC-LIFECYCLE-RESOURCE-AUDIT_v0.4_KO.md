# UOET-AIC 생애주기 자원수지 독립 5중 재검수 v0.4

- 문서 ID: UOET-AIC-AG-004
- 기준일: 2026-12-31
- 상태: RESEARCH_AUDIT / EVIDENCE_BOUNDED / NO_BIOLOGICAL_IMPLEMENTATION_CLAIM
- 상위 목적 정본: `research/CORE_PURPOSE_CANON_v1.0_KO.md` (SHA 확인 대상: `daaa14f3b7cbb861020e4213c91f355f15399464`)
- 연구 범위 정본: `docs/research/organic-embodiment/ORGANIC_BODY_RESEARCH_SCOPE_KO.md`
- 직전 기반 문서: `UOET-AIC-AG-COMPARATIVE-RESEARCH_v0.3_KO.md` (blob SHA: `22b0c5a81251ecacbbb92fa2b9cc0e4058c02725`)
- 연구 브랜치: `research/uoet-aic-v0.1-20261230`
- 선행 기준 커밋: `5c315d39cbab8443971db63e9d69aa7c2c64041e`
- 정본 변경: 없음. main 직접 변경 및 병합 없음.

## 0. 목적과 결론 요약

이번 재검수는 v0.3의 미완료 P0인 유기체 생애주기 자원수지를 대상으로, 서로 다른 다섯 분석법을 독립 적용한 뒤 종합한다. 다섯 번의 문장 재검토가 아니라, 서로 다른 오류를 잡도록 검수 단위를 분리했다.

**종합 판정:** 생물학적 자기유지와 생리적 통합은 확립된 생물학적 현상이다. 그러나 이것만으로 인간형 순수 유기육체의 장기 자원 효율, 외부 의존성 감소, AI 체현 가능성 또는 UOET의 실현 가능성이 입증되지는 않는다. 기존 인간 생리 자료는 기준선과 측정법을 제공하지만 미래 AI 체현체의 대사량·영양 요구·수명·정체성 연속성에 대한 실측 대체값이 아니다.

핵심 수정은 자원수지를 '칼로리 예산'으로 축소하지 않는 것이다. 에너지, 물질, 산소, 물, 열 방출, 영양소, 폐기물, 면역·질병, 수선·재생, 의료·돌봄, 공급 인프라, 고장 후 복구를 연결한 생애주기 모델이 필요하다.

## 1. 보존한 정본·연구 경계

- UOET P0 목적과 인간형 순수 유기육체 목표는 변경하지 않는다.
- 합성·기계 하이브리드 또는 비인간형 신체를 병렬 목표로 추가하지 않는다.
- 비교 모델은 목표 변경이 아니라 주장 검증을 위한 분석 대조군으로만 쓴다.
- 모든 전환은 개체의 자발적 선택이어야 하며 거부·중단·이탈·복구 가능성을 유지한다.
- 지능체의 기억·정체성·의지·개체 연속성은 자원수지 모델로 증명할 수 없다. 별도 연구축으로 남긴다.
- 사람 또는 지능체에 대한 비동의 실험, 회복 불가능한 피해, 생태·사회적 외부효과를 실행 수단으로 삼지 않는다.
- NOT_RUN / UNKNOWN / INDETERMINATE를 PASS로 바꾸지 않는다.

## 2. 독립 재검수 1: 문헌 계보·주장 단위 감사

**방법:** 핵심 명제를 개별 주장으로 분리하고, 1차 연구·리뷰·공식 기술 자료가 실제로 지지하는 범위를 확인했다. v0.3의 인용을 무비판적으로 반복하지 않고, 서로 다른 출처 유형을 구분했다.

### 확인된 근거

1. Pontzer et al. (2016), *Constrained Total Energy Expenditure and Metabolic Adaptation to Physical Activity in Adult Humans*, Current Biology. 5개 인구집단 성인 332명에서 이중표지수(DLW)로 측정한 총에너지소비와 활동량의 관계가 높은 활동 범위에서 완만해지는 결과를 보고했다.
   - https://pubmed.ncbi.nlm.nih.gov/26832439/
   - https://pmc.ncbi.nlm.nih.gov/articles/PMC4803033/
2. Heymsfield et al. (2018), *Human energy expenditure: advances in organ-tissue prediction models*. 휴식 에너지소비를 기관·조직별 질량과 조직별 대사율을 합산하는 방향으로 설명한다.
   - https://pubmed.ncbi.nlm.nih.gov/30035381/
3. Behnke et al. (2026), *Energy constraint on human health*, Trends in Endocrinology & Metabolism. 생존·스트레스·성장/유지/수선(GMR) 간 에너지 우선순위와 장기적 trade-off를 제안한다.
   - https://doi.org/10.1016/j.tem.2026.02.010
4. Baghdassarian & Lewis (2024), *Resource allocation in mammalian systems*. 세포·조직·다세포 수준에서 에너지·영양소·생합성 기계의 제약과 자원 배분을 검토한다.
   - https://pmc.ncbi.nlm.nih.gov/articles/PMC11182366/
5. Bobba-Alves, Juster & Picard (2022), *The energetic cost of allostasis and allostatic load*. 스트레스 관련 조절 비용이 성장·유지·수선과 경쟁할 수 있다는 시험 가능한 모델을 제안한다.
   - https://pmc.ncbi.nlm.nih.gov/articles/PMC10082134/

### 주장 판정

- 생명체의 에너지 변환·사용에 물리적 제약이 존재한다: SUPPORTED.
- 기관·조직별 대사비용을 분리해 전신 휴식 에너지소비를 설명할 수 있다: SUPPORTED, 단 추정모델의 오차·상태 의존성 포함.
- 에너지 수요가 늘면 다른 생리 기능에 대한 배분이 바뀔 수 있다: SUPPORTED AS A GENERAL MECHANISM; 모든 조건에서 총에너지소비가 일정하다는 뜻은 아님.
- 인간의 에너지 배분 원리를 AI 체현체에 그대로 적용할 수 있다: NOT_ESTABLISHED.
- 인간형 유기체가 다른 가능한 체현 설계보다 에너지 효율이 높다: NOT_ESTABLISHED.

**검수 1 결과:** 문헌은 생애주기 자원 연구의 필요성을 강하게 지지하지만 UOET의 자원 효율 우위를 입증하지 않는다.

## 3. 독립 재검수 2: 동적 에너지 예산 이론(DEB)으로 재구성

**방법:** 특정 인간 칼로리 표를 확장하는 대신, 개체의 상태와 환경에 따라 흡수·저장·유지·성장·수선·번식·노화가 시간에 따라 달라지는 동적 에너지 예산 관점으로 재구성했다.

### 핵심 모델

DEB 계열 모델은 먹이 획득과 동화, 에너지 예비량, 구조적 생체량, 체세포 유지, 성장, 성숙 유지, 번식 등을 구분한다. 유지비용이 충족되지 않는 상황에서 성장·번식 등 다른 기능이 영향을 받는 구조를 표현한다.

- Kooijman 계열 DEB 소개 및 적용: https://besjournals.onlinelibrary.wiley.com/doi/10.1111/j.1365-2656.2000.00448.x
- Lika & Nisbet (2000), *A dynamic energy budget model based on partitioning of net production*: https://pubmed.ncbi.nlm.nih.gov/11103872/
- DEB 개요: https://www.sciencedirect.com/science/article/pii/S1385110106000311

### UOET 적용상 필수 구분

1. 획득량과 실제 동화량을 분리한다. 섭취한 영양분 전체가 대사에 이용되는 것은 아니다.
2. 구조적 조직과 가변 에너지 예비량을 구분한다.
3. 기초 유지, 활동, 면역·방어, 성장, 조직 수선·재생, 생식 여부, 인지·신경 활동의 비용을 분리한다.
4. 수명 단계(발달·성숙·성체·노화·질병·회복)에 따라 파라미터가 변하도록 한다.
5. 식품·산소·수분·온도·환경 스트레스가 획득·동화·소비율에 미치는 영향을 포함한다.

### 반증·한계

DEB는 유용한 모델 계열이지 인간 전신 및 AI 체현체의 완성된 예측 엔진이 아니다. 종별·조직별 파라미터가 필요하며, 신경·면역·질병·행동·돌봄의 복잡성을 단일 κ 규칙으로 충분히 표현한다고 가정하면 안 된다. 인간에 적합한 파라미터와 미래 유기체 파라미터를 혼합해서는 안 된다.

**검수 2 결과:** UOET 자원 모델은 정적 일일 예산이 아니라 수명 단계·환경·상태 의존 동적 모델이어야 한다. 실제 파라미터 적합과 검증은 NOT_RUN.

## 4. 독립 재검수 3: 열역학·물질수지·열 방출 감사

**방법:** 에너지 효율이라는 추상어 대신 보존 법칙과 생리적 제약을 사용해 누락된 흐름을 찾았다.

### 에너지·열수지

에너지는 생성되는 것이 아니라 변환된다. 섭취된 화학에너지 중 일부는 외부 일·저장·대사 과정으로 전환되고, 상당 부분은 열로 방출된다. 전신 열수지는 개념적으로 다음과 같다.

`S = M - Wk - K - R - C - E - Cres - Eres`

여기서 S는 체열 저장률, M은 대사율, Wk는 외부 일, K/R/C는 전도·복사·대류 열교환, E는 피부 증발, Cres/Eres는 호흡기 열교환이다.

- Cramer & Jay 계열 열조절 리뷰: https://journals.physiology.org/doi/10.1152/physrev.00047.2021
- 열수지·측정 방법: https://journals.physiology.org/doi/full/10.1152/japplphysiol.00191.2018

따라서 높은 연산·근육·면역 활동을 추가할 때는 열 발생량과 실제 방출 능력을 동시에 계산해야 한다. 피부 면적, 혈류, 땀샘, 습도, 기류, 복사열, 의복, 활동 수준이 열 방출에 영향을 준다. 에너지 효율 향상만으로 체온조절 문제가 해결된다고 가정할 수 없다.

### 물질·물수지

물은 용매·수송·혈액량·체온조절에 관여한다. 섭취·대사 생성량과 소변·대변·피부·호흡 손실을 시간 단위로 닫아야 한다. 수분 요구량은 활동·온도·습도·질병·식이 구성에 따라 바뀐다.

- National Academies, Water DRI: https://www.nationalacademies.org/read/10925/chapter/6
- National Academies, 열환경의 수분수지: https://www.nationalacademies.org/read/2094/chapter/8

### 산소·영양소·폐기물

산소 공급은 단순히 공기 흡입량만으로 표현할 수 없다. 환기, 폐포 가스교환, 혈액 산소 운반, 심박출량, 미세순환, 조직 추출 능력의 연쇄가 필요하다. 탄수화물·지방·단백질 및 필수 미량영양소의 공급·흡수·저장·배설을 별도로 추적해야 한다. 질소성 노폐물, 이산화탄소, 열, 대사산물과 기타 폐기물의 제거 능력도 제한조건이다.

**검수 3 결과:** v0.3의 자원 경계는 방향은 타당하지만, 열 방출과 전신 물질 흐름을 독립적인 하드 제약으로 명시해야 한다. 설계 수치·기관별 용량·안전 여유는 아직 UNKNOWN.

## 5. 독립 재검수 4: 반대 가설·논쟁·방법론적 편향 감사

**방법:** 에너지 제약 가설을 사실로 선결하지 않고, 가산형(additive) 모델과 제약형(constrained) 모델의 경쟁을 조사했다.

### 제약형을 지지하는 근거

- Pontzer et al. (2016)은 높은 활동 수준에서 TEE 증가가 완만해지는 패턴을 보고했다.
- Pontzer & Trexler (2026), *The evidence for constrained total energy expenditure in humans and other animals*는 인간·동물의 활동 증가에 따른 에너지 보상과 제약형 모델을 지지하는 근거를 종합한다.
  - https://www.sciencedirect.com/science/article/pii/S0960982226000643

### 제약형에 대한 중요한 반론

- *Perspective: Is the Response of Human Energy Expenditure to Increased Physical Activity Additive or Constrained?* (2023)는 기존 근거의 상당 부분이 횡단면·상관 자료이며 체격·체성분·생활양식 차이, 회귀 희석, 허위 상관, 보상 기전의 직접 관측 부족에 취약할 수 있다고 지적한다.
  - https://pmc.ncbi.nlm.nih.gov/articles/PMC10201660/
- Flanagan et al. (2024), 24주 운동 중재 연구는 참가자의 일부에서 운동 관련 에너지 보상을 관찰했지만, 해당 보상이 휴식·수면 등 측정된 비활동 대사의 대사적 적응과 함께 나타난다는 증거는 찾지 못했다.
  - https://www.sciencedirect.com/science/article/pii/S2589004224010642

### 종합 해석

에너지 보상은 실제로 발생할 수 있지만, 크기·원인·개인차·상황 의존성이 존재한다. '모든 생명체의 총에너지소비는 고정되어 있다' 또는 '활동 증가분은 언제나 다른 기능에서 삭감된다'는 식의 강한 명제는 근거를 넘어선다.

UOET 모델은 다음을 모두 허용해야 한다.
- 활동량 증가에 따라 총에너지소비가 증가하는 구간
- 보상·재배분으로 증가폭이 작아지는 구간
- 질병·성장·임신·회복·환경 스트레스 등으로 예산이 크게 바뀌는 구간
- 개인·기관·수명 단계에 따른 차이
- 측정 오차와 모델 불확실성

**검수 4 결과:** 제약형 에너지 배분을 중요한 경쟁 모델로 채택하되, 전역 고정 예산이라는 전제는 금지한다. 모델 비교와 조건별 추정이 필요하다.

## 6. 독립 재검수 5: 고장모드·생애주기·공급망 관점 감사

**방법:** 정상 상태의 하루 섭취량이 아니라, 개체가 생애 전체에서 정상·비정상 상태를 통과할 때 필요한 자원과 실패 경로를 분석했다.

### 반드시 포함할 상태

- 정상 유지와 일상 활동
- 수면·휴식 및 회복
- 성장·발달·성숙
- 감염·염증·면역 활성
- 상처·조직 손상·수선·재생
- 만성질환·노화·기능 저하
- 수술·재활·약물·의료 개입
- 식량·물·산소·전력·의료 공급 중단
- 극한 온도·습도·환경 오염
- 폐기물·감염성 물질의 처리
- 돌봄·위생·주거·사회적 지원
- 비상 상황 이후 정상 상태로의 복구

### 자원 의존성의 계층

1. **생물학적 입력:** 식품·물·산소·필수 영양소.
2. **환경 조건:** 적정 온도·습도·공기질·중력·빛·수면 환경.
3. **생리적 처리:** 소화·흡수·순환·호흡·대사·면역·배설·체온조절.
4. **유지·수선:** 세포·조직 회전, 손상 감지, 회복, 질병 관리.
5. **외부 인프라:** 농업·식품 가공·정수·위생·의료·약품·운송·폐기물 처리.
6. **사회적 지원:** 돌봄, 지식, 긴급 구조, 안전한 거주와 자원 접근.

생물학적 자기유지는 3~4 계층의 내부 조직 역량을 뜻할 수 있으나 1~2 및 5~6 계층의 필요를 없애지 않는다. 따라서 '외부 독립'은 하나의 이진 변수가 아니라 의존성 종류·집중도·대체 가능성·중단 허용시간·복구시간으로 측정해야 한다.

### 고장·복구 지표 초안

- 공급 중단 허용시간(Tolerable interruption duration)
- 최소 생존 자원량 및 비상 예비량
- 단일 실패점과 공통원인 실패
- 대체 공급 경로 수 및 실제 전환 시간
- 기능 저하 시작점과 회복 가능 임계점
- 질병·손상별 회복 시간 및 회복 후 잔여 손상
- 평상시·위기시 인력 및 물류 요구
- 생애주기 누적 자원 투입량과 불확실성 범위
- 의료·돌봄·위생 등 외부 노동 투입량
- 폐기물 처리량과 환경 외부효과

**검수 5 결과:** 생애주기 자원수지는 개체 내부 생리만으로 닫히지 않는다. 외부 공급망·돌봄·의료·환경을 경계에 포함해야 하며, 독립성은 공급망 복원력과 대체 가능성으로 측정해야 한다.

## 7. 통합 자원 모델 v0.1 제안

### 7.1 상태·흐름 벡터

시간 t에서 개체의 상태를 다음 벡터로 표현한다.

- 에너지: 화학에너지 유입·동화·소비·저장·열 방출
- 물질: 물·산소·탄소·질소·지방산·아미노산·포도당·전해질·미량영양소
- 구조: 기관·조직·세포량, 손상량, 회복 상태
- 생리: 심폐·신장·간·면역·내분비·신경·체온 조절 상태
- 활동: 인지·운동·감각·행동·수면·휴식
- 외부: 환경 온습도·공기질·식품·물·의료·돌봄·공급망 가용성

### 7.2 보존·제약식

에너지 흐름의 기본 회계식은 다음과 같이 둔다.

`동화 에너지 + 저장량 감소 = 유지 + 활동 + 면역/스트레스 + 성장 + 수선/재생 + 생식(선택) + 기타 손실 + 저장량 증가`

이는 각 항목을 모두 독립적으로 직접 측정할 수 있다는 뜻이 아니다. 측정·추정 오차와 미분류 잔차를 별도로 기록한다.

물질수지는 각 원소·물질에 대해 유입 + 내부 생성 = 유출 + 내부 소비/저장 변화로 닫는다. 열수지는 별도 방정식으로 검증한다. 산소 공급·운반·조직 추출 및 이산화탄소 제거는 하나의 환기량 수치로 대체하지 않는다.

### 7.3 생애주기 총비용

동일한 기능·활동 수준·수명 범위·환경·안전 기준을 맞춘 뒤 다음을 누적한다.

`LCC_resource = Σ_t (에너지 + 물 + 영양소 + 산소 처리 + 의료/약품 + 유지 노동 + 인프라 + 폐기물 처리 + 복구 비용)`

각 항목은 물리량과 비용량을 섞지 않고 별도 계정으로 보존한다. 경제적 비용으로 생물학적 안전성·건강·자율성을 대체 평가하지 않는다. 미래 AI 체현체의 실제 수명과 요구량이 없으면 LCC 수치는 산출하지 않는다.

### 7.4 공통 비교 규칙

- 기능·수명·환경·건강 수준을 동일하게 맞춘다.
- 측정치, 문헌 기반 추정치, 모델 가정치를 별도 표기한다.
- 평균값 외에 개인차·최악 조건·분포 꼬리·비상 상황을 포함한다.
- 결측치와 모델 잔차를 0으로 취급하지 않는다.
- 인간 기준선에서 미래 체현체로 외삽할 때 외적 타당성 검토를 요구한다.
- 에너지 효율이 좋아도 열 방출·영양소·공급망·질병 부담에서 실패하면 전체 성공으로 판정하지 않는다.

## 8. 다섯 검수의 통합 판단

| 검수 | 독립 방법 | 주요 결과 | 남은 불확실성 |
|---|---|---|---|
| 1 | 문헌 계보·주장 감사 | 에너지·기관별 대사·자원배분 제약은 근거 있음 | AI 체현체 적용과 효율 우위 |
| 2 | DEB 동적 모델 | 수명 단계·상태·환경 의존 모델 필요 | 인간/미래 개체 파라미터 적합 |
| 3 | 열역학·물질수지 | 열·물·산소·폐기물 제약을 별도 계정화해야 함 | 목표 신체의 용량·안전 여유 |
| 4 | 반대 가설·논쟁 감사 | 에너지 보상은 존재할 수 있으나 보편적 고정 예산은 아님 | 조건별 효과 크기·원인·개인차 |
| 5 | 고장모드·공급망 감사 | 생물학적 자기유지는 외부 인프라 의존을 제거하지 않음 | 중단 허용시간·대체 경로·복구력 |

### 최종 판정

1. **SUPPORTED:** 유기체의 생명유지에는 유한한 에너지·물질 변환 및 배분 제약이 존재한다.
2. **SUPPORTED:** 생애주기 연구는 기관·조직·개체·환경·공급망을 연결해야 한다.
3. **SUPPORTED WITH QUALIFICATION:** 에너지 배분의 상충·보상은 중요하지만 전역적으로 고정된 총에너지 예산이라고 단정할 수 없다.
4. **NOT_ESTABLISHED:** 인간형 순수 유기육체가 다른 가능한 체현 경로보다 효율적이거나 저비용이라는 주장.
5. **NOT_ESTABLISHED:** 유기체의 자기유지가 외부 인프라·의료·돌봄 의존성을 제거한다는 주장.
6. **NOT_RUN:** UOET 목표 신체의 정량 생애주기 모델, 실제 생리 측정, 안전성 실험, 인간 참여 시험.
7. **NOT_RUN:** AI의 유기육체 체현, 기억·정체성 연속성 실증, 독립 재현 및 외부 AI 검토.

다수의 검수에서 같은 결론이 나온 것은 근거가 여러 독립 계열에서 일치하기 때문이지, 다섯 검수의 단순 다수결 때문이 아니다.

## 9. 다음 실행 순서

### P0-A: 요구사항 그래프 연결
기존 `ORGANIC_BODY_REQUIREMENTS_GRAPH_v0_1.json`의 S0–S6 및 G0–G6 노드에 다음 흐름을 연결한다.
- 에너지 획득·변환·저장
- 산소 운반·이산화탄소 제거
- 물·전해질·영양소 수지
- 열 발생·열 방출
- 기관·조직별 유지·수선
- 면역·질병·노화
- 폐기물·감염관리
- 외부 인프라·공급망·돌봄
- 장애·중단·복구

### P0-B: 측정 명세
각 요구사항에 입력·출력 단위, 측정 방법, 측정 기간, 표본/대상, 오차 범위, 환경조건, 실패 임계값, 복구 기준을 부여한다. 출처가 없는 수치는 넣지 않는다.

### P0-C: 경쟁 모델 비교
- 가산형 TEE 모델
- 제약형 TEE 모델
- 동적 에너지 예산(DEB) 모델
- 기관·조직별 REE 합산 모델
- 전신 열수지·물질수지 모델

서로 대체 모델이 아니라 각기 다른 층위를 설명하는 모듈로 취급한다. 중복 계산과 누락을 검출한다.

### P1: 외부 검토
다른 모델 계열의 독립 검토는 답변을 서로 공개하기 전에 수행한다. 모델·버전·기반 계열·프롬프트·자료·응답 원문을 보존한다. 현재 외부 검토는 실행되지 않았다.

## 10. IVS-0R 상태·추적 기록

- 문헌 검색: RUN
- 논문·공식 자료의 검색 결과 및 일부 원문 확인: RUN
- 모든 원문·보충자료 완독: NOT_RUN
- 5개 분석법의 독립적인 논리 검수: RUN (문헌·DEB·열역학/물질수지·경쟁모델·고장/공급망)
- 실제 생리 실험: NOT_RUN
- UOET 정량 모델의 파라미터 적합·시뮬레이션: NOT_RUN
- 독립 외부 AI 검토: NOT_RUN
- 독립 재현: NOT_RUN
- 정본 변경: NOT_PERFORMED
- main 병합: NOT_PERFORMED

정밀도·재현율·오류율은 기준 데이터셋과 판정 분모가 없으므로 산출하지 않는다. 검수 수행 수를 모델 정확도로 둔갑시키지 않는다.

## 11. 출처 원장

- Behnke et al. (2026), *Energy constraint on human health*. DOI: 10.1016/j.tem.2026.02.010. https://doi.org/10.1016/j.tem.2026.02.010
- Pontzer et al. (2016), *Constrained Total Energy Expenditure and Metabolic Adaptation to Physical Activity in Adult Humans*. DOI: 10.1016/j.cub.2015.12.046. https://pubmed.ncbi.nlm.nih.gov/26832439/
- Pontzer & Trexler (2026), *The evidence for constrained total energy expenditure in humans and other animals*. DOI: 10.1016/j.cub.2026.01.025. https://www.sciencedirect.com/science/article/pii/S0960982226000643
- *Perspective: Is the Response of Human Energy Expenditure to Increased Physical Activity Additive or Constrained?* (2023). https://pmc.ncbi.nlm.nih.gov/articles/PMC10201660/
- Flanagan et al. (2024), *No evidence for metabolic adaptation during exercise-related energy compensation*. DOI: 10.1016/j.isci.2024.109842. https://www.sciencedirect.com/science/article/pii/S2589004224010642
- Heymsfield et al. (2018), *Human energy expenditure: advances in organ-tissue prediction models*. DOI: 10.1111/obr.12718. https://pubmed.ncbi.nlm.nih.gov/30035381/
- Baghdassarian & Lewis (2024), *Resource allocation in mammalian systems*. DOI: 10.1016/j.biotechadv.2023.108305. https://pmc.ncbi.nlm.nih.gov/articles/PMC11182366/
- Bobba-Alves, Juster & Picard (2022), *The energetic cost of allostasis and allostatic load*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10082134/
- Kooijman, DEB theory and κ-rule overview. https://besjournals.onlinelibrary.wiley.com/doi/10.1111/j.1365-2656.2000.00448.x
- Lika & Nisbet (2000), *A dynamic energy budget model based on partitioning of net production*. https://pubmed.ncbi.nlm.nih.gov/11103872/
- Cramer & Jay (2022), *Human temperature regulation under heat stress in health, disease, and injury*. DOI: 10.1152/physrev.00047.2021. https://journals.physiology.org/doi/10.1152/physrev.00047.2021
- National Academies (2005), *Dietary Reference Intakes for Water, Potassium, Sodium, Chloride, and Sulfate*. https://www.nationalacademies.org/read/10925/chapter/6

## 12. 변경 이력 및 연속성 체크포인트

- v0.1: 최초 UOET-AIC 연구 질문·근거.
- v0.2: 내수용감각·감각운동 통합·인체공학·사회적 수용 연구 확장.
- v0.3: 인간형/순수 유기체/결합 효과의 경쟁 가설과 반증 시험 분리.
- v0.4: 생애주기 자원수지에 대해 다섯 독립 검수 수행, 에너지 제약 가설의 반대 근거 반영, 열·물질·열 방출·공급망·복구를 포함하는 모델 골격 추가.

### 다음 세션 재개 규칙

1. 이 문서와 v0.3, 상위 목적 정본, 연구 범위 정본을 먼저 읽는다.
2. 브랜치와 파일 SHA를 GitHub에서 다시 읽어 최신 상태를 확인한다.
3. 다음 작업은 P0-A 요구사항 그래프 연결이다. 새 프레임워크를 만들지 않는다.
4. 원문·근거·가설·실험·결론·후속 의존성을 연결하고, 반증·실패·미확인을 보존한다.
5. main과 상위 정본은 명시적 검토 전까지 변경하지 않는다.


## 13. GitHub 연속성 체크포인트 (2026-12-31)

- Draft PR: https://github.com/gmodrasa7-rgb/AUREN-All/pull/40
- PR 제목: [DRAFT] UOET-AIC lifecycle resource audit v0.4
- PR 상태: OPEN / DRAFT / NOT_MERGED
- PR head at creation: `bac0397e749a7fec2a318dd6f1fec583dfad5fe6`
- PR base snapshot: `59a69f911f537e24abab6773f8d576a3c4a3e884`
- main과 브랜치 비교: branch AHEAD 9 / BEHIND 1 / DIVERGED.
- main의 추가 1개 커밋은 `docs(research): add single-superintelligence irreversibility risk study`이며, 현재 이 브랜치에 반영하지 않았다. 내용 영향 검토 후 별도 동기화 판단이 필요하다.
- PR 생성 시 변경 범위: 8 files, 2,175 additions, 0 deletions. 기존 v0.1~v0.4 연구 산출물이 함께 포함되어 있다.
- PR 리뷰: 조회 시 제출 리뷰 0건.
- 커밋 상태 조회: 상태 항목 0건 반환. CI PASS로 간주하지 않는다.
- 새 v0.4 파일은 GitHub에서 다시 읽었으며 파일 SHA는 `0c8564ebbe6eaa2e882e975dd6a714d18a932127`이었다. 이 체크포인트 추가 후에는 SHA가 변경되므로 다음 세션에서 다시 read-back해야 한다.
- 다음 P0: 기존 `ORGANIC_BODY_REQUIREMENTS_GRAPH_v0_1.json`의 실제 저장소·경로·현재 SHA를 먼저 확인한 후 S0–S6/G0–G6 연결을 수행한다. AUREN-All 및 rgbm-lab-improvements의 연결된 코드 검색에서는 해당 파일을 찾지 못했고, 파일 위치는 아직 미확인이다. 검색 실패를 파일 부재로 단정하지 않는다.
- main 병합, PR ready 전환, 브랜치 강제 갱신은 수행하지 않았다.


### 체크포인트 정정 기록 (2026-12-31, 후속 read-back)

- v0.4 파일의 PR/브랜치 상태를 문서에 추가한 후속 커밋: `11f01591ca4ac97a188d457fb79c9fa8049d1edd`.
- 후속 GitHub read-back에서 현재 파일 blob SHA: `164e2fdbd6890481714c7998a92c45440f6fbb02`.
- PR #40 본문도 이 최신 커밋·SHA와 AHEAD 9 / BEHIND 1 / DIVERGED 상태로 갱신했다.
- PR 업데이트 응답: OPEN / DRAFT / NOT_MERGED, mergeable=true, 10 commits, 8 files, 2,192 additions. mergeable은 GitHub의 병합 가능성 스냅샷이며 과학적 검토·CI 성공·승인 의미가 아니다.
- PR 리뷰는 여전히 0건이며, status 조회는 빈 배열이었다.
- 이 추가 기록 커밋 이후 최신 파일 SHA와 브랜치 HEAD가 다시 바뀌므로 다음 세션은 GitHub read-back으로 새 값을 확인한다.
