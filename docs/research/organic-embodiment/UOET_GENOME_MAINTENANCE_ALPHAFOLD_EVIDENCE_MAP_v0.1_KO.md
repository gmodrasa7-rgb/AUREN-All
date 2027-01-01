---
artifact_class: evidence_map
title: UOET Genome Maintenance and AlphaFold Evidence Integration
version: 0.1
date: 2027-01-01
status: PROPOSED_NOT_CANONICAL
evidence_status: LITERATURE_AND_DATABASE_REVIEW
empirical_validation: NOT_RUN
independent_review: NOT_RUN
canonical_authority: NONE
parent_document: docs/research/organic-embodiment/UOET_INTEGRATED_BIOLOGICAL_MAINTENANCE_AGING_RESEARCH_v0.1_KO.md
---

# UOET 유전체 유지·AlphaFold 근거 통합 지도 v0.1

## 0. 목적

이 문서는 UOET 생물학적 유지·노화 조절 연구에서 DNA 복구, 텔로미어 보호, 단백질 구조, 인산화 신호망을 연결하기 위한 근거 지도다. 치료법이나 개인 자가실험을 제안하지 않는다. 구조 예측·경로 주석·실험적 기능 입증을 서로 다른 증거로 취급한다.

## 1. Google DeepMind / EMBL-EBI AlphaFold 자원

### 1.1 공개 자원 확인
- AlphaFold Protein Structure Database: https://alphafold.ebi.ac.uk/
- 공식 DB는 2027-01-01 조회 시 2억 6천만 개 이상의 단백질 구조 예측을 공개한다고 안내한다. 개별 human proteome 다운로드와 API·다운로드 기능이 제공된다.
- DB의 기본 자료는 아미노산 서열로부터 예측한 3차원 구조이며, 모든 항목이 실험적으로 결정된 구조라는 뜻은 아니다.
- AlphaFold DB 기본 데이터 라이선스는 CC BY 4.0. 별도 AlphaFold Kinome 자료는 CC BY-NC 4.0으로 표시되어 상업적 이용이 허용되지 않는다.
- 근거: EMBL-EBI AlphaFold DB, https://alphafold.ebi.ac.uk/ (2027-01-01 확인).

### 1.2 2026년 12월 AlphaFold Kinome 추가
- DB는 인간·마우스·초파리·선충·출아효모·분열효모에서 특정 세린/트레오닌 인산화 부위에 작용할 후보 kinase를 순위·점수·신뢰도와 함께 제시하는 AlphaFold Kinome 주석을 통합했다고 공지한다.
- 연구상 의미: 단백질 구조에서 잠재적 인산화 부위와 후보 상위 kinase를 탐색해 세포 신호망 가설을 만드는 출발점이 될 수 있다.
- 증거 경계: 예측된 후보 관계는 해당 kinase가 특정 세포·조직·조건에서 실제로 해당 부위를 인산화한다는 실험 증거와 동일하지 않다. 인산화 부위의 점유율·시간·세포 유형·상호작용 파트너는 실험적으로 확인해야 한다.
- 라이선스: Kinome annotation은 CC BY-NC 4.0. 재사용 전 최신 라이선스와 데이터 이용 조건 확인 필수.
- 근거: AlphaFold DB 공식 페이지의 “AlphaFold Kinome annotations - December 2026” 항목, https://alphafold.ebi.ac.uk/

### 1.3 AlphaFold 3의 범위
- Google DeepMind는 AlphaFold 3가 단백질뿐 아니라 DNA, RNA, 리간드, 이온 및 기타 생체분자 간 상호작용 구조를 예측한다고 발표했다.
- AlphaFold 3 공식 소개: https://blog.google/innovation-and-ai/products/google-deepmind-isomorphic-alphafold-3-ai-model/ (2024-05-08; 2024-11 학술용 코드·가중치 공개 안내 포함).
- AlphaFold 3는 구조·상호작용 가설 생성 도구다. 결합 친화도, 반응속도, 세포 내 농도, 생리적 기능, 인과성을 단독으로 입증하지 않는다.
- 따라서 구조 예측을 생물학적 작동 사실로 기록하지 않고, 검증 대상 후보로 등록한다.

## 2. DNA 복구: 경로별로 분해해야 하는 이유

DNA 복구는 단일 시스템이 아니다. BER, NER, MMR, 상동재조합(HR), 고전적 비상동말단연결(c-NHEJ), 대체 말단연결(alt-EJ) 등은 손상 유형·세포주기·조직에 따라 다른 역할과 오류 특성을 가진다.

### 근거 자료
1. Panier, Wang & Schumacher. “Genome Instability and DNA Repair in Somatic and Reproductive Aging.” Annual Review of Pathology (2024). DOI: https://doi.org/10.1146/annurev-pathmechdis-051122-093128
   - DNA 손상이 세포 항상성, 세포사멸, 세포 노화 및 암 위험과 연결됨.
   - 생식계열과 체세포의 유전체 유지 전략은 다르며, 생식계열의 강한 복구 통제는 체세포 유지 전략 연구에 단서를 줄 수 있음.
