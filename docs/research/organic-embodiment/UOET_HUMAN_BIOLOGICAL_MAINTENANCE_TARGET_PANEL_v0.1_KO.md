---
artifact_class: curated_target_panel
title: UOET Human Biological Maintenance Protein Target Panel
version: 0.1
date: 2027-01-02
status: PROPOSED_NOT_CANONICAL
evidence_status: DATABASE_AND_LITERATURE_CURATED_CANDIDATE_PANEL
empirical_validation: NOT_RUN
independent_review: NOT_RUN
canonical_authority: NONE
parent_document: docs/research/organic-embodiment/UOET_GENOME_MAINTENANCE_ALPHAFOLD_EVIDENCE_MAP_v0.1_KO.md
---

# UOET 인간 생물학적 유지 단백질 표적 패널 v0.1

## 0. 목적과 지위

이 문서는 기존 UOET 유기육체 연구의 후속 산출물이다. DNA 복구, 텔로미어 보호, 영양소 감지, 미토콘드리아 품질 관리, 세포 노화·암 억제의 연결 연구를 시작하기 위한 **인간(Homo sapiens) 후보 유전자·단백질 패널**을 정의한다.

- 본 문서는 연구 후보 목록이며 치료 표적·개입 지시·개인 건강 권고가 아니다.
- 유전자 심볼은 인간 표준 심볼을 기준으로 한다. 별도 표기가 없는 한 단백질 기능은 경로 수준의 알려진 역할을 요약한 것이다.
- 표적 포함은 해당 단백질이 모든 조직에서 동일하게 작동하거나 발현량 증가가 유익하다는 뜻이 아니다.
- 유전자 심볼, isoform, 변이, 조직·세포 유형, 발달 단계, 세포주기, 실험 조건을 분리해 추적한다.
- UniProt accession, NCBI Gene ID, Ensembl ID, AlphaFold DB accession은 후속 데이터 매핑 단계에서 공식 API/원본 레코드로 대조한 뒤 확정한다. 확인하지 않은 식별자를 추정해 기록하지 않는다.

상태: PROPOSED_NOT_CANONICAL / empirical validation NOT_RUN / independent review NOT_RUN.

## 1. 표적 패널 설계 원칙

### 1.1 무엇을 최적화하는가

단백질 발현량이나 단일 바이오마커의 최대화가 목표가 아니다. 연구 평가변수는 다음과 같다.

1. 손상 유형별 복구 정확도와 복구 후 돌연변이율.
2. 염색체·텔로미어 말단의 구조적 안정성 및 비정상 DNA 손상 반응.
3. 세포 정체성·분화 상태·정상 증식 제어.
4. 미토콘드리아 기능과 손상 소기관 제거의 균형.
5. 조직별 대사·재생·면역 기능.
6. 비정상 클론 확장, 종양 발생 및 암 감시 기능.
7. 장기간 생존·조직 기능·전신 항상성에 대한 결과.

### 1.2 근거 등급

- CURATED_PATHWAY: Reactome 등 수동 큐레이션 경로에 포함.
- REVIEW_SUPPORTED: 리뷰 논문에서 기능과 경로가 정리됨.
- DATABASE_ANNOTATED: UniProt/NCBI 등 데이터베이스 주석 확인 필요.
- PREDICTED_STRUCTURE: AlphaFold 구조 예측. 실험 구조·기능 입증과 구분.
- HYPOTHESIS: UOET 통합 모델에서 시험할 가설.
- NOT_RUN: 실제 실험·독립 재현을 수행하지 않음.

이 버전은 경로 기반 후보 패널이다. 개별 단백질의 최신 UniProt/NCBI 레코드와 조직별 발현값을 전수 대조하는 작업은 후속 단계로 남긴다.

## 1.3 공식 식별자 read-back 완료 표본

다음은 이번 조사에서 NCBI Gene 또는 UniProt 공식 레코드의 인간 종·유전자 심볼·식별자를 직접 확인한 표본이다. 이 표본만 VERIFIED_IDENTIFIER로 표시한다. 나머지 패널 구성원의 ID는 아직 미확인이다.

