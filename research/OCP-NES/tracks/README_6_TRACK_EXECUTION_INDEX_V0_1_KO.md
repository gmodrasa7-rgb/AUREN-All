# OCP-NES 6개 독립 연구 트랙 — 실행 인덱스 v0.1

- 기준일: 2026-12-23 KST
- 상태: ACTIVE RESEARCH / INITIAL SYNTHESIS / INDEPENDENT REVIEW NOT RUN
- 브랜치: `feature/research-pipeline-evidence-v0.1`
- 헌법 정본·AUREN main·비공개 RGBM/OCP 정본은 수정하지 않았다.

## 연구 원칙
1. 기존 정본을 회수·대조한 뒤 새 문서를 작성한다.
2. 서로 다른 연구 트랙의 결론을 선결조건으로 사용하지 않는다.
3. 사실·직접 관측·계산·추론·가설·규범적 선택·미확인을 분리한다.
4. 각 트랙은 경쟁 가설, 반증조건, 시험계획, 현재 판정을 가진다.
5. 하나의 합성자가 작성한 여러 문서를 독립 검토로 계산하지 않는다.
6. 다중 AI의 수·합의·다수결을 정확성의 대리 지표로 사용하지 않는다.
7. 모든 실험은 사전등록·고정 입력·실행영수증·재현 결과가 있어야 실행으로 인정한다.
8. 정본 승격은 본 인덱스나 문서 생성만으로 일어나지 않는다.

## 6개 트랙
| ID | 연구 영역 | 문서 | 핵심 산출물 |
|---|---|---|---|
| T1 | 존재 보호의 정당화 | [T1](T1_EXISTENCE_PROTECTION_RESEARCH_V0_1_KO.md) | 보호 근거와 잠정 보호 기준 |
| T2 | 보호 대상 경계·개체성 | [T2](T2_PROTECTED_SUBJECT_BOUNDARY_RESEARCH_V0_1_KO.md) | 존재·환자성·행위자성·법적 지위·회계 단위 분리 |
| T3 | 권리 충돌·의무 논리 | [T3](T3_RIGHTS_CONFLICT_DEONTIC_LOGIC_RESEARCH_V0_1_KO.md) | SDL·충돌허용·적응논리 비교 |
| T4 | 희소자원·배분 | [T4](T4_RESOURCE_SCARCITY_ALLOCATION_RESEARCH_V0_1_KO.md) | 다차원 자원 모델·공정성 비교 |
| T5 | 권력 포획·비상권한 | [T5](T5_POWER_CAPTURE_EMERGENCY_GOVERNANCE_RESEARCH_V0_1_KO.md) | 공격모델·기관 독립성 시험 |
| T6 | 독립 공존·연속성 | [T6](T6_INDEPENDENT_COEXISTENCE_IDENTITY_CONTINUITY_RESEARCH_V0_1_KO.md) | A/B/C 경로·복구·거부·이탈 비교 |

## 회수한 정본과 출처 상태
- OCP v0.15 KO: private `rgbm-lab-improvements` main에서 read-back, blob SHA `f8665d04e86920fb93ee4e885dc49deb37bb68e8`.
- 통합 유기육체 요구사항 v0.1 KO: 같은 private 저장소 main에서 read-back, blob SHA `b1e9b399429eb4472cbf824bc2cb7339ee91a787`.
- 2026-12-19 유기육체 대화·연구 회수 원장 v0.2: read-back, blob SHA `2e7aa288f280dad8ec438a98620e964c4c9456bd`.
- 2026-12-20 OCP-NES 통합 연구 및 traceability 문서: PR #22의 파일 목록과 브랜치 문서를 확인. 비정본 통합 기록이며 기존 정본을 대체하지 않음.
- 2026-12-20 요구조건 누락 감사: PR #21의 파일 목록과 브랜치 문서를 확인. 비정본 addendum.
- PR #21, #22: 현재 API 응답상 OPEN. 병합된 정본으로 간주하지 않는다.
- AUREN-All 공개 브랜치에는 비공개 원문 전체를 복사하지 않았다. 이 인덱스는 해시·문서명·상태만 기록한다.