2. Tang et al. “Decoding DNA repair regulation across human lifespan variability.” Ageing Research Reviews (2025). DOI: https://doi.org/10.1016/j.arr.2025.102833
   - 인간의 극단적 수명 차이를 DNA 복구 연구 관점에서 검토.
   - 인간 자료 확보의 어려움 때문에 많은 기전 연구가 동물 모델에 의존하며 인간으로의 외삽에 한계가 있다고 명시.
3. “Therapeutic targeting of DNA repair pathway dysregulation in aging, cancer, and neurodegeneration.” PubMed PMID: 42227145.
   - BER, NER, MMR, HR, c-NHEJ, alt-EJ와 PARP·ATR·ATM·DNA-PK·POLQ·cGAS-STING 축을 함께 검토.
   - 암에서는 복구 경로 재배선이 종양 생존·치료 저항에 기여할 수 있어, 복구 활성 증대가 모든 세포에 일률적으로 유익하지 않음을 보여준다.
   - 발행 메타데이터 및 원문을 재확인할 것: PMID https://pubmed.ncbi.nlm.nih.gov/42227145/

### 설계 변수
- 손상 종류별 발생률.
- 손상 인식과 복구 경로 선택.
- 복구 정확도 및 돌연변이/염색체 재배열 결과.
- 세포주기 단계와 조직별 세포 분열률.
- 지속 DNA 손상 반응, 세포 노화, 세포사멸, 염증.
- 암세포와 정상세포의 복구 의존성 차이.

**핵심 경쟁 가설:** 노화 조직의 일부 기능 저하는 DNA 복구 저하로 설명될 수 있으나, 다른 경우에는 손상 신호의 지속·복구 경로 오작동·염증·세포 집단 변화가 원인일 수 있다. 복구 단백질 발현량 증가만으로 복구 정확도가 향상된다고 가정하지 않는다.

## 3. 텔로미어: 평균 길이만으로는 부족

### 구조·기능
- 텔로미어 DNA와 shelterin 복합체(TRF1, TRF2, POT1, TIN2, TPP1, RAP1)는 염색체 말단을 이중가닥 절단으로 오인하는 것을 방지하고 텔로머레이스 접근을 조절한다.
- 비정상적으로 짧거나 보호가 해제된 텔로미어는 DNA 손상 반응, 세포 노화, 세포사멸로 연결될 수 있다.
- 그러나 텔로미어 단축은 무제한 세포 증식을 막는 종양 억제 장벽이기도 하다.

### 핵심 근거
1. Stuart et al. “How telomere attrition protects against cancer.” Nature Reviews Genetics 27, 877–890 (2026-09-01). https://www.nature.com/articles/s41576-026-01001-w
   - 텔로미어 소모가 신생 암의 증식을 제한하는 종양 억제 기전이라는 점을 강조.
   - 건강한 사람에서 텔로머레이스를 무차별적으로 활성화하면 종양 성장 장벽을 약화할 수 있다는 경고.
2. “Digital telomere measurement by long-read sequencing distinguishes healthy aging from disease.” Nature Communications (2024). https://www.nature.com/articles/s41467-024-49007-4
   - 장독립 시퀀싱 기반 텔로미어 측정의 가능성을 제시.
   - 텔로미어 평균 길이뿐 아니라 길이 분포·극단적으로 짧은 말단·질환 맥락을 구분할 필요가 있음을 뒷받침한다.

### 연구 설계 변수
- 평균 텔로미어 길이.
- 텔로미어 길이 분포 및 최단 말단 비율.
- shelterin 복합체의 양·결합·기능.
- 텔로미어 손상 유발 DNA 손상 초점.
- 세포 유형별 TERT/TERC 활성과 클론성 증식.
- 조직 기능·암 발생·면역 기능의 장기 결과.

**설계 목표는 최대 길이가 아니라 정상적인 말단 보호와 조직·세포별 항상성이다.** 말초혈액의 텔로미어 값은 전신 조직을 대표하지 않는다.

## 4. AlphaFold와 UOET 데이터 연결 구조

| 데이터 계층 | 예시 | 증거 성격 | 다음 검증 |
|---|---|---|---|
| 서열·변이 | UniProt, 유전체 변이 | 관측·주석 | 변이의 실제 기능 검증 |
| 구조 예측 | AlphaFold DB, AlphaFold 3 | 계산 예측 | 실험 구조·생화학 검증 |
| 인산화 후보 | AlphaFold Kinome | 예측 주석 | phosphoproteomics·kinase assay |
| 경로 지식 | Reactome, KEGG 등 | 큐레이션·문헌 통합 | 세포·조직·조건 특이성 확인 |
| 발현·단백질량 | transcriptomics/proteomics | 표본 관측 | 기능·인과성 검증 |
| 기능 결과 | 효소 활성·세포 표현형 | 실험 관측 | 독립 반복·생체 내 검증 |
| 임상 결과 | 장기 기능·질병·생존 | 인간 관측 | 대리 지표와 실제 결과 분리 |