| Gene symbol | NCBI Gene ID | UniProt accession | 이번 확인 범위 |
|---|---:|---|---|
| OGG1 | 4968 | O15527 | 인간 단백질 코딩 유전자, 8-oxoguanine 손상 염기 제거 기능, reviewed UniProt |
| APEX1 | 328 | P27695 | 인간 단백질 코딩 유전자, AP site 절개 및 BER 기능, reviewed UniProt |
| XRCC1 | 7515 | P18887 | 인간 단백질 코딩 유전자, 단일가닥 절단 복구 scaffold 및 BER 관련 기능, reviewed UniProt |
| MSH2 | 4436 | P43246 | 인간 단백질 코딩 유전자, MMR 단백질, reviewed UniProt |
| MLH1 | 4292 | 미확인 | 인간 단백질 코딩 유전자, PMS2와 MutL-alpha 복합체 형성 |
| TERF1 | 7013 | P54274 | 인간 NCBI Gene 및 reviewed UniProt, shelterin 구성요소 및 텔로미어 결합 |
| TERF2 | 7014 | 미확인 | 인간 NCBI Gene 레코드, 텔로미어 보호 단백질 |
| TERT | 7015 | 미확인 | 인간 NCBI Gene 레코드, 텔로머레이스 촉매 구성요소 |
| PINK1 | 65018 | Q9BXM7 | 인간 UniProt/Reactome 교차 참조, PINK1-PRKN 미토파지 경로 |

1차 레코드:
- NCBI Gene OGG1: https://www.ncbi.nlm.nih.gov/gene/4968
- UniProt OGG1: https://www.uniprot.org/uniprot/O15527
- NCBI Gene APEX1: https://www.ncbi.nlm.nih.gov/gene/328
- UniProt APEX1: https://www.uniprot.org/uniprotkb/P27695
- NCBI Gene XRCC1: https://www.ncbi.nlm.nih.gov/gene/7515
- UniProt XRCC1: https://www.uniprot.org/uniprotkb/P18887
- NCBI Gene MSH2: https://www.ncbi.nlm.nih.gov/gene/4436
- UniProt MSH2: https://www.uniprot.org/uniprot/P43246
- NCBI Gene MLH1: https://www.ncbi.nlm.nih.gov/gene/4292
- UniProt TERF1: https://www.uniprot.org/uniprotkb/TERF1_HUMAN/entry
- NCBI Gene TERF2: https://www.ncbi.nlm.nih.gov/gene/7014
- NCBI Gene TERT: https://www.ncbi.nlm.nih.gov/gene/7015
- Reactome PINK1: https://reactome.org/content/detail/R-HSA-5205637

주의: 확인된 Gene ID와 UniProt accession이 동일한 수준의 증거를 뜻하지 않는다. Gene ID는 유전자 레코드, UniProt accession은 단백질 레코드를 가리킨다. isoform별 단백질 accession과 AlphaFold 모델 accession은 별도 대조가 필요하다.

## 1.4 추가 공식 유전자 레코드 대조

다음 항목은 NCBI Gene의 Homo sapiens (TaxID 9606) 원본 레코드에서 심볼과 Gene ID를 대조했다. 이 표는 유전자 레코드 확인이며, 단백질 accession·isoform·구조 모델 검증을 대신하지 않는다.

| Gene symbol | NCBI Gene ID | HGNC | Ensembl gene ID | 확인 범위 |
|---|---:|---|---|---|
| TERF1 | 7013 | HGNC:11728 | ENSG00000147601 | 인간 단백질 코딩 유전자 |
| TERF2 | 7014 | HGNC:11729 | ENSG00000132604 | 인간 단백질 코딩 유전자 |
| TERT | 7015 | HGNC:11730 | ENSG00000164362 | 인간 단백질 코딩 유전자 |
| BRCA1 | 672 | HGNC:1100 | ENSG00000012048 | 인간 단백질 코딩 유전자 |
| BRCA2 | 675 | HGNC:1101 | ENSG00000139618 | 인간 단백질 코딩 유전자 |
| RAD51 | 5888 | HGNC:9817 | ENSG00000051180 | 인간 단백질 코딩 유전자 |
| ATM | 472 | HGNC:795 | ENSG00000149311 | 인간 단백질 코딩 유전자 |
| ATR | 545 | HGNC:882 | ENSG00000175054 | 인간 단백질 코딩 유전자 |
| TP53 | 7157 | HGNC:11998 | ENSG00000141510 | 인간 단백질 코딩 유전자 |
| PINK1 | 65018 | HGNC:14581 | ENSG00000158828 | 인간 단백질 코딩 유전자 |
| MLH1 | 4292 | 미확인 | 미확인 | NCBI Gene ID 확인 |

