# UOET 공급망 계층 추적 및 공통 원인 시험 설계 v0.1

- 작성일: 2026-12-30
- 상위 기록: `UOET_DEPENDENCY_GRAPH_AUDIT_v0.1_KO.md`
- 사례: 세포배양 배지 원료 공급망
- 판정: 공개 자료 기반 계층 모델 PARTIAL, 실제 업체별 n-2/n-3 연결 NOT_ESTABLISHED
- 주의: 아래의 n-1/n-2/n-3은 공급망 계층을 나타내는 분석 표기이며, 특정 회사의 실제 거래관계를 단정하지 않는다.

## 1. 이번 단계의 핵심 결과

공급망 독립성은 제조사·공장·유통사 이름의 개수가 아니라 **서로 다른 상류 생산원까지 실제로 분리된 경로의 수**로 평가해야 한다.

공개된 산업 설명에서 세포배양 배지 공급망은 다음처럼 표현된다.

`n-3 천연자원·회수·합성 원료원 → n-2 화학 원료 제조사 → n-1 배지·피드 제조사 → n 세포·유전자치료 제조 공정`

실제 경로는 더 복잡하다. n-1 공급자가 n-2 화학 공급자 역할을 겸하거나, 유통업체가 제조사가 아닌 채 CoA를 발행하거나, 브로커·하위 공급자를 통해 재포장·재라벨링할 수 있다. 이 경우 명목상 공급자 수는 독립 생산원의 수를 과대평가할 수 있다.

출처: BioProcess Online / Cell & Gene, “Understanding And Controlling Raw Material Variation In Cell Culture Media.” https://www.bioprocessonline.com/doc/understanding-and-controlling-raw-material-variation-in-cell-culture-media-0001

## 2. 업체별 공개 근거를 계층별로 분리

| 계층 | 공개 근거 | 확인된 것 | 미확인 |
|---|---|---|---|
| n: 사용자 공정 | 세포·유전자치료 제조 공정에 배지·피드 사용 | 배지 공급망의 수요측 구조 | 특정 UOET 공정의 요구량·규격 |
| n-1: 배지 제조사 | Merck, Cytiva, Thermo Fisher, FUJIFILM Biosciences 공개 자료 | 제조시설, 품질관리, 공급자 자격평가 정책 | 제조사별 제품의 원료별 실제 공급자·물량 |
| n-2: 화학 원료 제조사 | 산업 기술자료의 화학 공급자 계층 설명 | 배지 제조사가 복수 화학 성분을 외부 조달할 수 있음 | 실제 업체명, 제조시설, 상위 원료원 |
| n-3: 천연자원·회수·합성 | 산업 기술자료의 원료원 계층 설명 | 광물·천연자원·회수·합성 산업이 상류에 존재할 수 있음 | 특정 배지 성분의 채굴·정제·전구체·에너지 경로 |

### Merck

- 공식 제조 자료는 배지 원료가 자체 제조 또는 엄격히 자격평가된 공급자로부터 조달되며, 공급자에게 제조공정 변경 통지와 추적성 투명성을 요구한다고 설명한다.
- Emprove 자료는 제품별 원료·미량원소·공급망 정보와 공급자/공장 품질 자체평가 문서를 제공한다고 설명한다.
- 과거 지역 제조 네트워크 설명에는 공통 글로벌 원료 공급자 목록과 공급자 자격평가 체계가 기재되어 있다.
- **해석:** 공급자 관리·변경통지·문서 추적은 확인되지만, 해당 자료만으로 공급자별 생산시설과 n-3까지 독립되었는지는 알 수 없다.

출처:
- https://www.merckmillipore.com/INTL/en/products/biopharmaceutical-manufacturing/upstream-processing/cell-culture/cell-culture-media/cell-culture-media-manufacturing/pK2b.qB.BScAAAFOhEs1mdr5%2Cnav
- https://b2b.sigmaaldrich.com/US/en/services/product-services/emprove-program/emprove-cell-culture-media

### Cytiva

- 공식 적합성 문서는 원료가 승인 공급자로부터 조달되고 사용 전 적격성 평가 및 입고 검사를 거친다고 설명한다.
- 공개 문서에는 공급자 개별 신원과 상위 원료 계층이 없다.
- **해석:** 품질 게이트의 존재는 확인되나, 공급원 독립성은 UNKNOWN.

