# UOET 의존성 그래프 감사 — 공개 세포배양 배지 공급망 사례 v0.1

- 작성일: 2026-12-30
- 상위 감사: [UOET_DEPENDENCY_GRAPH_AUDIT_v0.1_KO.md](./UOET_DEPENDENCY_GRAPH_AUDIT_v0.1_KO.md)
- 상태: PARTIAL — 공개된 제조 네트워크와 공급자 관리 원칙 일부 확인
- 범위: 상업용 세포배양 배지 제조 네트워크의 공개 공급망 정보
- 제외: 특정 제품의 비공개 원료명·공급사, 실제 계약·소유관계, 공급 점유율, 실험실 제조 절차, 임상 적용 적합성
- 증거 기준: 기업의 공식 자료는 해당 기업이 공개한 운영 사실로만 취급한다. 홍보상 회복력 주장은 독립 검증된 성능으로 간주하지 않는다.

## 1. 질문과 사례 선택

**질문:** 여러 지역에 배지 생산시설을 두면 원료 공급과 품질관리까지 독립적인 대체 경로가 확보되는가?

세포배양 배지는 세포 성장·생산성·제품 품질에 영향을 주며, 화학적으로 정의된 배지는 120개가 넘는 개별 성분을 포함할 수 있다. 원료 변동이 세포 성능과 최종 분자의 품질 속성에 영향을 줄 수 있다는 기술 자료가 공개되어 있다. 따라서 이 사례는 UOET의 세포·조직 제조 기능 중 원료·배지 계층을 제한적으로 관찰하기에 적합하다. 다만 세포배양 배지 공급망은 유기육체의 영양·대사·생명유지 전체와 동일하지 않다.

## 2. 확인된 공개 사실

### 2.1 Merck / MilliporeSigma 제조 네트워크

공식 네트워크 자료는 다음을 공개한다.

- 건조 분말 배지 생산 거점: 미국 Lenexa, 영국 Irvine, 독일 Darmstadt, 중국 Nantong, 대한민국 Daejeon.
- 액상 배지 생산 거점: 미국 St. Louis, 영국 Irvine, 중국 Nantong, 대한민국 Daejeon.
- 건조 분말 생산은 11개 GMP 제조 라인으로 설명되며, 각 지역 생산시설은 공통 핵심 제조기술과 공정 체계를 사용한다.
- 모든 사이트에 단일 글로벌 승인 원료 공급자 목록과 자격평가 접근법을 적용한다고 명시한다.
- 대전 시설은 동일한 글로벌 승인 공급자 목록을 사용할 예정이라고 별도 한국어 페이지에 명시되어 있다.
- Merck는 일부 적합 목적 원료를 자체 개발·제조하며, 예시로 세포배양용 poloxamer, 저철 불순물 염류, 변형 아미노산을 공개한다. 나머지는 엄격히 심사한 외부 조달 원료를 사용한다고 설명한다.

**해석:** 지역별 완제품 생산시설은 물류·생산능력 측면의 중복을 제공할 수 있다. 그러나 단일 글로벌 승인 공급자 목록과 공통 원료·공정 체계는 상류 원료 공급의 독립성이 자동 확보되지 않음을 보여준다. 이것은 공통 공급자 의존 가능성을 나타내는 구조적 단서이지, 실제 특정 공급자 한 곳에 대한 집중이나 장애 발생을 입증하지 않는다.

### 2.2 Cytiva 제조 네트워크

Cytiva의 2024년 3월 28일 서명된 공식 적합성 문서는 세포배양 제품의 제조 거점 네 곳을 공개한다.

- Logan, Utah, USA: 동물 혈청·배지·버퍼·공정 액체
- Pasching, Austria: 동물유래성분 배제(ADCF) 배지·버퍼·공정 액체
- Singapore: ADCF 분말 배지
- Tauranga, New Zealand: 동물 혈청

같은 문서는 원료가 승인 공급자로부터 조달되고 사용 전 적격성 평가와 입고 검사를 거친다고 밝힌다. 개별 원료 공급자와 상위 공급망은 이 문서에 공개되어 있지 않다. 또한 해당 제품은 추가 제조 또는 연구용이며 진단·치료용이 아니고, 사람이나 동물에 직접 투여할 용도가 아니라고 명시한다.

**해석:** 복수 국가의 제조 거점은 확인되지만, 공급자 명단과 원료의 2·3차 계층이 공개되지 않아 제조 거점 간 상류 독립성은 판정할 수 없다.

### 2.3 Thermo Fisher Scientific 제조 네트워크