공식 NCBI 원본:
- TERF1: https://www.ncbi.nlm.nih.gov/gene/7013
- TERF2: https://www.ncbi.nlm.nih.gov/gene/7014
- TERT: https://www.ncbi.nlm.nih.gov/gene/7015
- BRCA1: https://www.ncbi.nlm.nih.gov/gene/672
- BRCA2: https://www.ncbi.nlm.nih.gov/gene/675
- RAD51: https://www.ncbi.nlm.nih.gov/gene/5888
- ATM: https://www.ncbi.nlm.nih.gov/gene/472
- ATR: https://www.ncbi.nlm.nih.gov/gene/545
- TP53: https://www.ncbi.nlm.nih.gov/gene/7157
- PINK1: https://www.ncbi.nlm.nih.gov/gene/65018
- MLH1: https://www.ncbi.nlm.nih.gov/gene/4292

### 식별자 검수 주의사항
- 약어 충돌은 실제 검색 오류를 유발한다. NCBI 검색 결과에서 ATR을 검색했을 때 ANTXR1의 동의어 ATR이 함께 노출되는 사례를 확인했다. 따라서 gene symbol만으로 결과를 확정하지 않고, 종(TaxID 9606), 공식 심볼, HGNC 및 Ensembl 교차 식별자를 함께 검사한다.
- NCBI Gene의 TERF1 ID는 7013이다. 앞선 표본의 TERF1 행은 NCBI Gene ID를 미확인으로 남겼으므로 이번에 보완한다.
- UniProt accession, AlphaFold model ID는 위 Gene ID와 별도 검증 대상이다.

## 2. 패널 A — DNA 복구와 유전체 안정성

DNA 복구는 손상 유형에 따라 다른 경로를 사용한다. 하나의 "DNA 복구 능력" 점수로 통합하면 경로별 결함과 오류 유발 가능성을 숨길 수 있다.

| 경로 | 우선 후보 유전자 | 역할 요약 | 핵심 검증 질문 |
|---|---|---|---|
| BER | OGG1, MUTYH, NTHL1, UNG, APEX1, POLB, XRCC1, LIG3 | 산화·탈아미노화 등 염기 손상 인식, 절제, 빈자리 처리 및 재합성·봉합 | 손상 제거 뒤 오류율과 잔류 손상은 감소하는가? |
| NER: 손상 인식 | XPC, RAD23B, DDB1, DDB2 | DNA 나선 왜곡·부피가 큰 손상 인식 | GG-NER와 TC-NER의 조직별 기여가 어떻게 다른가? |
| NER: 절개·복구 | ERCC1, ERCC4, ERCC5, XPA, ERCC2, ERCC3, GTF2H1, GTF2H5, PCNA, RFC1, LIG1 | 손상 부위 주변 절개, TFIIH 기능, DNA 재합성·봉합 | 손상 종류와 전사 상태에 따라 복구 완결성이 유지되는가? |
| MMR | MSH2, MSH6, MSH3, MLH1, PMS2, PMS1, EXO1, PCNA | 복제 중 염기 불일치와 삽입·결실 루프 교정 | 복제 오류·미소부수체 불안정성이 실제 감소하는가? |
| HR | BRCA1, BRCA2, PALB2, RAD51, RAD51C, RAD51D, BRIP1, BARD1, ATM, ATR, CHEK1 | 주형을 활용한 이중가닥 절단 복구와 복제 스트레스 대응 | 세포주기·조직별로 정확한 HR이 유지되는가? |
| c-NHEJ | MRE11A, RAD50, NBN, TP53BP1, RIF1, XRCC5, XRCC6, PRKDC, DCLRE1C, TDP1, TDP2, XRCC4, LIG4, NHEJ1, POLL, POLM | 손상 인식, 말단 가공, Ku/DNA-PKcs 조립, 말단 연결 및 gap filling | 말단 연결의 오류·전좌·염색체 재배열은 어떻게 변하는가? |
| Fanconi/교차결합 | FANCA, FANCC, FANCD2, FANCI, FANCL, FANCM, BRCA2, PALB2 | DNA 가닥 간 교차결합과 복제 포크 스트레스 대응 | 복제 포크 붕괴와 염색체 불안정성이 억제되는가? |
| 손상 신호·체크포인트 | ATM, ATR, CHEK1, CHEK2, TP53, MDC1, H2AFX | 손상 감지, 세포주기 정지, 복구·세포사멸 신호 | 손상 세포가 무조건 생존하는 것이 아니라 적절히 정지·복구·제거되는가? |