출처: https://cdn.cytivalifesciences.com/api/public/content/digi-51663-pdf

### Thermo Fisher / Gibco

- 제조시설 간 동등성 문서, 품질·변경 통지 합의, 원료 및 제조공정의 사이트 간 조화가 공급자 자료에 기술되어 있다.
- 이는 사이트 간 품질 일관성·고객 통지 체계의 증거이지, 사이트별 상류 원료가 서로 독립이라는 증거가 아니다.
- **해석:** 품질 표준화와 공급망 독립성은 서로 다른 속성으로 기록해야 한다.

출처: https://www.thermofisher.com/us/en/home/brands/gibco/cell-culture-quality.html

### FUJIFILM Biosciences

- 공개 인터뷰에서 공급자 자격평가 시 제조시설·생산이력·품질시스템·복수 제조 로트 평가를 고려한다고 설명한다.
- 공급자 폐업·철수 위험에 대비한 계약상 구매 지속기간을 통상 9~12개월로 확보하는 방식을 설명한다.
- 대체 공급자를 사전에 자격평가하려 해도 적합한 대안이 시장에 없을 수 있다고 명시한다.
- **해석:** 계약상 브리지 기간은 전환 시간을 벌지만 독립 대체 공급자를 자동 생성하지 않는다. 공급자 수가 2개라도 동일한 n-3 원료원이나 동일 공장·에너지·물류에 종속되면 실질적 독립 경로가 아닐 수 있다.

출처: https://fujifilmbiosciences.fujifilm.com/us/blog/meeting-the-evolving-challenges-of-media-supply-to-the-cell-and-gene-therapy-space

## 3. 규제·품질 선행 근거

EU ATMP GMP 가이드라인은 원료가 의도된 용도에 적합해야 하고, 연구용 등급 원료를 사용할 때는 대량생산 시 공급 연속성 위험까지 이해해야 한다고 명시한다. 중요 원료는 제조사가 위험에 따라 식별하고 공급자와 규격을 합의하며, 원료의 공급망을 통과하는 동안의 오염 위험도 평가해야 한다.

EBE의 원료 관리 개념문서는 원료의 공급망 투명성, 공급자 적격성, 제조공정 이해·감사, 변경 통지를 위험기반 관리의 주요 요소로 제시한다. 복잡한 공급망에서 판매자가 실제 제조사가 아닐 수 있고, 브로커·복수 하위 공급자·재포장·재라벨링이 추적성을 흐릴 수 있다고 설명한다.

출처:
- European Commission, EudraLex GMP Guidelines for ATMPs, Section 7.2: https://health.ec.europa.eu/document/download/e1786e5d-1587-42af-b8ff-6a810ccb6836_en?filename=pharm731_2ib_atmps_guidelines.pdf
- European Biopharmaceutical Enterprises, “Management and Control of Raw Materials Used in the Manufacture of Biological Medicinal Products and ATMPs” (2018): https://ebe-biopharma.eu/wp-content/uploads/2018/12/EBE-Concept-Paper-Raw-materials-version-2_final-draft_2018.12.17.pdf

## 4. 독립 공급 경로를 판정하는 기준

공급자 수를 세기 전에 다음을 별도로 식별한다.

1. **법인:** 계약 상대방 및 최종 소유자.
2. **실제 제조시설:** 원료를 실제 생산·정제·합성하는 공장.
3. **원료 기원:** 천연자원·회수물·발효·합성 전구체 등.
4. **공정·장비:** 핵심 정제·합성 공정, 단일 전용 장비, 핵심 촉매·필터.
5. **공통 인프라:** 전력·용수·가스·항만·운송 회랑·지역 재난.
6. **품질·규제 게이트:** 변경통지, 동등성 평가, 공급자 변경 승인과 소요시간.
7. **복구 자원:** 안전재고, 계약상 공급 지속기간, 대체 공급원 자격평가 기간.

두 공급자가 서로 다른 법인이더라도 실제 제조공장·상위 전구체·지역 인프라가 같으면 독립 경로로 세지 않는다.