Thermo Fisher는 미국 뉴욕주 Grand Island 시설에서 분말·액상·AGT 세포배양 배지를 제조한다고 공개한다. 별도 OEM 서비스 자료는 세포배양 배지·보충제·시약·버퍼 등의 위탁생산 고객이 Thermo Fisher의 원료 공급자 구매력을 활용할 수 있다고 설명한다.

**해석:** 대규모 제조 거점과 원료 조달 네트워크의 존재는 확인되지만, 개별 원료 공급자·공급 점유율·타 제조사와의 공급자 중복 여부는 공개 자료로 확인되지 않는다.

## 3. 증거 기반 노드와 간선

| ID | 노드 또는 간선 | 관측 내용 | 증거 상태 |
|---|---|---|---|
| CC-N01 | Merck 지역별 건조 분말 배지 제조 | 5개 국가/지역의 제조 거점 공개 | OBSERVED_PUBLIC |
| CC-N02 | Merck 지역별 액상 배지 제조 | 미국·영국·중국·한국 거점 공개 | OBSERVED_PUBLIC |
| CC-N03 | Merck 글로벌 원료 공급자 관리 | 모든 사이트에 단일 글로벌 승인 공급자 목록 적용 | OBSERVED_PUBLIC |
| CC-N04 | Merck 자체 제조 원료 | poloxamer, 저철 염류, 변형 아미노산 예시 공개 | OBSERVED_PUBLIC |
| CC-N05 | Merck 외부 조달 원료 | 심사된 외부 조달 원료 사용은 확인, 공급자 신원은 미공개 | PARTIAL |
| CC-N06 | Cytiva 제조 거점 | 4개 거점과 제품군 공개 | OBSERVED_PUBLIC |
| CC-N07 | Cytiva 승인 공급자 체계 | 승인 공급자·사전 적격성 평가·입고검사 공개 | OBSERVED_PUBLIC |
| CC-N08 | Cytiva 원료 상위 계층 | 개별 공급자·원산지·2·3차 공급망 미공개 | UNKNOWN |
| CC-N09 | Thermo Fisher Grand Island | 분말·액상·AGT 배지 제조 역량 공개 | OBSERVED_PUBLIC |
| CC-N10 | Thermo Fisher OEM 원료 조달 | 고객이 Thermo의 원료 공급자 구매력을 활용할 수 있다고 공개 | OBSERVED_PUBLIC |
| CC-N11 | 제조사 간 공급자 중복 | 공개 자료로 대조 불가 | UNKNOWN |

### 관측된 관계

- CC-N03 → Merck 지역 제조 사이트: **공통 글로벌 공급자 승인·자격평가 체계** (OBSERVED_PUBLIC)
- CC-N04 → Merck 배지 제조: **일부 원료의 내부 제조** (OBSERVED_PUBLIC)
- 외부 원료 공급자 → Merck 제조 사이트: 공급관계는 존재하나 개별 공급자·공급 비중은 UNKNOWN
- CC-N07 → Cytiva 제조 사이트: **승인 공급자 기반 조달·입고 검사** (OBSERVED_PUBLIC)
- 외부 원료 공급자 → Cytiva 제조 사이트: 개별 공급자·공급 비중은 UNKNOWN
- Thermo 원료 공급자 네트워크 → OEM 제조 서비스: 구매력 활용 관계는 공개되나 실제 공급자·공통 공급원은 UNKNOWN

**중요:** 서로 다른 회사가 같은 상류 공급자를 공유한다고 확인한 자료는 아직 없다. 따라서 Merck·Cytiva·Thermo Fisher의 공급자 중복이나 시장 집중도를 사실로 표시하지 않는다.

## 4. 반증 가설 및 시험 설계

- H1 — 지역 제조 중복은 공급 중단 시 대체 생산을 가능하게 한다.
  - 반증 자료: 다른 사이트로 생산 이전할 때 원료·공정·품질 비교시험·규제 승인·운송 때문에 장기간 공급이 중단되는 기록.
- H2 — 공통 글로벌 승인 공급자 목록은 품질 일관성을 높이지만 상류 공통 원인 위험을 남길 수 있다.
  - 반증 자료: 승인 공급자들이 원료 원산지·전구체·에너지·제조지역·물류 경로에서 충분히 독립적이라는 검증된 자료.
- H3 — 자체 원료 제조는 일부 외부 의존성을 줄인다.
  - 반증 자료: 자체 제조 원료의 전구체·장비·에너지·공정 지식이 단일 외부 공급원에 종속된다는 자료.