주의:
- HR과 NHEJ는 단순히 "정확한 경로/부정확한 경로"로 고정할 수 없다. 세포주기, 손상 말단, 조직·세포 유형에 따라 경로 선택이 달라진다.
- DNA 복구 촉진이 항상 유익하지 않다. 종양세포의 복구 능력을 높이면 암 생존·치료 저항을 도울 수 있다.
- BER·NER·MMR·HR·NHEJ 외에도 DNA 손상 역전, 손상 우회(TLS), 단일가닥 절단 복구, Fanconi 경로를 별도 하위 분석한다.
- 측정은 단백질 양이 아니라 손상 전후의 복구 동역학, 정확도, 돌연변이, 염색체 구조, 세포 생존·사멸을 포함해야 한다.

핵심 경로 원천:
- Reactome DNA Repair (Homo sapiens), R-HSA-73894: https://www.reactome.org/content/detail/R-HSA-73894
- Reactome NHEJ, R-HSA-5693571: https://www.reactome.org/content/detail/R-HSA-5693571
- Reactome NER, R-HSA-5696398: https://reactome.org/content/detail/R-HSA-5696398
- Panier, Wang & Schumacher (2024), Genome Instability and DNA Repair in Somatic and Reproductive Aging, Annual Review of Pathology. DOI: https://doi.org/10.1146/annurev-pathmechdis-051122-093128
- Tissue Specificity of DNA Damage and Repair, Physiological Reviews (2024): https://journals.physiology.org/doi/full/10.1152/physiol.00006.2023

### 2.1 Reactome DNA repair 경로 구조 재대조

Reactome의 인간 DNA Repair 상위 경로(R-HSA-73894)는 BER, MMR, NER뿐 아니라 HRR, NHEJ, SSA, MMEJ, Fanconi 경로를 포함하는 다중 경로 체계로 설명된다. 따라서 기존 표의 HR/NHEJ 구분은 주요 축을 보여주는 요약이며, 완전한 이중가닥 절단 복구 지도로 간주하지 않는다.

Reactome의 NHEJ 하위 경로(R-HSA-5693571) 설명에서 확인되는 구성·사건에는 MRN 복합체(MRE11A, RAD50, NBN), ATM, TP53BP1, RIF1, Ku 이종이량체(XRCC5/XRCC6), PRKDC(DNA-PKcs), DCLRE1C(Artemis), TDP1/TDP2, XRCC4-LIG4, NHEJ1, POLL 또는 POLM이 포함된다. 이에 따라 c-NHEJ 후보 패널을 확장했다.

- Reactome DNA Repair: https://www.reactome.org/content/detail/R-HSA-73894
- Reactome NHEJ: https://www.reactome.org/content/detail/R-HSA-5693571
- Reactome NER: https://www.reactome.org/content/detail/R-HSA-5696398

이것은 큐레이션된 경로 설명의 확인이지, 모든 세포·손상 조건에서 동일한 단백질 조합이 필수라는 뜻은 아니다. 각 반응의 세부 참여자와 조건은 Reactome event 단위로 별도 추적한다.

## 3. 패널 B — 텔로미어와 염색체 말단 보호

텔로미어는 길이뿐 아니라 말단 보호, 복제, 손상 반응, 세포 증식 제어를 함께 평가한다.

| 하위계 | 우선 후보 유전자 | 역할 요약 | 핵심 검증 질문 |
|---|---|---|---|
| 텔로머레이스 | TERT, TERC | 텔로미어 반복서열 합성 효소의 단백질·RNA 구성요소 | 세포 유형별 정상 활성 범위와 클론성 증식 위험은? |
| Shelterin 이중가닥 결합 | TERF1, TERF2 | 이중가닥 텔로미어 DNA 결합·말단 보호·길이 조절 | 말단 보호가 유지되고 비정상 DNA 손상 신호가 억제되는가? |
| Shelterin 단일가닥 결합 | POT1 | 단일가닥 텔로미어 영역 결합 및 손상 신호 억제 | 복제·말단 보호와 DNA 손상 감시 사이 균형은? |
| Shelterin 연결·조절 | TINF2, ACD, TERF2IP | shelterin 복합체 안정화·연결 | 복합체 조립·말단 결합·조직별 기능이 보존되는가? |
| 텔로미어 복제·구조 | RTEL1, DKC1, WRAP53 | 텔로미어 복제·RNA 구성요소 성숙·텔로머레이스 조립 관련 | 복제 스트레스와 말단 구조 이상이 줄어드는가? |
| DNA 손상·말단 신호 | ATM, ATR, TP53, PARP1 | 텔로미어 손상 반응과 세포 운명 연결 | 보호 실패 세포가 적절히 정지·제거되는가? |

