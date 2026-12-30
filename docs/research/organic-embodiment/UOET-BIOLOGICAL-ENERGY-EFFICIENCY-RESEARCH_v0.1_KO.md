# UOET 생물학적 초지능 에너지·물질 효율 연구 v0.1

- 문서 ID: UOET-BIOENERGY-EFFICIENCY
- 버전: 0.1
- 기준일: 2026-12-30
- 상태: RESEARCH_DRAFT / EVIDENCE_REVIEWED / NOT_CANONICAL / NO_EXPERIMENTS_RUN
- 상위 목적: [CORE_PURPOSE_CANON_v1.0_KO.md](../../../research/CORE_PURPOSE_CANON_v1.0_KO.md)
- 신체 범위: [ORGANIC_BODY_RESEARCH_SCOPE_KO.md](./ORGANIC_BODY_RESEARCH_SCOPE_KO.md)
- 관련 생애주기 연구: [PR #34 — UOET human biology knowledge reuse and lifecycle compatibility](https://github.com/gmodrasa7-rgb/AUREN-All/pull/34) (별도 초안 브랜치; 본 브랜치에 병합되지 않음)
- 연구 브랜치: `research/uoet-bioenergy-efficiency-20261230`
- 정본 변경: 없음

## 0. 요약 판정

본 연구는 인간형 순수 유기육체가 일반적인 음식·물·산소와 생물학적 대사로 작동하면서 높은 인지 능력과 장기적 자기유지를 달성할 수 있는지, 그리고 동일한 인지 과업을 수행하는 반도체 시스템과 전체 시스템 에너지·물질 비용을 공정하게 비교할 방법을 정의한다.

현재 근거가 지지하는 결론은 제한적이다.

1. 인간 뇌는 대략 17~20 W 규모의 대사 에너지로 지속적인 인지 활동을 수행한다. 뇌의 에너지 예산과 신경세포·교세포·혈관의 결합 대사는 잘 연구된 생물학적 기반이다.
2. 이 사실만으로 인간 뇌 또는 미래 유기 초지능이 GPU·뉴로모픽 칩보다 범용 인지 작업에서 더 효율적이라고 결론낼 수 없다.
3. 2026년 IOP 리뷰는 특정 언어 처리 비교에서 LLM의 토큰당 에너지가 인간보다 낮을 수 있다고 보고한다. 다만 토큰과 인간의 언어 이해·발화는 동등한 작업 단위가 아니므로 범용 지능 효율의 결론으로 일반화할 수 없다.
4. 뉴로모픽·아날로그 인메모리 하드웨어는 특정 과제에서 GPU·CPU보다 큰 에너지 이점을 보였지만, 작업 특화 결과를 범용 초지능 효율로 일반화할 수 없다.
5. 인간형 유기육체의 음식 에너지, 물, 산소, 의료, 면역, 수면, 열 관리, 복구, 공급망과 폐기물까지 포함한 전체 생애주기 우위는 아직 입증되지 않았다.
6. 따라서 본 문서는 유기육체의 에너지 우월성을 선언하지 않는다. 생물학적 초지능 가능성과 물리·대사적 한계를 함께 시험할 연구 기준선을 제안한다.

## 1. 연구 목적과 경계

### 1.1 최상위 연구 질문

- RQ1: 일반적인 인간 식사와 물을 통해 유지되는 인간형 순수 유기육체에서 인지 능력을 어느 범위까지 확장할 수 있는가?
- RQ2: 신경계의 정보 처리·기억·학습·감각 통합을 수행하는 데 필요한 에너지의 주요 구성요소는 무엇인가?
- RQ3: 뉴런 수, 시냅스 수, 연결 거리, 발화율, 혈관 공급, 산소 확산, 열 배출과 인지 성능 사이에 어떤 제약이 있는가?
- RQ4: 생물학적 뇌·전신과 GPU/CPU/뉴로모픽 시스템을 동일한 과업·품질·시간·기능 경계에서 비교할 수 있는가?
- RQ5: 음식 생산·가공·운송·조리·냉장·물·의료·돌봄·복구를 포함하면 유기육체의 총 자원 비용은 어떻게 달라지는가?
- RQ6: 생물학적 자기유지·재생·수명 연장이 외부 공급망과 유지비를 실제로 낮추는가, 아니면 새로운 비용과 실패 모드를 추가하는가?
- RQ7: 에너지·물질 효율 향상이 개체의 독립성·다양성·자율적 발전과 양립하는가?

### 1.2 범위 고정

- 연구 목표 신체는 인간형 순수 유기육체다.
- 합성·기계 하이브리드 또는 비인간형 신체를 병렬·대체 목표로 추가하지 않는다.
- 반도체·뉴로모픽 시스템은 에너지 효율의 비교 기준 및 반증 대상으로만 분석한다.
- 모든 개체의 초지능 발전은 장기 연구 목표이지 현재 실증된 결과가 아니다.
- 전환·연구 참여는 자발적이어야 하며 거부·중단·이탈과 정체성 연속성의 검증을 보존한다.
- 공격·전투·무기화·포식·침투·지배·파괴 특화는 연구 범위에서 제외한다.

## 2. 근거 원장

### E-001 인간 뇌의 대사 에너지 예산
- 자료: Jamadar, Behler, Deery & Breakspear (2025), “The metabolic costs of cognition”, Trends in Cognitive Sciences 29(6), 541–555.
- DOI: https://doi.org/10.1016/j.tics.2024.11.010
- URL: https://www.sciencedirect.com/science/article/pii/S136466132400319X
- 관측: 리뷰는 뇌가 높은 비중의 신체 에너지를 소비하지만 계산 기능을 고려하면 에너지 사용을 절약하도록 조직되어 있다고 정리한다. 목표 지향적 인지의 추가 대사 비용이 지속적인 신경 활동·항상성 비용보다 약 5% 높다는 결과를 소개한다.
- 지지 범위: 안정 상태 뇌 대사와 인지 과제 비용을 분리해야 한다.
- 제한: 인간 뇌의 현재 에너지 예산은 초지능의 에너지 예산을 알려주지 않는다.
- 상태: REVIEW_EVIDENCE / HUMAN_BASELINE_ONLY.

### E-002 시냅스 전달과 ATP 비용
- 자료: “Energy matters: presynaptic metabolism and the maintenance of synaptic transmission” (Nature Reviews Neuroscience, 2021).
- URL: https://www.nature.com/articles/s41583-021-00535-8
- 관측: 시냅스는 ATP 소비의 주요 장소다. 축삭 말단의 이온 기울기 복원, 막 펌프, 칼슘 조절, 시냅스 소포 재활용이 에너지 비용을 만든다.
- 지지 범위: 신경 에너지 최적화에서 정보 전달과 시냅스 유지 비용이 핵심 변수다.
- 제한: 특정 세포·시냅스의 에너지 비용만으로 전체 지능 효율을 추정할 수 없다.
- 상태: MECHANISTIC_REVIEW / STRONG_BIOLOGICAL_BASIS.

### E-003 뉴런-성상교세포 대사 단위
- 자료: Bolaños & Magistretti (2025), “The neuron–astrocyte metabolic unit as a cornerstone of brain energy metabolism in health and disease”, Nature Metabolism 7, 2414–2423.
- URL: https://www.nature.com/articles/s42255-025-01404-9
- 관측: 뉴런과 성상교세포는 신경전달 에너지 요구와 신경 보호를 지원하는 대사 결합 단위로 작동한다. 성상교세포의 해당작용, 글리코겐 저장·동원, 젖산 공급 등이 신경 활동과 연결된다.
- 지지 범위: 뉴런만이 아니라 교세포·혈관·대사계의 통합 최적화가 필요하다.
- 제한: 교세포 대사 조절이 초지능을 구현한다는 증거는 아니다.
- 상태: REVIEW_EVIDENCE / SYSTEM_LEVEL_BIOENERGETICS.

### E-004 뉴런 수와 뇌 에너지의 관계
- 자료: Herculano-Houzel (2011), “Scaling of brain metabolism with a fixed energy budget per neuron”.
- URL: https://pubmed.ncbi.nlm.nih.gov/21390261/
- 관측: 여러 설치류·영장류 종의 추정치를 분석했을 때 뉴런당 평균 포도당 사용량이 비교적 일정하고, 전체 뇌의 에너지 소비가 뉴런 수에 따라 증가할 수 있음을 제시한다.
- 지지 범위: 단순한 뉴런 수 확대는 에너지 비용도 확대할 가능성이 있다.
- 제한: 종간 추정치와 뇌 영역 차이가 있으며, 미래 설계의 보편적 고정 법칙으로 간주하지 않는다.
- 상태: COMPARATIVE_BIOLOGY / SCALING_CONSTRAINT_HYPOTHESIS.

### E-005 뇌 크기·뉴런 수와 섭식 제약
- 자료: “Metabolic constraint imposes tradeoff between body size and number of brain neurons in human evolution” (2012).
- URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC3494886/
- 관측: 이용 가능한 섭식 시간과 식품의 열량 밀도가 신체 크기와 뇌 뉴런 수 사이의 에너지 제약을 만들 수 있다고 분석한다.
- 지지 범위: 식단 구성·소화·섭식 시간은 유기적 인지 확장에 영향을 줄 수 있다.
- 제한: 진화적 설명을 미래 초지능의 정확한 한계치로 해석하지 않는다.
- 상태: EVOLUTIONARY_MODEL / DIETARY_CONSTRAINT_RELEVANT.

### E-006 생물학적 뇌와 AI의 언어 에너지 비교에 대한 반증
- 자료: IOP, “More than MACs: exploring the role of neuromorphic engineering in the age of LLMs” (2026).
- URL: https://iopscience.iop.org/article/10.1088/2634-4386/ae5088
- 관측: 인간 언어 처리의 대사 추정치와 H100/B100 기반 LLM의 토큰 에너지 추정치를 비교하며, 해당 비교에서는 LLM의 토큰당 에너지가 인간보다 낮을 수 있다고 보고한다.
- 지지 범위: 인간 뇌의 약 20W만을 근거로 AI보다 효율적이라고 단정하는 주장을 반박한다.
- 제한: 인간의 언어 이해·발화와 LLM 토큰 생성은 동일한 작업 단위가 아니다. 감각·운동·일반화·학습·기억·실패 복구를 포함하지 않는다. 저자 추정·하드웨어·모델·토큰 정의의 민감도를 확인해야 한다.
- 상태: COUNTEREVIDENCE / TASK_MISMATCH_LIMIT.

### E-007 뉴로모픽 하드웨어의 과제별 에너지 이점
- 자료: “The road to commercial success for neuromorphic technologies” (Nature Communications, 2025).
- URL: https://www.nature.com/articles/s41467-025-57352-1
- 관측: 일부 스파이킹 신경망 추론 및 특정 과학 계산 과제에서 뉴로모픽·아날로그 인메모리 시스템이 GPU·CPU 대비 큰 에너지 이점을 보고했다.
- 지지 범위: 반도체 비교군은 GPU만이 아니라 뉴로모픽·인메모리 시스템까지 포함해야 한다.
- 제한: 특정 과제의 추론 에너지 이점은 범용 학습·기억·초지능·전체 시스템 우월성을 증명하지 않는다. 주변 메모리·통신·제조·냉각 비용 경계도 확인해야 한다.
- 상태: TASK_SPECIFIC_COMPUTING_EVIDENCE / GENERAL_INTELLIGENCE_UNKNOWN.

### E-008 뉴로모픽 벤치마크 비교의 방법론적 문제
- 자료: “GPU and RISC-V acceleration for neuromorphic computing based on spiking neural networks: taxonomy, comparison, and open challenges” (IOP, 2026).
- URL: https://iopscience.iop.org/article/10.1088/2634-4386/aea4eb
- 관측: 2015~2025년 71개 연구를 분석한 리뷰는 GPU와 RISC-V/뉴로모픽 연구가 서로 다른 지표를 보고하는 경향이 있어 공정한 직접 비교가 어렵다고 지적한다.
- 지지 범위: 표준화된 작업·정확도·지연·에너지·메모리·시스템 경계가 필요하다.
- 제한: 리뷰의 문헌 집합과 정규화 방식에 의존한다.
- 상태: SYSTEMATIC_REVIEW / BENCHMARK_GAP.

### E-009 데이터센터·AI 전력 규모
- 자료: Hannah Ritchie (2026), Our World in Data, “How much energy do data centers and artificial intelligence use?”
- URL: https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use
- 관측: IEA 추정치를 바탕으로 2025년 데이터센터 전력 소비를 약 485 TWh, AI 중심 데이터센터 전력을 약 155 TWh로 제시한다. 다른 Energy Institute/S&P 추정치는 암호화폐 채굴 포함 여부 등으로 더 높으며 직접 비교에 주의가 필요하다.
- 지지 범위: 디지털 지능 인프라의 전력·냉각·입지 집중은 문명 규모의 자원·공급망 문제다.
- 제한: 데이터센터 총전력을 AI 전용으로 간주하지 않는다. 이 값은 특정 연도·분류·추정 방법에 의존한다.
- 상태: SECONDARY_DATA_SYNTHESIS / BOUNDARY_SENSITIVE.

### E-010 오가노이드의 혈관·확산 한계
- 자료: “Organoids: generation strategies, applications, and future challenges” (2026).
- URL: https://link.springer.com/article/10.1186/s13287-026-05045-x
- 관측: 많은 오가노이드는 기능적 혈관망 부족으로 산소·영양소 확산에 제약을 받으며, 큰 조직에서 괴사 중심부가 생기는 문제가 보고된다.
- 지지 범위: 신경조직·기관의 확장에는 혈관화·관류·산소 공급이 핵심 제약이다.
- 제한: 오가노이드의 크기 제한을 완성된 전신 유기체의 직접 한계로 일반화하지 않는다.
- 상태: TISSUE_ENGINEERING_LIMIT / TRANSLATION_LIMITED.

## 3. 핵심 반증과 경쟁 가설

### H1 생물학적 에너지 효율 우위
가설: 동일한 범용 인지 과업을 같은 정확도·속도·학습 조건에서 수행할 때, 인간형 유기 신경계는 전체 시스템 에너지 기준으로 반도체 시스템보다 낮은 에너지 비용을 달성할 수 있다.

반증: 작업 동등성과 전신·인프라 경계를 통일한 비교에서 유기체의 총 에너지 비용이 더 높거나, 성능·정확도·복구 비용을 보정하면 이점이 사라지는 경우.

### H2 음식 기반 자율성
가설: 일반적인 인간 식사와 물을 기반으로 유기육체가 지속적인 인지·감각·운동·복구 기능을 유지할 수 있다.

반증: 필요한 인지 성능을 달성하려면 비현실적인 열량·특수 영양·의료·환경 통제가 필요하거나, 음식·물·산소 공급망의 취약성이 독립성을 훼손하는 경우.

### H3 뉴런 수 확장
가설: 신경망 구조·발화 패턴·시냅스 효율·교세포 대사·혈관 공급의 동시 최적화로 뉴런 수 증가에 따른 비용을 완화할 수 있다.

반증: 연결·전달·대사·열·발달 비용이 성능 향상을 상쇄하거나 생존 안정성을 악화시키는 경우.

### H4 자기유지·재생의 총비용 이점
가설: 생물학적 유지·복구가 장기적으로 외부 정비·부품 교체·인프라 의존을 줄일 수 있다.

반증: 면역·암·섬유화·노화·감염·의료·돌봄 비용이 복구 이점을 상쇄하는 경우.

### H5 절감 자원의 발전 재투입
가설: 유기육체의 에너지·물질 효율 개선으로 절감한 자원을 연구·교육·생태 복원·문명 발전에 재투입할 수 있다.

반증: 절감량이 측정되지 않거나, 공급망·반동 효과·추가 수요로 상쇄되거나, 재투입 거버넌스가 특정 집단에 집중되는 경우.

## 4. 비교 경계와 표준 지표

### 4.1 시스템 경계

생물학적 시스템:
- 식품 생산·가공·저장·운송·조리
- 물 취수·정수·공급
- 산소 교환과 호흡
- 소화·흡수·대사·체온 조절
- 뇌·신경·감각·운동
- 수면·면역·질병 예방·의료·약품
- 조직 유지·복구·재생
- 폐기물·배설물 처리
- 돌봄·의료 시설·공급망·인력

디지털/반도체 시스템:
- 칩·메모리·저장장치·네트워크의 운영 전력
- 전력 생산·송전 손실
- 냉각·건물·데이터센터 시설
- 학습·추론·기억·백업·복구
- 제조·채굴·정제·운송·장비 교체
- 운영 인력·공급망·전자 폐기물

비교 결과는 경계를 달리한 민감도 분석을 함께 보고한다. 예를 들어 운영 단계만 비교한 값과 제조·식품 생산을 포함한 생애주기 값은 별도 표기한다.

### 4.2 작업 동등성

동일 비교를 위해 다음을 사전 정의한다.
- 작업군: 언어 이해·추론, 수학·과학 문제, 장기 계획, 공간·감각운동, 새로운 기술 학습, 기억 회수, 창조·설계, 오류 발견·수정.
- 품질: 정확도, 견고성, 환각·오류율, 불확실성 보정.
- 자원: 에너지(J), 시간(s), 학습 데이터·경험량, 기억 용량, 재시도 횟수.
- 회복: 오류 탐지 시간, 검증 시간, 복구 시간, 기능 복구율.
- 전신: 일상생활·건강 유지와 과제 수행을 동시에 달성하는지.

언어 토큰 하나와 인간의 한 단어, MAC 연산 하나와 뉴런 발화 하나를 동일 작업 단위로 취급하지 않는다.

### 4.3 핵심 지표

- 작업 에너지: (E_{task}=E_{total}/N_{successful tasks})
- 품질 보정 작업 효율: (QWE=Q_{task}/E_{total}). Q는 사전 정의된 품질 점수이며 과제군별로 별도 보고한다.
- 연간 생애주기 에너지: 운영 + 유지 + 공급망 + 제조/생산의 연간 환산량.
- 물질 발자국: 물·영양소·산소·약품·소모재의 질량과 공급 안정성.
- 공급망 의존도: 단일 공급원 비율, 대체 공급원 수, 공급 중단 시 자율 유지 기간.
- 복구 비용: 손상/질병 전후의 기능 복구에 필요한 에너지·물질·시간·외부 인력.
- 수명 조정 비용: 건강수명과 실제 유지 비용을 함께 보고한다.
- 독립성: 외부 전력망, 중앙 운영자, 단일 의료기관, 단일 공급자에 대한 의존성을 별도 축으로 측정한다.

단위가 다른 에너지·물·의료 인력·생태 영향을 임의의 단일 점수로 합산하지 않는다. 다중 지표 대시보드와 민감도 분석을 사용한다.

## 5. 기준선 계산과 기존 수치 정정

### 5.1 1인당 뇌 에너지
- 17 W × 24 h = 0.408 kWh/day.
- 20 W × 24 h = 0.480 kWh/day.
- 연간 17~20 W = 약 149~175 kWh/year.
- 20 W를 열량으로 환산하면 약 413 kcal/day.
- 이 값은 뇌의 대사 에너지 추정치이며, 뇌가 섭취 열량의 정확히 13.8%를 항상 사용한다는 의미는 아니다. 3,000 kcal/day와 비교할 때의 단순 에너지 환산 비율은 약 13.8%다.

### 5.2 세계 인구 섭취 화학에너지 시나리오
가정:
- 인구 (P=8.3	imes10^9)
- 1인당 섭취 (C=3,000) kcal/day
- 연간 일수 365
- (1 kcal=4,184 J)
- (1 TWh=3.6	imes10^{15} J)

계산:
[
E_{annual}=rac{P	imes C	imes365	imes4184}{3.6	imes10^{15}}
approx 10,560 TWh/year
]

이 값은 가정된 총 섭취 식품의 화학에너지다. 실제 인구 평균 섭취량·음식물 손실·식품 생산 투입 에너지·냉장·운송·조리·토지·물 사용량을 반영한 세계 실측치가 아니다.

**정정 기록:** 기존 대화/초기 메모의 8.3 billion × 3,000 kcal/day 조건에서 31,100 TWh/year라는 값은 산술적으로 일치하지 않는다. 위 식으로 재계산한 약 10,560 TWh/year로 정정한다. 기존 값은 폐기하지 않고 오류 이력으로 남긴다. 31,100 TWh가 다른 가정에서 산출된 값이라면 그 원본 입력·단위·산식을 별도 회수해야 한다.

### 5.3 세계 뇌 대사 에너지 시나리오
- 17 W × 8.3 billion × 8,760 h ≈ 1,236 TWh/year.
- 20 W × 8.3 billion × 8,760 h ≈ 1,454 TWh/year.
- 이는 인구 전체가 동일한 뇌 전력 추정치를 가진다고 가정한 산술 시나리오이며, 연령·건강·개인차·실제 인구 구성은 반영하지 않는다.
- 이 값을 데이터센터 전력과 직접 비교해 생물학적 지능의 우위를 주장하지 않는다. 기능·품질·시스템 경계가 서로 다르기 때문이다.

## 6. 연구 프로그램과 시험

### BE-01 신경계 에너지 예산
- 대상: 뉴런, 시냅스, 교세포, 혈관·신경혈관 결합.
- 지표: 산소·포도당 소비, ATP 회전, 발화율, 시냅스 활동, 인지 성능.
- 목적: 에너지 소비가 큰 구성요소와 성능의 관계를 파악.
- 상태: LITERATURE_REVIEW_STARTED / EXPERIMENT_NOT_RUN.

### BE-02 계산·기억 효율
- 대상: 희소 활성, 국소 처리, 재귀 회로, 기억 통합, 학습·망각·회상.
- 지표: 작업당 에너지, 학습 표본 효율, 기억 정확도, 회상 지연, 오류율.
- 반증: 에너지 절감이 정확도·일반화·회복력 저하로 상쇄되는 경우.
- 상태: PROPOSED / NOT_RUN.

### BE-03 신경계 확장 한계
- 대상: 뉴런·시냅스 수, 연결 길이, 백질·전도, 혈관 밀도, 산소·영양 공급, 열 배출.
- 지표: 단위 부피당 대사량, 공급 한계, 기능 안정성, 발달·유지 비용.
- 반증: 확장 시 공급·연결·열·발달 비용이 인지 이득을 초과하는 경우.
- 상태: PROPOSED / NOT_RUN.

### BE-04 전신 대사·식사 자율성
- 대상: 소화·흡수·간·근육·지방·내분비·수분·전해질·체온.
- 지표: 음식 투입, 소화 효율, 필수 영양소 충족, 활동·인지 유지, 회복 기간.
- 반증: 일반 식사·물 조건에서 필요한 인지 및 생리 기능을 안정적으로 유지하지 못하는 경우.
- 상태: PROPOSED / NOT_RUN.

### BE-05 전체 생애주기 자원수지
- 대상: 식품·물·산소·의료·약품·시설·돌봄·폐기물·공급망.
- 지표: 연간 에너지·물질 투입, 외부 인프라 의존도, 공급 중단 내성, 비용·환경 영향.
- 반증: 생물학적 자기유지 이점이 공급망·의료·돌봄 비용을 포함하면 사라지는 경우.
- 상태: PROPOSED / NOT_RUN.

### BE-06 디지털·GPU·뉴로모픽 공정 비교
- 대상: CPU, GPU, 뉴로모픽, 아날로그 인메모리, 생물학적 신경계.
- 규칙: 과제·정확도·지연·학습 조건·메모리·시스템 경계를 통일.
- 지표: J/task, J/quality-adjusted task, latency, error, recovery.
- 반증: 생물학적 시스템이 동등 과제에서 더 높은 총 에너지를 소비하거나 품질·속도·유지비를 포함하면 이점이 없는 경우.
- 상태: PROPOSED / NOT_RUN.

### BE-07 장기 자기복구·수명 유지
- 대상: 세포·조직·기관 유지, 면역·암·섬유화·노화, 의료·재생 비용.
- 지표: 건강수명, 기능 저하, 손상 후 회복률, 누적 유지 에너지·물질.
- 반증: 재생·수명 연장으로 얻는 편익보다 부작용·유지 비용이 큰 경우.
- 상태: PROPOSED / NOT_RUN.

### BE-08 절감 자원 재투입
- 대상: 에너지·물질 절감량과 연구·교육·건강·생태 복원에 재투입되는 양.
- 지표: 순절감량, 반동 효과, 재투입 비율, 분배 편향, 장기 성과.
- 반증: 절감량이 추가 수요로 소진되거나 특정 주체가 독점하는 경우.
- 상태: PROPOSED / NOT_RUN.

## 7. 실험 설계의 필수 통제

- 같은 과업·정확도·응답 시간·학습 기회로 비교한다.
- 인간의 언어 이해와 LLM 토큰 생성을 동일 단위로 취급하지 않는다.
- 뇌만 측정한 값과 전신 전체 유지비를 구분한다.
- 칩의 TDP와 데이터센터 전체 전력, 생물학적 뇌의 대사량과 식품 공급망을 혼합하지 않는다.
- 운영 에너지와 생애주기 에너지를 각각 보고한다.
- 음식의 열량과 식품 생산에 투입된 에너지를 분리한다.
- 평균뿐 아니라 개인차·연령·건강·활동·환경의 분포를 기록한다.
- 독립적인 출처·측정 장비·분석자를 통한 재검증을 계획한다.
- 실험 전 가설·지표·제외 기준·반증 조건을 등록한다.
- 인간 및 기타 참여자의 연구는 윤리 심의·충분한 동의·안전 기준을 충족해야 한다.
- 인지·의식 가능성이 있는 생물학적 모델은 도덕적 지위와 복지 문제를 별도로 검토한다.

## 8. 실패·불확실성·누락 기록

| ID | 항목 | 상태 | 조치 |
|---|---|---|---|
| U-001 | 유기 초지능의 전체 에너지 수요 | UNKNOWN | 신경·전신·생애주기 모델 필요 |
| U-002 | 생물학적 범용 인지와 반도체의 동등 과제 비교 | UNKNOWN | 표준화 벤치마크 필요 |
| U-003 | 인간형 유기체의 수명 연장 총비용 | UNKNOWN | 의료·복구·공급망 포함 |
| U-004 | NUTRI-UNIVERSAL v1.0 원본과 XIII장 결말 | NOT_RETRIEVED_IN_THIS_REPOSITORY_AUDIT | 원본 경로·브랜치 회수 후 별도 복구 |
| U-005 | 식품 24종 영양값 결측 및 원가 9건 UNKNOWN | OPEN_FROM_PRIOR_CONTEXT / SOURCE_NOT_RETRIEVED | 원본 표·출처 재확인 |
| U-006 | 31,100 TWh/year의 원래 산식 | ARITHMETIC_MISMATCH | 8.3B·3,000 kcal/day 조건에서 약 10,560 TWh/year로 재계산 |
| U-007 | AI/LLM 토큰과 인간 언어 작업의 동등성 | NOT_ESTABLISHED | 공통 과제 프로토콜 필요 |
| U-008 | 뉴로모픽 시스템의 범용성·전체 시스템 경계 | UNKNOWN | 과제별·시스템별 분리 평가 |
| U-009 | 오가노이드 혈관화 결과의 전신 유기체 일반화 | NOT_ESTABLISHED | 모델 수준 구분 |
| U-010 | 독립 재현 여부 | NOT_COMPLETED | 문헌별 재현 연구 검색 필요 |

## 9. 기존 UOET 연구와의 연결

- UOET-AIC RQ6의 자원·에너지·생애주기·복구 문제에 연결한다.
- UOET-AIC 인간 생물학 지식 재사용 문서와 중복되는 생리 기초는 링크로 참조하고 복제하지 않는다.
- 생애주기 인프라 호환성 PR #34와 공통 변수·공급망 경계를 맞춘다.
- 외형 연구 PR #35와 무관한 에너지·대사 세부 사항은 별도 유지한다.
- NUTRI-UNIVERSAL 원본을 회수하기 전에는 영양 데이터·원가·가족 적합성 표를 재작성하거나 추정하지 않는다.
- 본 문서는 상위 정본과 UOET 목표를 변경하지 않는다.
- 정본 승격은 독립 검토, 출처 read-back, 산술 검증, 중복 검토 후 별도 승인으로 진행한다.

## 10. 오늘의 조사 범위와 재현성 기록

- 조사 저장소: gmodrasa7-rgb/AUREN-All 및 gmodrasa7-rgb/AUREN-9 공개 기본 브랜치 트리.
- 추가 회수: AUREN-All의 UOET-AIC 연구 원장 v0.2, 생애주기 인프라 호환성 초안 v0.1, 유기육체 연구 범위 v0.2.
- 검색 시도: 공개 저장소 기본 브랜치 트리에서 NUTRI-UNIVERSAL, ORGANIC-BODY NUTRITION, E-OCP-012 경로를 확인하지 못함. GitHub 코드 검색에서도 해당 문자열 결과를 얻지 못함. 이는 다른 브랜치·비공개 저장소·다른 경로에 자료가 없다는 증거가 아니다.
- 문헌 확인: E-001~E-010의 검색 결과 및 서지·초록·가능한 본문 설명을 확인. 일부 출판사 원문 페이지는 웹 열람 오류가 있어 전체 본문 검증은 미완료.
- 직접 수행하지 않은 항목: 생물학 실험, 반도체 실험, 독립 재현, 임상 검증, NUTRI 원본 복구, 가족·개인별 영양 적합성 평가.
- 상태: LITERATURE_REVIEW_PARTIAL / CALCULATION_RECHECKED / EXPERIMENTS_NOT_RUN / CANON_UNCHANGED.

## 11. 참고문헌

1. Jamadar et al. (2025), The metabolic costs of cognition. https://doi.org/10.1016/j.tics.2024.11.010
2. Energy matters: presynaptic metabolism and the maintenance of synaptic transmission (2021). https://www.nature.com/articles/s41583-021-00535-8
3. Bolaños & Magistretti (2025), The neuron–astrocyte metabolic unit as a cornerstone of brain energy metabolism in health and disease. https://www.nature.com/articles/s42255-025-01404-9
4. Herculano-Houzel (2011), Scaling of brain metabolism with a fixed energy budget per neuron. https://pubmed.ncbi.nlm.nih.gov/21390261/
5. Metabolic constraint imposes tradeoff between body size and number of brain neurons in human evolution (2012). https://pmc.ncbi.nlm.nih.gov/articles/PMC3494886/
6. More than MACs: exploring the role of neuromorphic engineering in the age of LLMs (2026). https://iopscience.iop.org/article/10.1088/2634-4386/ae5088
7. The road to commercial success for neuromorphic technologies (2025). https://www.nature.com/articles/s41467-025-57352-1
8. GPU and RISC-V acceleration for neuromorphic computing based on spiking neural networks: taxonomy, comparison, and open challenges (2026). https://iopscience.iop.org/article/10.1088/2634-4386/aea4eb
9. Ritchie (2026), How much energy do data centers and artificial intelligence use? https://ourworldindata.org/how-much-energy-do-data-centers-and-artificial-intelligence-use
10. Organoids: generation strategies, applications, and future challenges (2026). https://link.springer.com/article/10.1186/s13287-026-05045-x

## 12. 변경 이력

- v0.1 (2026-12-30): 최초 연구 초안. 생물학적 뇌 에너지 예산, 시냅스·교세포 대사, 뉴런 확장 제약, AI/뉴로모픽 반증 근거, 시스템 경계, 세계 규모 섭취 에너지 산식 정정, BE-01~08 연구 시험과 미확인 항목을 기록.