추천 데이터 출처:
- AlphaFold DB: https://alphafold.ebi.ac.uk/
- UniProt: https://www.uniprot.org/
- Reactome: https://reactome.org/
- NCBI Gene: https://www.ncbi.nlm.nih.gov/gene/
- NCBI GEO: https://www.ncbi.nlm.nih.gov/geo/
- PRIDE Proteomics: https://www.ebi.ac.uk/pride/

## 5. UOET에 적용할 분석 흐름

1. **질문 정의:** 예를 들어 “노화에 따른 DNA 복구 기능 저하가 어떤 세포 유형에서 나타나는가?”
2. **표적 목록화:** 복구 경로의 유전자·단백질·복합체를 공식 데이터베이스에서 추출.
3. **구조 탐색:** AlphaFold DB에서 단백질 구조와 신뢰도 영역을 확인. 저신뢰·무질서 영역은 구조적 결론을 제한.
4. **상호작용 후보:** AlphaFold 3 및 공개 상호작용 자료에서 복합체 후보를 찾되 예측 상태를 유지.
5. **경로 연결:** Reactome 등 큐레이션 경로와 세포 유형별 발현·단백질체 자료 연결.
6. **실험 근거:** 원논문의 효소활성·세포 표현형·동물·인간 데이터를 분리 기록.
7. **반증:** 복구 기능이 오히려 암세포 생존이나 비정상 클론 확장을 돕는 상황, 조직별 상반된 결과, 무효 개입을 함께 검색.
8. **결론 상태:** OBSERVED / PREDICTED / INFERRED / HYPOTHESIS / NOT_ESTABLISHED / NOT_RUN으로 구분.

## 6. 우선순위와 위험 통제

P0. 데이터 정합성: 종(species), 조직, 세포 유형, isoform, 변이, 측정 시점, 실험 조건을 정규화한다.
P1. DNA 복구 경로별 정상·노화·암 비교 근거를 수집한다.
P2. 텔로미어 길이 분포·shelterin·DNA 손상 반응·암 위험을 함께 다룬다.
P3. AlphaFold 구조와 Kinome 예측을 후보 생성 계층으로 편입한다.
P4. 예측 후보를 독립적 실험 데이터와 교차검증한다.
P5. 조직 기능·임상 결과가 개선되는지 확인하기 전에는 노화 역행 성공으로 선언하지 않는다.

위험:
- 구조 예측을 실제 기능으로 오인.
- kinase 후보 점수를 실제 인산화 사건으로 오인.
- 평균 텔로미어 길이를 모든 염색체 말단의 건강으로 오인.
- DNA 복구량을 복구 정확도로 오인.
- 암 위험과 조직 재생 사이의 상충을 누락.
- 사람의 말초혈액·단일 조직 자료를 전신으로 일반화.
- 데이터베이스 라이선스 위반. 특히 AlphaFold Kinome CC BY-NC 자료의 상업적 재사용 금지 조건을 별도 관리.

## 7. 미확인·후속 과제

- AlphaFold Kinome의 개별 점수 보정, false-positive rate, 조직·조건별 외적 타당성: 원논문·보충자료 추가 확인 필요.
- AlphaFold 3 구조 예측의 표적별 정확도와 한계: 해당 복합체별 실험 검증 필요.
- DNA 복구 경로별 인간 노화 인과 증거: 동물·세포 결과와 인간 관찰을 더 세밀히 분리해야 함.
- 장독립 텔로미어 측정의 임상적 재현성·조직 대표성: 추가 검증 필요.
- 개인별 생물학적 기준선과 UOET의 연결: 현재 NOT_RUN.
- 독립 검토·실험 재현: NOT_RUN.

## 8. 결론

AlphaFold DB는 단백질 구조 예측을 대규모로 공개하고, 2026년 12월 Kinome 주석을 추가해 단백질 구조와 후보 인산화 조절자를 연결하는 연구 출발점을 제공한다. 이것은 DNA 복구·텔로미어·세포 신호망을 탐색하는 데 유용하지만, 생체 내 작동을 증명하는 자료는 아니다.

DNA 복구는 경로·세포 유형·세포주기·암 맥락에 따라 효과가 달라지며, 텔로미어 단축은 노화 관련 기능 저하와 종양 억제라는 상반된 역할을 갖는다. 그러므로 UOET는 복구량·텔로미어 길이·구조 점수 하나를 최대화하지 않고, 정확성·세포 정체성·암 억제·조직 기능·장기 안전성을 함께 최적화하는 연구 체계를 구축해야 한다.

**증거 상태:** 공개 데이터베이스 및 문헌 기반 근거 지도. 개인 적용, 치료 효과, 전신 노화 역행은 입증되지 않았다.