핵심 설계 원칙:
- 목표는 텔로미어 최대 연장이 아니라 정상 말단 보호와 세포별 항상성이다.
- 평균 길이 외에 길이 분포, 최단 텔로미어 비율, shelterin 결합, 텔로미어 손상 유발 초점(TIF), 세포 노화·암 위험을 함께 측정한다.
- 혈액 백혈구 텔로미어를 뇌·심장·근육·간·신장 등 전신 조직의 대리값으로 취급하지 않는다.
- TERT/TERC의 비정상 활성은 암 발생·클론 확장과 연결될 수 있으므로 일률적인 활성 증대를 목표로 삼지 않는다.

근거:
- UniProt TERF1 reviewed record, P54274: https://www.uniprot.org/uniprotkb/TERF1_HUMAN/entry
- NCBI Gene TERF2, Gene ID 7014: https://www.ncbi.nlm.nih.gov/gene/7014
- NCBI/PubChem TERT, Gene ID 7015: https://pubchem.ncbi.nlm.nih.gov/gene/7015
- Human telomere length-associated gene compilation: https://pmc.ncbi.nlm.nih.gov/articles/PMC10244590/
- Stuart et al. (2026), How telomere attrition protects against cancer, Nature Reviews Genetics: https://www.nature.com/articles/s41576-026-01001-w
- Digital telomere measurement by long-read sequencing (2024), Nature Communications: https://www.nature.com/articles/s41467-024-49007-4

## 4. 패널 C — 영양소 감지·대사 조절

영양소 감지는 에너지 상태, 성장 신호, 스트레스, 조직 기능을 통합한다. mTOR 억제 또는 AMPK 활성화를 모든 조직에 일률 적용하는 식의 단순화는 피한다.

| 축 | 우선 후보 유전자 | 역할 요약 | 핵심 검증 질문 |
|---|---|---|---|
| mTORC1 | MTOR, RPTOR, MLST8, AKT1, TSC1, TSC2, RHEB | 영양·성장인자·에너지 상태에 반응해 단백질 합성·성장·자가포식 조절 | 조직별 성장·유지·자가포식의 균형은? |
| mTORC2 | MTOR, RICTOR, MAPKAP1, MLST8 | 생존·대사·세포골격·성장인자 신호 조절 | mTORC1과 구분되는 조직별 기능은? |
| AMPK | PRKAA1, PRKAA2, PRKAB1, PRKAB2, PRKAG1, PRKAG2, STK11 | 에너지 부족 감지와 에너지 생성·소비 조정 | 에너지 스트레스 적응이 조직 기능을 보존하는가? |
| IGF/인슐린 | IGF1, IGF1R, INSR, IRS1, IRS2, FOXO1, FOXO3 | 성장·대사·생존 신호 및 전신 내분비 연결 | 대사 건강과 조직 재생·암 위험의 상충은? |
| Sirtuin/대사 보조인자 | SIRT1, SIRT3, SIRT6, NAMPT | NAD 대사와 전사·미토콘드리아·유전체 유지 조절 | 실제 조직 내 NAD 상태·효소활성과 기능이 연결되는가? |

주의:
- 경로 활성의 방향은 조직·연령·영양 상태·질환·시간에 따라 달라질 수 있다.
- 생체시계·후성유전 시계 변화는 대리 지표이며 실제 장기 회복·수명 연장과 동일하지 않다.
- 영양소 감지 축은 DNA 복구, 면역, 줄기세포, 근육·뇌 기능과 상호작용하므로 독립 최적화하지 않는다.

## 5. 패널 D — 미토콘드리아 품질 관리와 세포 항상성

| 하위계 | 우선 후보 유전자 | 역할 요약 | 핵심 검증 질문 |
|---|---|---|---|
| PINK1-PRKN 미토파지 | PINK1, PRKN | 손상 미토콘드리아 인식과 선택적 제거 | 손상 소기관 제거와 정상 미토콘드리아 보존이 균형을 이루는가? |
| 대체 미토파지 | BNIP3, BNIP3L, FUNDC1 | 수용체 매개 미토콘드리아 제거 | 조직·저산소·스트레스 조건에서 경로가 어떻게 달라지는가? |
| 미토콘드리아 융합 | MFN1, MFN2, OPA1 | 미토콘드리아 네트워크 융합과 구조 유지 | 네트워크 구조와 호흡 기능이 일치하는가? |
| 미토콘드리아 분열 | DNM1L, MFF, FIS1 | 미토콘드리아 분열과 품질 분리 | 분열 과다·부족이 세포 기능에 미치는 영향은? |
| 미토콘드리아 유전체 | POLG, TFAM, TWNK, SSBP1 | mtDNA 복제·포장·유지 | mtDNA 손상·이형질성·복제 오류는? |
| 단백질 품질 관리 | HSPA9, LONP1, CLPP, HSPD1 | 미토콘드리아 단백질 접힘·분해·스트레스 대응 | 단백질 항상성과 호흡 사슬 조립이 유지되는가? |

