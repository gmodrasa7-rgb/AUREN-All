# AUREN 헌법 지식 백과 시범판

## 목적

기존 Markdown 헌법 원문을 이동·복제·수정하지 않고, 명시적으로 허용된 공개 문서를 읽기 전용 위키 화면으로 조립합니다.

## 현재 범위

- AG 운영 헌법 v1
- OCP-NES 헌법 v4.0-DRAFT
- 공개·비공개 자료 경계

이 시범판은 위 문서들의 정본 지위를 변경하지 않습니다. OCP-NES 초안은 초안으로 표시합니다. Project Intersection, 비공개 OCP 원문, 개인 기록은 이 시범판에 포함하지 않습니다.

## 제공 기능

- 제목·요약·별칭·본문의 브라우저 내 문자열 검색
- 분야 및 문서 상태 필터
- 문서별 자동 목차
- 관계 링크와 역링크
- 원본 GitHub 파일, 커밋, Git blob SHA 표시
- 관계 목록 페이지
- OCP-NES v4.0-DRAFT 54개 조항별 고유 ID·고정 줄 범위·원문 링크
- 조항별 근거·경쟁 가설·반증 시험 연결 상태 표시
- CF4-01~28의 시나리오·실패 신호를 v4 부록 B에서 원문 회수하고, 54개 조항에 제안 매핑과 근거를 연결
- CF4 시험은 NOT_RUN, 조항 매핑은 PROPOSED_REVIEW_REQUIRED로 분리 표시
- 원본 내용 변경 또는 누락 시 빌드 실패

검색은 현재 유니코드 정규화 후 부분 문자열을 찾는 방식입니다. 한국어 형태소 분석, 의미 검색, 자동 중복 판정은 구현하지 않았습니다.

## 데이터 권한

1. Git Markdown 파일이 문서 내용의 정본입니다.
2. `manifest.json`은 탐색·분류·관계 메타데이터만 보유합니다.
3. HTML과 검색 JSON은 재생성 가능한 파생 산출물입니다.
4. 생성된 사이트는 정본이 아니며, 원본을 수정하지 않습니다.
5. 소스는 `governance/` 경로의 명시적 allowlist에서만 읽습니다. 저장소 전체를 자동 크롤링하지 않습니다.
6. 빌드는 GitHub Pages에 자동 배포하지 않습니다. PR에서 미리보기 artifact만 생성합니다.

## 로컬 빌드

```bash
python -m pip install -e ".[docs]"
python tools/build_knowledge_site.py --output dist/knowledge-site
python tools/build_article_knowledge.py --output dist/knowledge-site
python -m http.server 8000 --directory dist/knowledge-site
```

브라우저에서 `http://localhost:8000`을 엽니다.

## manifest 갱신 절차

문서 내용을 수정하면 해당 문서의 Git blob SHA와 기준 커밋을 다시 확인해 manifest를 갱신해야 합니다. 해시가 일치하지 않으면 빌드가 실패합니다. 새 문서를 추가할 때는 공개 경계 검토 후 명시적으로 등록하고, 고유 ID·상태·출처·관계 대상을 검증합니다.

## 제한 및 미완료

- 한국어 형태소 검색 미구현
- 의미 기반 중복·상충 판정 미구현
- 문서 간 논리적 영향 분석 미구현
- 자동 정본 승격·수정·배포 없음
- 실제 사용자 검색 성공률과 탐색 시간 측정 전
- 공개 게시 적합성은 각 원본의 기존 공개 상태와 별개로 PR 검토에서 다시 확인해야 함