- H4 — 제조사 간 경쟁은 공급망 독립성을 제공한다.
  - 반증 자료: 주요 제조사들이 동일한 원료 생산자·정제업체·핵심 부품·운송 회랑에 집중적으로 의존한다는 원자료. 현재는 UNKNOWN.

### 다음 자료 요청 대상

1. 제품별 원료 명세 또는 품질 문서(공개 가능한 범위).
2. 주요 원료의 제조사·원산국·제조시설·유통업체 구분.
3. 원료 공급자와 상위 전구체 공급자의 2·3차 계층.
4. 사이트 간 원료 공급자 중복 및 실제 대체 승인 소요기간.
5. 공급 중단 시 재고 일수, 생산 전환 시간, 품질 재검증 시간.
6. 공급자 실소유·생산시설·지역·전력·물류 공통 의존성.

## 5. 현재 판정

- 지역별 배지 제조시설이 존재한다는 주장: **PASS — 공개된 제조사 자료의 범위 내에서만**.
- 제조사 내부의 공통 원료 공급자 관리 체계가 존재한다는 주장: **PASS — Merck의 공개 자료 범위 내에서만**.
- 지역별 완제품 제조시설이 독립적인 상류 원료 공급망을 가진다는 주장: **INDETERMINATE**.
- 제조사 간 동일 공급자 또는 공통 원료원 집중이 존재한다는 주장: **NOT_ESTABLISHED**.
- 공급자 집중도·HHI·유효 독립 공급자 수: **NOT_RUN**.
- 실제 공급 중단·대체 생산·복구시간 시험: **NOT_RUN**.
- 이 사례가 UOET 전체의 공급망 구조를 대표한다는 주장: **기각 — 외적 타당성 없음**.

**요약 판정:** 제조시설의 지역 분산은 확인되지만, 상류 원료의 독립성은 확인되지 않았다. 특히 Merck가 모든 지역 사이트에 단일 글로벌 승인 원료 공급자 목록을 적용한다고 공개한 점은 '공장 수 = 독립 공급 경로 수'라는 가정을 반증한다. 다만 실제 공통 공급자·단일 실패점·장애 가능성을 확정하려면 비공개 공급자·원산지·공급량 자료가 필요하다.

## 6. 출처 원장

1. Merck, “Building Regional Cell Culture Media Supply Chains,” 공식 기술 자료. 제조 사이트, 라인, 공통 원료 공급자 목록. https://www.merckmillipore.com/AM/en/technical-documents/technical-article/pharmaceutical-and-biopharmaceutical-manufacturing/viral-vector-upstream-processing/building-regional-cell-culture-media-supply-chains
2. Merck Korea, “Ensuring Supply Chain Security for Biopharma Production,” 공식 자료. 대전 시설과 단일 글로벌 승인 원료 공급자 목록. https://www.merckmillipore.com/KR/en/campaigns/boosting-supply-security
3. Merck Korea, “Custom Solutions for Cell Culture,” 공식 자료. 내부 제조 원료 및 외부 조달 원료 관리. https://www.merckmillipore.com/KR/en/services/custom-products/custom-gmp-cell-culture-products
4. Cytiva, “Compliance statement for cell culture products,” 2024-03-28 서명 공식 문서. 제조 거점 및 승인 공급자 관리. https://cdn.cytivalifesciences.com/api/public/content/digi-51663-pdf
5. Thermo Fisher Scientific, “Bioprocessing Grand Island, NY Facility,” 공식 시설 자료. https://www.thermofisher.com/kr/en/home/bioprocessing/about/facility-tours/grand-island.html
6. Thermo Fisher Scientific, “OEM Services for Single-Use Products & Media,” 공식 자료. 원료 공급자 구매력 활용. https://www.thermofisher.com/us/en/home/about-us/partnering-licensing/oem-commercial-supply/oem-services-single-use-media.html
7. Cytiva, “Understanding And Controlling Raw Material Variation In Cell Culture Media,” 기술 백서. 배지 성분 복잡성·원료 변동·품질 영향. https://www.cellandgene.com/doc/understanding-and-controlling-raw-material-variation-in-cell-culture-media-0001

- 자료 확인일: 2026-12-30
- 자료 성격: 제조사 공식 자료 및 제조사 기술 백서. 독립 현장감사·계약서·공급자 원장과 구분한다.
- 인용 문헌은 공급망 구조의 공개 단서이며, 독립성·복구성능에 대한 제3자 인증으로 취급하지 않는다.