핵심 근거:
- Reactome PINK1-PRKN Mediated Mitophagy, R-HSA-5205685: https://reactome.org/content/detail/R-HSA-5205685
- Reactome PINK1 entity, UniProt Q9BXM7: https://reactome.org/content/detail/R-HSA-5205637
- UniProt PINK1 reviewed record: https://www.uniprot.org/uniprotkb/PINK1_HUMAN

측정 후보:
- 미토콘드리아 막전위·호흡·ATP 생성·ROS.
- 미토파지 flux와 lysosomal clearance.
- mtDNA copy number·변이·이형질성.
- 세포 유형별 미토콘드리아 네트워크와 대사 기능.
- 세포 생존·분화·조직 기능의 장기 변화.

## 6. 패널 E — 세포 노화·세포 운명·암 감시

| 하위계 | 우선 후보 유전자/표지 | 역할 요약 | 핵심 검증 질문 |
|---|---|---|---|
| 세포주기 정지 | CDKN2A, CDKN1A, TP53, RB1 | 손상·스트레스 시 증식 정지와 세포 운명 조절 | 손상 세포가 정지·복구·사멸 중 적절한 경로를 선택하는가? |
| 염증성 분비 표현형 | IL6, IL1A, IL1B, CXCL8, CCL2 등 | 일부 노화 세포의 주변 조직·면역계 신호 변화 | 조직 맥락에서 염증과 재생 저하가 어떻게 연결되는가? |
| 면역 감시 | KLRK1, NCR1, PRF1, GZMB 및 관련 면역세포 수용체·효과기 | 비정상 세포 인식·제거 | 종양 감시와 정상 조직 손상 사이 균형은? |
| 세포사멸 | BAX, BCL2, BCL2L1, CASP3, CASP8 | 세포 스트레스에 따른 사멸 경로 조절 | 손상·노화·암 세포의 선택적 제거가 적절한가? |
| 줄기세포·분화 정체성 | SOX2, POU5F1, NANOG 등은 맥락 제한적으로만 검토 | 줄기성·분화 상태 관련 조절 | 조직별 성체 줄기세포의 정상 정체성과 종양성 재프로그래밍을 구분하는가? |

주의:
- 배아 다능성 인자를 성체 조직에 일반적으로 높이는 전략을 제안하지 않는다. 세포 정체성 상실·기형종·종양 위험을 별도 평가해야 한다.
- 노화 세포 제거는 조직 재생·상처 치유·종양 억제에 필요한 세포까지 제거할 위험이 있다.
- SASP 표지 하나만으로 세포 노화를 확정하지 않는다. 다중 표지, 기능, 시간 경과 및 조직 맥락이 필요하다.

## 7. 교차 연결 네트워크

핵심 연결은 아래와 같이 가설 수준으로 등록한다.

1. DNA 손상 → ATM/ATR 체크포인트 → TP53/CDKN1A → 세포주기 정지·복구·세포사멸.
2. 텔로미어 보호 실패 → DNA 손상 신호 → 세포 노화 또는 세포사멸.
3. AMPK/mTOR/IGF 신호 ↔ 자가포식·단백질 합성·미토콘드리아 품질 관리.
4. PINK1/PRKN 미토파지 ↔ 미토콘드리아 대사·ROS·세포 스트레스.
5. 세포 노화·SASP ↔ 면역 감시·조직 염증·줄기세포 기능.
6. 암 감시 ↔ 손상 세포 제거 ↔ 정상 조직 재생 사이의 상충.

각 연결은 조직별·세포별·시간별로 검증한다. 경로 데이터베이스에 연결되어 있다는 사실은 해당 조건에서 인과관계가 확인됐다는 뜻이 아니다.

## 8. 데이터베이스 매핑 계획

### 8.1 표준 매핑 필드

각 후보별로 다음 필드를 채운다.