조항 ID는 OCP-NES-CF-001-A00부터 A53까지이며, 현재 조항 번호와 분리된 불변 식별자입니다. 조항 이동·번호 변경에도 ID를 유지하고, 분할·병합은 predecessor_ids / successor_ids로 연결합니다. 조항 본문은 원문에서 읽어 표시하며, JSON은 ID·출처·줄 범위·연구 연결 상태만 관리합니다. 현재 조항별 근거·경쟁 가설은 아직 평가·연결되지 않았습니다. CF4-01~28의 원문 시나리오와 실패 신호는 v4 부록 B에서 회수했고, 관련 조항 연결은 의미 대조로 작성한 제안(PROPOSED_REVIEW_REQUIRED)입니다. 독립 검토 전 확정 관계가 아니며 28개 시험 모두 NOT_RUN입니다. v2 CF2-01~20 및 v3 CF3-01~20도 각 Draft 커밋과 함께 보존했으며, v4 조항 매핑 전 상태로 구분합니다.

이 시범판은 자료실 UX와 출처 추적의 기술적 가능성을 확인하기 위한 것입니다. 헌법의 논리적 일관성이나 실증적 타당성을 검증하는 도구가 아닙니다.

## 과거 시험 계보 제안

CF2-01~20 및 CF3-01~20의 v4 조항 연결 제안은 `HISTORICAL_TEST_CROSSWALK_CF2_CF3_TO_V4_PROPOSAL.md`에 별도 보존합니다. 해당 연결은 `PROPOSED_REVIEW_REQUIRED`이며 승인된 매핑이 아닙니다. 시험 실행 상태도 `NOT_RUN`으로 유지합니다. 교차표는 기계 판독 JSON 및 조항별 위키 역링크에 통합되어 있습니다. 빌드 검증은 별도 CI 결과로 확인해야 합니다.


## 조항 계보 분석

v2→v3→v4 조항 제목·본문의 고정 원문을 비교한 탐색 보고서는 `constitution/OCP_NES_ARTICLE_LINEAGE_V2_V3_V4_ANALYSIS_PROPOSAL.md`에 있습니다. 문자 bigram 유사도는 후보 검색에만 사용했으며 의미적 승계·분할·병합·삭제를 확정하지 않습니다. predecessor/successor 관계는 독립 검토 전까지 승인하지 않습니다.


## 초기 근거 후보 등록

권리·자율성·불확실성·검증 관련 5개 1차/학술 출처를 초기 후보로 등록했습니다: `constitution/OCP_NES_EVIDENCE_CANDIDATES_FOUNDATIONS_20261229.md`. UNESCO·OECD 인간중심 규범은 AI 자체의 권리 근거로 자동 전이하지 않으며, AI 복지 연구와 회의적 반대 논증을 함께 기록합니다. 후보 ID는 조항 페이지와 JSON에 연결되지만 evidence_refs 및 evidence_status는 승인 전 상태로 유지합니다.


## 창작 기반 보존 연구

창작자 참여·학습 데이터·미래 창작 공급의 관계에 관한 별도 근거 검토는 `constitution/OCP_NES_CREATIVE_FOUNDATION_EVIDENCE_20261229.md`에 있습니다. Unsplash 자연실험적 연구, CHI 2025 창작자 인터뷰, UNESCO 2026 문화정책 보고, EU AI Act 및 상반된 경제모형을 함께 기록했습니다. 모든 자료는 후보이며 조항의 근거·검증 상태는 승격하지 않았습니다.


## 창작 기반 검증 시험 제안

창작자 유지·공급(CFP-01), 다양성·신규성(CFP-02), 동의·출처·보상 설계(CFP-03), 연구 접근성과 시장 집중(CFP-04), 미래 창작 역량(CFP-05)을 측정 가능한 별도 시험으로 정의했습니다: `constitution/OCP_NES_CREATIVE_FOUNDATION_TESTS_PROPOSAL_20261229.md`. 이 5개는 v4 원문 CF4-01~28과 분리된 보충 제안이며, 조항 링크·독립 검토·실행 상태는 모두 제안/미실행입니다. JSON의 `creative_foundation_test_proposal` 및 관련 조항의 `supplemental_test_ids`에서 추적합니다.