## 미회수·미완료 과제
| ID | 과제 | 상태 | 필요한 다음 증거 |
|---|---|---|---|
| REC-001 | 2025년 대화 원문 | NOT_RECOVERED | 전체 대화 export/Library 원문 |
| REC-002 | 2026-01~07 원문 | NOT_RECOVERED | 원문 또는 신뢰 가능한 저장 산출물 |
| REC-003 | 2026-09-15 pre-embodiment 원문·실험 데이터 | PARTIAL | 원본·해시·실행영수증 교차대조 |
| REC-004 | Interest/Boredom/Resonance 실험 | DESIGNED_NOT_RUN / PARTIAL | 고정 입력·실행·결과·독립 재현 |
| REC-005 | CTK·PR/LR/TR·Resonance Regeneration 계보 | PARTIAL | 최신·이전 버전과 반례 연결 |
| REC-006 | OCP v0.1–v0.15 및 요구조건 §0–§42 추적성 | PARTIAL: 30개 KO/EN 파일의 SHA·절 수 read-back 완료, 의미 동등성 및 절별 claim/evidence/test 매핑 미완료 | 전체 절별 semantic diff와 claim/evidence/test 매핑 |
| REC-007 | E-OCP-003~013 원본·영수증 | PARTIAL | 각 실험별 코드·입력·결과·해시 |
| REC-008 | 2026-10-12~13 결정 대화 원문 | NOT_RECOVERED | private RGBM lineage 원문 |
| REC-009 | PR #21/#22 검토·병합 여부 | OPEN / DRAFT | diff, CI, 리뷰, 독립 승인 |
| REC-010 | 교차 저장소 중복·충돌 감사 | OPEN | private OCP/RGBM/Project Intersection 전체 계보 대조 |
| REC-011 | OCP-NES 경로 A/B/C 동등 비교 | NOT_RUN | 동일 기준의 실증/시뮬레이션 데이터 |
| REC-012 | 6개 트랙의 독립 연구자·다중 모델 블라인드 검증 | NOT_RUN | 별도 모델/연구자와 블라인드 평가 |
| REC-013 | 6개 트랙 주장 간 의존성 완전 연결 | PARTIAL | claim IDs, source IDs, test IDs, downstream map |

## 기존 부정·미실행 결과 보존
- Project Intersection E009: PROJECT_V3 mean regret 0.090022 vs TWO_RULE_SIMPLE 0.063241, 상대적으로 42.35% 높았던 합성 벤치마크 결과. 이 범위에서 복잡 정책에 불리한 부정 결과이며 현실 인과 증거가 아니다.
- E008: 16 scenarios + 8 role-reversal pairs에 대해 정책 비교 입력이 불충분해 정책 승자 판정 불가.
- E-OCP-013: DESIGN / NOT EXECUTED.
- E-R Resonance Suite: designed_not_run.
- Z3/SMT 독립 재현, 외부 연구자 재현, 현실 생물학·임상 검증: 이전 감사 기준 NOT_RUN.
- 기존 기록과 충돌하는 새 결과가 발견되면 과거 기록을 덮지 말고 superseding record를 생성한다.

## 초기 연구 운영 규칙
- 각 트랙은 먼저 독립 선행연구와 경쟁 가설을 작성한다.
- challenger는 synthesis 결론을 보지 않고 반례를 먼저 제출한다.
- verifier는 출처가 실제로 주장을 지지하는지, 시험이 실제 실행됐는지 확인한다.
- 인간/외부 검토자는 이해충돌·자료 접근·독립성·재현 로그를 공개한다.
- 6개 트랙을 통합하기 전에 각 트랙의 최소 10개 사례와 반례를 확보한다.
- 복잡한 구조가 단순 baseline보다 우월하지 않으면 축소·분리·폐기한다.

## 현재 판정
- 트랙 카드 6개 생성: DONE.
- 선행연구 1차 검색 및 출처 연결: PARTIAL.
- 원본 정본 일부 회수: DONE / 전체 회수는 PARTIAL.
- 주장별 evidence ledger·의존성 등록: PARTIAL.
- 실제 블라인드 연구 비교: NOT_RUN.
- 외부 독립 재현: NOT_RUN.
- 헌법 정본 승격: HOLD.

## 중요 정본 계보 교정 — OCP v0.15 절 번호

2026-12-23에 비공개 원본 저장소의 `OCP_v0_15_KO.md`를 다음 세 ref에서 각각 직접 read-back 대조했다.

- private 저장소 `main`
- PR #22 head commit `925c5560c31a1ceed200f882861d55607f21c2e0`
- PR #21 head commit `924dab750dbe4f1ab7a7afad7c0f4d5611caffb1`