- gene_symbol
- organism_taxid (인간 9606)
- NCBI_Gene_ID
- Ensembl_gene_ID
- UniProt_accession
- protein_isoform
- Reactome_stable_id
- AlphaFold_DB_identifier
- AlphaFold_model_version
- structure_confidence_summary
- tissue_expression_source
- cell_type
- experimental_protein_evidence
- interaction_evidence
- post_translational_modification_evidence
- evidence_level
- source_url
- source_version_or_access_date
- license
- uncertainty
- independent_replication_status

### 8.2 우선 데이터 출처

- NCBI Gene: https://www.ncbi.nlm.nih.gov/gene/
- UniProt: https://www.uniprot.org/
- Reactome: https://reactome.org/
- AlphaFold Protein Structure Database: https://alphafold.ebi.ac.uk/
- Human Protein Atlas: https://www.proteinatlas.org/
- GTEx Portal: https://gtexportal.org/
- Expression Atlas: https://www.ebi.ac.uk/gxa/home
- PRIDE Proteomics: https://www.ebi.ac.uk/pride/
- NCBI GEO: https://www.ncbi.nlm.nih.gov/geo/

AlphaFold 구조 신뢰도는 구조 모델의 국소·상대 신뢰도이지 단백질 기능의 신뢰도 점수가 아니다. 무질서 영역, isoform 차이, 결합 파트너 부재, 리간드·막 환경 부재를 함께 기록한다.

### 8.3 라이선스

AlphaFold DB 기본 자료와 AlphaFold Kinome 주석은 서로 다른 라이선스가 적용될 수 있다. Kinome 주석은 확인된 공식 안내상 CC BY-NC 4.0이므로 비상업 조건을 별도 추적한다. 데이터셋별 이용 조건을 확인하지 않고 재배포·상업적 활용을 가정하지 않는다.

### 8.4 API·모델 식별 및 조직 발현 자료 운용 규칙

**AlphaFold DB**
- 최신 AlphaFold DB는 2억 6천만 개가 넘는 예측 모델을 제공한다. 이 숫자는 서로 다른 종·단백질·isoform·fragment·협력 데이터셋 항목을 포함하므로 인간 표적 패널의 커버리지 비율로 해석하지 않는다.
- 한 UniProt accession에 여러 모델이 연결될 수 있다. isoform은 accession 뒤의 하이픈 번호, fragment는 -F1 등의 접미사로 구분될 수 있다. 각 모델에서 sequence length, UniProt accession, isoform, fragment 범위, 모델 버전을 함께 확인한다.
- 최신 모델 파일의 정확한 다운로드 주소는 AlphaFold API를 통해 조회한다. 오래된 API 필드의 종료 공지가 있었으므로 현재 공식 API 문서의 필드 정의를 기준으로 구현한다.
- pLDDT는 잔기별 국소 구조 신뢰도이며 단백질 기능·생물학적 타당성의 확률이 아니다. PAE는 잔기/도메인 간 상대 배치 불확실성을 나타낸다. 복합체의 사슬 간 배치, 리간드·금속·DNA/RNA·PTM 부재, 유연·무질서 영역을 별도로 검토한다.
- AlphaFold Kinome의 kinase-site 순위는 생화학적 적합성 예측이지, 해당 세포에서 실제 인산화가 일어난다는 증거가 아니다. 발현·위치·효소 활성·부위 접근성 및 실험 검증이 필요하다.
- AlphaFold 기본 구조 자료는 CC BY 4.0, AlphaFold Kinome 주석은 CC BY-NC 4.0이다. 두 자료를 같은 라이선스로 취급하지 않는다.

**GTEx**
- GTEx API V2를 사용한다. API V1은 중단되었다.
- GTEx는 저처리량 조회 시 한 요청을 완료한 뒤 다음 요청을 보내도록 안내한다. 대량 분석은 공개 데이터 파일을 내려받아 로컬 처리하는 방법을 우선 검토한다.
- GTEx 조직별 RNA 발현량은 단백질 양·활성·세포 유형별 기능과 동일하지 않다. bulk tissue의 세포 조성 편향을 별도 기록한다.

**Reactome**
- Reactome Content Service는 REST API를 제공하며 경로·event·physical entity 및 식별자-경로 매핑 기능을 제공한다.
- Reactome의 전문가 큐레이션은 경로 구조를 검토하는 강한 근거지만, 경로 포함 여부만으로 특정 조직·조건에서의 인과성을 확정하지 않는다.