### 권장 측정치

- 명목 공급자 수 (N_{nominal})
- 식별된 실제 제조시설 수 (N_{site})
- 독립적으로 확인된 n-3 원료원 수 (N_{origin})
- 모든 상류 계층의 공통 원인 집합
- 원료별 공급량·시장점유율이 확보된 경우에만 HHI
- 대체 공급원 자격평가 기간 (T_{qualify})
- 계약상 브리지 기간 (T_{bridge})
- 안전재고 커버리지 (T_{stock})
- 생산 전환 및 품질 재검증 기간 (T_{switch})
- 실제 회복시간 (T_{recover})

공급량·점유율이 없으면 HHI와 유효 공급자 수를 계산하지 않는다. (T_{bridge})가 (T_{qualify}+T_{switch})보다 짧다면 공급 중단 위험을 완충하지 못할 수 있으나, 각 시간은 실제 계약·검증 자료로 측정해야 한다.

## 5. 공통 원인 및 반증 시험

- **시험 A — 공급자 명칭 분리:** 서로 다른 공급자 이름이 같은 제조시설 또는 같은 상위 제조사를 공유하는가?
- **시험 B — 원산지 분리:** 두 경로의 원료가 동일 광산·정제소·전구체 생산지에 의존하는가?
- **시험 C — 인프라 분리:** 전력·용수·항만·운송·지역 재난이 두 경로를 동시에 중단시킬 수 있는가?
- **시험 D — 품질 게이트:** 대체 공급자가 존재해도 규격·공정·규제 동등성 승인에 시간이 얼마나 필요한가?
- **시험 E — 계약과 재고:** 계약상 구매 지속기간과 실재고가 대체 경로 활성화까지의 기간을 덮는가?
- **시험 F — 동시 장애:** 한 공통 원인을 제거했을 때 최종 공정에 도달하는 독립 경로가 남는가?

현재 A~F는 실제 업체 원자료가 없어 실행하지 않았다. 판정은 NOT_RUN 또는 INDETERMINATE다.

## 6. 합성 그래프 시험과 실데이터 분리

격리된 시험 엔진 `research/OCP-NES/models/uoet_supply_graph.py` 및 `tests/test_uoet_supply_graph.py`를 추가한다.

- 실측·공개 사실 그래프: `OBSERVED_PUBLIC` 간선만 허용.
- 합성 반증 그래프: `SYNTHETIC` 간선만 허용.
- UNKNOWN 간선은 경로 계산에서 제외.
- 서로 다른 증거 모드의 간선을 한 그래프에서 혼합하지 않음.
- 단일 노드 제거 후 목표 공정의 도달 가능성이 끊기는지 시험.
- 이 합성 시험의 통과는 실제 업체 공급망의 독립성 통과를 의미하지 않는다.

## 7. 현재 판정

| 주장 | 판정 |
|---|---|
| n-1/n-2/n-3 계층 모델이 배지 공급망 분석에 유효 | PASS — 산업 기술자료의 설명 범위 |
| 공급자 명칭과 실제 제조원은 다를 수 있음 | PASS — 산업 자료 및 EBE 문서 |
| 공급자 자격평가·원료 추적·변경통지가 품질관리의 핵심 | PASS — 제조사·규제 자료 |
| 계약상 브리지 기간이 대체 공급원과 동등함 | 기각 — 서로 다른 기능 |
| 세 제조사의 상류 공급자가 서로 독립 | UNKNOWN |
| 각 원료의 n-2/n-3 공급자와 원산지 | NOT_ESTABLISHED |
| HHI·유효 독립 공급자 수 | NOT_RUN |
| 실제 공통 원인·노드 제거 시험 | NOT_RUN |
| 합성 그래프 엔진 단위시험 | CI 결과로 별도 판정 |

**한 줄 결론:** 독립성의 최소 단위는 공급자 법인이나 공장이 아니라, 원료 기원부터 최종 공정까지 공통 원인에 의해 함께 끊기지 않는 검증된 공급 경로다. 현재 공개 자료는 공급망 계층의 복잡성과 추적성 문제를 확인하지만, 실제 업체 간 독립 경로 수를 확정하지는 못한다.