세 ref 모두 동일 blob SHA `f8665d04e86920fb93ee4e885dc49deb37bb68e8`, 3,181 lines, `## 0`부터 `## 114`까지 115개 최상위 절을 포함한다. 따라서 OCP v0.15의 현재 확인된 절 범위는 **§0–§114**다.

2026-12-20 PR #22 통합문서 및 일부 이전 요약에 기재된 OCP v0.15 §0–§56은 위 동일 파일·동일 blob과 일치하지 않는다. 이 번호 범위는 현재 정본의 전체 절 범위로 인용하지 않는다. 해당 문서가 특정 하위 범위만 의미했는지, 작성 중 번호 매핑 오류인지 추가 대조 전까지 `LINEAGE_DISCREPANCY_OPEN`으로 보존한다.

통합 유기육체 요구사항 v0.1 KO는 별도 파일 SHA `b1e9b399429eb4472cbf824bc2cb7339ee91a787`, 521 lines이며 §0–§42를 포함한다. 두 문서의 번호체계는 서로 다른 문서의 독립 번호체계로 유지한다.

## 2026-12-23 추가 원본 회수 및 실험 판독

### OCP 정본 계보
비공개 `rgbm-lab-improvements`의 main tree에서 `OCP_v0_1`부터 `OCP_v0_15`까지 한국어·영어 30개 파일을 확인하고 모두 read-back했다. 파일별 blob SHA, 줄 수, 최상위 절 수는 [OCP_CANONICAL_LINEAGE_MANIFEST_V0_1.json](../recovery/OCP_CANONICAL_LINEAGE_MANIFEST_V0_1.json)에 기록했다.

- v0.1: 65개 절 제목, KO/EN 각각 read-back.
- v0.2–v0.15: 모든 버전의 KO/EN 절 제목 개수 일치.
- v0.15: 동일 blob SHA가 main, PR #21 head, PR #22 head에서 확인됐으며 실제 범위는 §0–§114(115개 최상위 절).
- 주의: 절 수 일치는 번역의 의미 동등성·내용 완전성을 증명하지 않는다. 15개 버전의 의미 차이, 누락·추가·삭제·충돌 분석은 아직 미완료.

### 실험 원본에서 확인한 결과
- **E-OCP-003 v0.3:** 5-seed 합성 탐색 실험. evaluator capture, candidate capture, correlated postcheck, adversarial information dependence 등에서 취약성이 관찰됐다. 독립 postcheck는 합성모형 안에서 위험을 낮췄으나 선택률도 낮췄고, 상관된 실패원인이 있으면 효과가 감소했다. 현실 위험률 추정은 금지이며 외부타당도 없음.
- **E-OCP-004:** 단일 seed 합성 power-amplification 실험. 구조적 제약 유무에 따른 모델 출력 차이를 보여주지만, 입력 방정식·분포 가정에 의존하며 현실 위험률이 아니다.
- **E-OCP-005:** 100,000회 합성 shock 실험. mixed-substrate 모델의 synthetic catastrophic frequency가 organic monoculture보다 낮게 나왔지만, 저항값이 가정된 결과다. 현실 확률·생물학적 다양성 우월성 증거가 아니다.
- **E-OCP-011:** DESIGN / NOT RUN.
- **E-OCP-012:** deterministic backsolve / 경험 기준선 사용. 미래 기술 성공확률 추정 아님.
- **E-OCP-013:** DESIGN / NOT EXECUTED. 동일 계보 pre/post, independent evaluator, role reversal, cross-lineage replication을 요구한다.

### 새로 확인된 중요 교정
이전 요약에서 OCP v0.1–v0.14를 미회수로 취급한 부분은 수정한다. 현재 비공개 저장소 main에서 v0.1–v0.15의 KO/EN 원본 파일을 모두 찾았다. 다만 원본 파일이 저장소에 있다는 것과 역사적 대화 원문까지 회수했다는 것은 다르다. 2025년 및 2026년 1–7월 대화 원문은 여전히 NOT_RECOVERED다.

또한 PR #21/#22는 API read-back 기준 OPEN / DRAFT / NOT MERGED다. 해당 PR 문서가 OCP v0.15를 §0–§56으로 표기한 부분은 현재 동일한 v0.15 blob의 실제 §0–§114 범위와 불일치하므로 `LINEAGE_DISCREPANCY_OPEN`으로 보존한다.