운용 출처:
- AlphaFold DB FAQ: https://alphafold.ebi.ac.uk/faq
- AlphaFold DB API documentation: https://alphafold.ebi.ac.uk/api-doc
- AlphaFold DB release notes: https://www.ebi.ac.uk/pdbe/news/alphafold-database-release-notes
- GTEx API: https://gtexportal.org/home/apiPage
- Reactome Content Service: https://reactome.org/dev/content-service

## 9. 다음 검증 단계

### T1 — 유전자 식별자 정규화
- 이 패널의 모든 gene symbol을 NCBI Gene·HGNC·Ensembl에서 대조한다.
- 중복 심볼, 과거 심볼, pseudogene, isoform을 분리한다.
- NCBI Gene ID와 UniProt accession은 실제 레코드 read-back 후에만 확정한다.

### T2 — 경로별 완전성 검토
- Reactome에서 BER, NER, MMR, HR, NHEJ, Fanconi 경로의 구성원을 공식 export로 대조한다.
- 현재 표에 없는 필수 구성원과 경로 교차 구성원을 기록한다.
- 경로 구성원 목록과 실제 기능 중요도를 동일시하지 않는다.

### T3 — 조직별 발현·단백질 근거 연결
- GTEx, Human Protein Atlas, Expression Atlas, PRIDE의 조직·세포 유형별 자료를 연결한다.
- mRNA와 단백질 양을 구분한다.
- bulk tissue와 single-cell 자료의 차이, 표본 구성, 측정 플랫폼을 기록한다.

### T4 — AlphaFold 구조 연결
- UniProt accession으로 AlphaFold DB 항목을 조회한다.
- 모델 버전, pLDDT/PAE 등 공개된 신뢰도 정보, isoform 일치 여부를 기록한다.
- 구조가 없거나 낮은 신뢰도인 경우 결측으로 남긴다. 유사 단백질의 구조로 대체해 확정하지 않는다.

### T5 — 독립 반증
- 특정 경로를 높였을 때 암 위험·면역 이상·세포 정체성 상실·조직 기능 저하가 발생하는 반례를 우선 검색한다.
- 서로 다른 조직·연령·질환 조건의 결과를 비교한다.
- 부정 결과·무효 개입·상충 결과를 별도 기록한다.

### T6 — 기능 검증 기준 설계
- DNA 복구: 손상 종류별 정확도·돌연변이·염색체 이상.
- 텔로미어: 길이 분포·최단 말단·shelterin 보호·TIF·클론성 증식.
- 대사: flux·에너지 상태·조직 기능.
- 미토콘드리아: mitophagy flux·호흡·mtDNA 안정성.
- 세포 노화·암 감시: 다중 표지·세포 운명·면역 제거·종양성 위험.
- 실제 실험 수행 및 임상 적용은 별도의 윤리·안전·법률 검토 없이는 진행하지 않는다.

## 10. 실패·누락·미확인 원장

| 항목 | 상태 | 처리 |
|---|---|---|
| 후보 패널의 전체 유전자 심볼 정규화 | NOT_RUN | T1 수행 |
| 모든 후보의 UniProt/NCBI ID read-back | NOT_RUN | 추정 ID 입력 금지 |
| 전체 Reactome 경로 구성원 대조 | PARTIAL | T2 수행 |
| 조직별 발현·단백질량 연결 | NOT_RUN | T3 수행 |
| 모든 후보의 AlphaFold 구조 연결 | NOT_RUN | T4 수행 |
| 표적별 독립 기능 검증 | NOT_RUN | 실험 근거 별도 수집 |
| 독립 전문가 검토 | NOT_RUN | 생물정보학·노화생물학·암생물학 관점 필요 |
| 인간 전신 노화 역행 효과 | NOT_ESTABLISHED | 목표와 입증 사실 구분 |

## 11. 결론

이 초기 표적 패널은 유전체 복구, 텔로미어 보호, 영양소 감지, 미토콘드리아 품질 관리, 세포 노화·암 감시를 연결하는 연구 인덱스다. 핵심은 단일 단백질이나 경로의 최대 활성화가 아니라 **정확한 복구, 정상 세포 정체성, 비정상 증식 억제, 조직별 기능과 전신 항상성의 동시 보존**이다.

현재 자료는 후보 경로와 표적을 구성할 근거를 제공하지만, 이 패널을 조절하면 인간의 노화를 역전하거나 완전한 유기육체를 구현할 수 있다는 증거는 아니다.

최종 상태: PROPOSED_NOT_CANONICAL. 문헌·경로 기반 후보 패널. 식별자 전체 정규화, 조직별 데이터 통합, 독립 검토 및 실험 재현은 NOT_RUN.
