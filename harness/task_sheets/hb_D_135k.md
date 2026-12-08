# 업무 분석 과제

당신은 한 제조·유통 회사의 데이터 분석가다. 회사는 CRM, ERP_A, ERP_B, SCM 네 시스템을 쓴다. 아래 질문 30개에 SQLite 데이터베이스를 조회해 답하라.

## 조회 방법 (이 방법만 사용)
`python3 /home/claude/exp/hard/qhb.py RUN_ID "SQL문"` — RUN_ID는 지시받은 값을 그대로 쓴다. 결과는 최대 60행까지 출력된다.
테이블 이름은 아래 스키마의 이름 그대로다.
모든 컬럼은 TEXT로 저장돼 있으므로 숫자 계산 시 CAST가 필요하다.


## 데이터 토큰 한도
이 과제에는 조회 결과로 읽을 수 있는 데이터 양에 한도가 있다: 모든 조회 결과를 합쳐 약 135,000 토큰(글자 수 ÷ 3 기준). 매 조회 결과 끝에 누적 사용량이 표시된다. 한도를 다 쓰면 더 이상 결과가 나오지 않으므로, 그때까지 알아낸 것으로 답을 제출해야 한다.

## 데이터 설명
# 표준화 후 스키마

표준화 후 조건의 AI에게 주는 컨텍스트. 표준용어, 설명, 허용 코드값을 함께 제공한다.

## customer  (standardized/customer.tsv, 2,000행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| customer_id | 고객식별자 | VARCHAR(20) | 전사 공통 고객 식별자 |  |
| customer_name | 고객명 | VARCHAR(200) | 고객(거래처)의 공식 명칭 |  |
| country_code | 국가코드 | VARCHAR(20) | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| customer_segment_code | 고객세그먼트코드 | VARCHAR(20) | 고객 규모/유형 구분 | ENT, SMB, PUB |
| credit_limit_amount | 여신한도금액 | DECIMAL(18,2) | 고객 여신 한도 (USD 기준) |  |
| business_registration_number | 사업자등록번호 | VARCHAR(30) | 사업자 등록번호 (합성값) |  |
| created_date | 생성일자 | DATE | 레코드 최초 등록 일자 |  |
| active_yn | 사용여부 | CHAR(1) | 현재 사용(활성) 여부 | Y, N |
| last_modified_date | 최종수정일자 | DATE | 레코드 최종 변경 일자 |  |

## product  (standardized/product.tsv, 400행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| product_id | 제품식별자 | VARCHAR(20) | 전사 공통 제품 식별자 |  |
| product_name | 제품명 | VARCHAR(200) | 제품 명칭 |  |
| product_category_code | 제품분류코드 | VARCHAR(20) | 제품 대분류 | ELEC, MECH, CHEM, PACK |
| unit_of_measure_code | 단위코드 | VARCHAR(20) | 기본 수량 단위 | EA, KG, BOX |
| list_price_amount | 표준단가금액 | DECIMAL(18,2) | 제품 표준 판매 단가 |  |
| currency_code | 통화코드 | VARCHAR(20) | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| default_vendor_id | 기본공급업체식별자 | VARCHAR(20) | 제품의 기본 공급업체 |  |

## vendor  (standardized/vendor.tsv, 120행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| vendor_id | 공급업체식별자 | VARCHAR(20) | 전사 공통 공급업체 식별자 |  |
| vendor_name | 공급업체명 | VARCHAR(200) | 공급업체 명칭 |  |
| country_code | 국가코드 | VARCHAR(20) | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| payment_terms_code | 지급조건코드 | VARCHAR(20) | 대금 지급 조건 | NET30, NET60, PREPAID |

## plant  (standardized/plant.tsv, 6행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| plant_id | 플랜트식별자 | VARCHAR(20) | 공장/물류센터 식별자 |  |
| plant_name | 플랜트명 | VARCHAR(200) | 공장/물류센터 명칭 |  |
| country_code | 국가코드 | VARCHAR(20) | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| sales_org_code | 영업조직코드 | VARCHAR(20) | 주문을 처리하는 영업조직 | 1000, 2000 |

## sales_order  (standardized/sales_order.tsv, 16,000행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| sales_order_id | 판매주문식별자 | VARCHAR(20) | 전사 공통 판매주문 식별자 |  |
| customer_id | 고객식별자 | VARCHAR(20) | 전사 공통 고객 식별자 |  |
| order_date | 주문일자 | DATE | 판매주문 접수 일자 |  |
| order_status_code | 주문상태코드 | VARCHAR(20) | 판매주문 진행 상태 | OPEN, CONFIRMED, SHIPPED, INVOICED, CANCELLED |
| currency_code | 통화코드 | VARCHAR(20) | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| sales_org_code | 영업조직코드 | VARCHAR(20) | 주문을 처리하는 영업조직 | 1000, 2000 |
| total_net_amount | 총순매출금액 | DECIMAL(18,2) | 주문 품목 순금액 합계 |  |
| last_modified_date | 최종수정일자 | DATE | 레코드 최종 변경 일자 |  |

## sales_order_item  (standardized/sales_order_item.tsv, 38,266행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| sales_order_id | 판매주문식별자 | VARCHAR(20) | 전사 공통 판매주문 식별자 |  |
| order_line_number | 주문품목번호 | INTEGER | 주문 내 품목 순번 |  |
| product_id | 제품식별자 | VARCHAR(20) | 전사 공통 제품 식별자 |  |
| plant_id | 플랜트식별자 | VARCHAR(20) | 공장/물류센터 식별자 |  |
| order_quantity | 주문수량 | INTEGER | 주문 품목 수량 |  |
| unit_price_amount | 판매단가금액 | DECIMAL(18,2) | 주문 통화 기준 판매 단가 |  |
| discount_rate | 할인율 | DECIMAL(5,4) | 품목 할인율 (0~1) |  |
| net_amount | 순매출금액 | DECIMAL(18,2) | 수량 x 단가 x (1-할인율) |  |

## delivery  (standardized/delivery.tsv, 37,750행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| delivery_id | 출하식별자 | VARCHAR(20) | 출하(배송) 문서 식별자 |  |
| sales_order_id | 판매주문식별자 | VARCHAR(20) | 전사 공통 판매주문 식별자 |  |
| order_line_number | 주문품목번호 | INTEGER | 주문 내 품목 순번 |  |
| product_id | 제품식별자 | VARCHAR(20) | 전사 공통 제품 식별자 |  |
| plant_id | 플랜트식별자 | VARCHAR(20) | 공장/물류센터 식별자 |  |
| shipped_quantity | 출하수량 | INTEGER | 출하 수량 |  |
| ship_date | 출하일자 | DATE | 출하(예정) 일자 |  |
| delivery_date | 배송완료일자 | DATE | 고객 인도 완료 일자 |  |
| delivery_status_code | 배송상태코드 | VARCHAR(20) | 출하/배송 진행 상태 | PLANNED, IN_TRANSIT, DELIVERED |
| carrier_code | 운송사코드 | VARCHAR(20) | 운송사 구분 | CARR01, CARR02, CARR03, CARR04 |

## invoice  (standardized/invoice.tsv, 9,945행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| invoice_id | 인보이스식별자 | VARCHAR(20) | 청구 문서 식별자 |  |
| sales_order_id | 판매주문식별자 | VARCHAR(20) | 전사 공통 판매주문 식별자 |  |
| invoice_date | 청구일자 | DATE | 청구 문서 발행 일자 |  |
| invoice_amount | 청구금액 | DECIMAL(18,2) | 청구 공급가액 |  |
| tax_amount | 세액 | DECIMAL(18,2) | 청구 세액 |  |
| currency_code | 통화코드 | VARCHAR(20) | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| payment_due_date | 지급기한일자 | DATE | 대금 지급 기한 |  |
| payment_status_code | 수금상태코드 | VARCHAR(20) | 청구 대금 수금 상태 | UNPAID, PAID, OVERDUE |

## opportunity  (standardized/opportunity.tsv, 15,803행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| opportunity_id | 영업기회식별자 | VARCHAR(20) | CRM 영업기회 식별자 |  |
| customer_id | 고객식별자 | VARCHAR(20) | 전사 공통 고객 식별자 |  |
| opportunity_stage_code | 영업기회단계코드 | VARCHAR(20) | 영업기회 진행 단계 | PROSPECT, PROPOSAL, NEGOTIATION, WON, LOST |
| expected_amount | 예상금액 | DECIMAL(18,2) | 영업기회 예상 수주 금액 |  |
| currency_code | 통화코드 | VARCHAR(20) | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| created_date | 생성일자 | DATE | 레코드 최초 등록 일자 |  |
| opportunity_close_date | 영업기회종료일자 | DATE | 영업기회 종료(예정) 일자 |  |
| sales_order_id | 판매주문식별자 | VARCHAR(20) | 전사 공통 판매주문 식별자 |  |

## purchase_order  (standardized/purchase_order.tsv, 4,848행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| purchase_order_id | 구매주문식별자 | VARCHAR(20) | 구매주문 식별자 |  |
| vendor_id | 공급업체식별자 | VARCHAR(20) | 전사 공통 공급업체 식별자 |  |
| product_id | 제품식별자 | VARCHAR(20) | 전사 공통 제품 식별자 |  |
| plant_id | 플랜트식별자 | VARCHAR(20) | 공장/물류센터 식별자 |  |
| purchase_quantity | 구매수량 | INTEGER | 구매주문 수량 |  |
| purchase_order_date | 구매주문일자 | DATE | 구매주문 발행 일자 |  |
| unit_cost_amount | 구매단가금액 | DECIMAL(18,2) | 구매 단가 (USD) |  |
| currency_code | 통화코드 | VARCHAR(20) | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |

## inventory  (standardized/inventory.tsv, 2,400행)

| 컬럼 | 한글명 | 타입 | 설명 | 허용값 |
|---|---|---|---|---|
| plant_id | 플랜트식별자 | VARCHAR(20) | 공장/물류센터 식별자 |  |
| product_id | 제품식별자 | VARCHAR(20) | 전사 공통 제품 식별자 |  |
| on_hand_quantity | 현재고수량 | INTEGER | 스냅샷 시점 가용 재고 |  |
| snapshot_date | 스냅샷일자 | DATE | 재고 스냅샷 기준 일자 |  |


## 질문
- H01: 2025년(주문일 기준)에 접수된 판매주문 중 취소된 주문은 제외하고, 고객 소재 국가별로 순매출을 USD로 환산해 합산했을 때 순매출이 두 번째로 큰 국가는 어디인가요? 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. 국가는 ISO 2자리 국가코드(예: KR)로 답해 주세요. (단위: 국가코드, 반올림: 해당 없음)
- H02: 2025년 주문(주문일 기준, 취소 주문 제외)의 순매출 전체에서 대기업(ENT) 고객이 차지하는 비중은 몇 %인가요? 금액은 USD로 환산해서 계산해 주세요. 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H03: 취소 주문을 제외한 연간 순매출(주문일 기준, USD 환산)이 2024년 대비 2025년에 몇 % 성장했나요? 감소했다면 음수로 답해 주세요. 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H04: 중소기업(SMB) 고객의 4분기(10~12월 주문분, 취소 주문 제외) 순매출을 USD로 환산했을 때, 2024년 4분기 대비 2025년 4분기 증감률은 몇 %인가요? 감소했다면 음수로 답해 주세요. 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H05: 2025년 주문(취소 주문 제외)의 품목별 순매출을 USD로 환산해 합산했을 때, 전기전자(ELEC) 제품군이 전체에서 차지하는 비중은 몇 %인가요? 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H06: 2025년 주문(취소 주문 제외) 기준으로, 기본 단위가 개(EA)인 제품 중 주문 수량 합계가 가장 많은 제품은 무엇인가요? 제품명으로 답해 주세요. (단위: 제품명, 반올림: 해당 없음)
- H07: 출하일이 2025년인 출하 건 중 아직 출하 예정(PLANNED) 상태인 건은 제외하고, 공장/물류센터별 출하 수량 합계를 냈을 때 가장 많이 출하한 곳은 어디인가요? 공장/물류센터 이름으로 답해 주세요. (단위: 공장/물류센터명, 반올림: 해당 없음)
- H08: Hamburg DC에서 2025년에 출하(출하일 기준)되어 고객 인도까지 완료(DELIVERED)된 출하 건만 대상으로, 평균 배송 리드타임(배송완료일 − 출하일)은 며칠인가요? 출하 건 단위의 단순 평균으로 계산해 주세요. (단위: 일, 반올림: 소수 둘째 자리)
- H09: 2025년에 출하된(출하일 기준) 건 중 고객 인도가 완료(DELIVERED)된 건만 대상으로, 운송사별 출하 건당 평균 배송 리드타임(배송완료일 − 출하일)을 계산했을 때 평균이 가장 긴 운송사는 어디인가요? 운송사 코드(예: CARR01)로 답해 주세요. (단위: 운송사 코드, 반올림: 해당 없음)
- H10: 2025년에 발행된 청구서(인보이스)의 공급가액(세액 제외) 합계 중, 현재 연체(OVERDUE) 상태인 청구서 금액이 차지하는 비중은 몇 %인가요? 금액은 USD로 환산해 주세요. 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H11: 공공기관(PUB) 고객 중에서, 2025년에 발행된 청구서 가운데 현재 연체(OVERDUE) 상태인 금액(공급가액 + 세액, USD 환산) 합계가 가장 큰 고객은 누구인가요? 고객명으로 답해 주세요. 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: 고객명, 반올림: 해당 없음)
- H12: 대기업(ENT) 고객의 영업기회 중 종료일이 2025년이고 결과가 확정된 건(수주 WON 또는 실주 LOST)만 대상으로, 건수 기준 수주율(WON 건수 ÷ (WON + LOST) 건수)은 몇 %인가요? (단위: %, 반올림: 소수 첫째 자리)
- H13: 종료일이 2025년이고 결과가 확정된(수주 WON 또는 실주 LOST) 영업기회를 고객 소재 국가별로 묶어 건수 기준 수주율(WON ÷ (WON + LOST))을 계산했을 때, 수주율이 가장 높은 국가는 어디인가요? ISO 2자리 국가코드로 답해 주세요. (단위: 국가코드, 반올림: 해당 없음)
- H14: 한국(KR) 고객의 현재 진행 중인 영업기회(PROSPECT, PROPOSAL, NEGOTIATION 단계만 포함, WON·LOST 제외)의 예상 수주금액 합계는 USD로 얼마인가요? 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: USD, 반올림: 소수 둘째 자리)
- H15: 2025년 상반기(구매주문일 기준 1월 1일~6월 30일)에 발행된 구매주문의 구매금액(구매수량 × 구매단가, USD)을 공급업체별로 합산했을 때 가장 큰 공급업체는 어디인가요? 공급업체명으로 답해 주세요. (단위: 공급업체명, 반올림: 해당 없음)
- H16: 2024년(구매주문일 기준) 전체 구매금액(구매수량 × 구매단가, USD) 중 지급조건이 60일(NET60)인 공급업체에 대한 구매금액 비중은 몇 %인가요? (단위: %, 반올림: 소수 첫째 자리)
- H17: 각 제품의 기본 공급업체를 기준으로, 2025년 주문(취소 주문 제외)의 품목 순매출(USD 환산)을 공급업체별로 합산했을 때 매출 기여가 가장 큰 공급업체는 어디인가요? 공급업체명으로 답해 주세요. 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: 공급업체명, 반올림: 해당 없음)
- H18: 최신 재고 스냅샷(2026-02-14) 기준으로, 재고 금액(현재고 수량 × 제품 표준단가, USD)을 공장/물류센터별로 합산했을 때 재고 금액이 가장 큰 곳은 어디인가요? 공장/물류센터 이름으로 답해 주세요. (단위: 공장/물류센터명, 반올림: 해당 없음)
- H19: 최신 재고 스냅샷(2026-02-14) 기준으로, 평택 공장에 있는 전기전자(ELEC) 제품의 재고 금액(현재고 수량 × 제품 표준단가) 합계는 USD로 얼마인가요? (단위: USD, 반올림: 소수 둘째 자리)
- H20: 인천 물류센터의 제품별 재고 커버리지(개월)를 '현재고 수량 ÷ 2025년 월평균 출하수량'으로 계산했을 때 커버리지가 가장 짧은 제품은 무엇인가요? 현재고는 2026-02-14 스냅샷을 쓰고, 월평균 출하수량은 인천 물류센터에서 출하일이 2025년인 출하 수량(출하 예정 PLANNED 상태 제외) 합계 ÷ 12로 계산합니다. 2025년 출하 실적이 없는 제품은 제외해 주세요. 제품명으로 답해 주세요. (단위: 제품명, 반올림: 해당 없음)
- H21: 화학(CHEM) 제품군의 2025년 매출총이익률은 몇 %인가요? 매출은 2025년 주문(취소 주문 제외)의 품목 순매출을 USD로 환산한 값, 원가는 주문수량 × 제품별 가중평균 구매단가(전체 기간 구매주문의 구매금액 합계 ÷ 구매수량 합계, USD)로 계산하고, 이익률 = (매출 − 원가) ÷ 매출입니다. 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H22: 중소기업(SMB) 고객의 2025년 주문(취소 주문 제외) 품목 라인 중에서 할인율이 5% 이상인 라인의 비율은 몇 %인가요? 라인 건수 기준으로 계산해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H23: 취소되지 않은 주문만 기준으로 할 때, 첫 주문일이 2025년인 신규 고객은 몇 명인가요? 고객은 한 번씩만 세어 주세요. (단위: 명, 반올림: 정수)
- H24: 2025년에 취소되지 않은 주문이 1건 이상 있는 고객 중, 2024년에도 취소되지 않은 주문이 1건 이상 있었던 고객의 비율(고객 유지율)은 몇 %인가요? 각 고객은 한 번씩만 세어 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H25: 2025년 중 취소되지 않은 판매주문 건수(주문일 기준)가 가장 많았던 달은 언제인가요? YYYY-MM 형식으로 답해 주세요. (단위: 연-월(YYYY-MM), 반올림: 해당 없음)
- H26: 공공기관(PUB) 고객의 2025년 주문(취소 주문 제외) 건당 평균 주문금액(순매출, USD 환산)은 얼마인가요? 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: USD, 반올림: 소수 둘째 자리)
- H27: 현재 비활성(사용 중지) 상태로 등록된 고객 중, 2025년에 취소되지 않은 주문이 1건 이상 있는 고객은 몇 명인가요? (단위: 명, 반올림: 정수)
- H28: 현재 미수 상태(UNPAID 또는 OVERDUE)인 청구서 금액(공급가액 + 세액, USD 환산)을 고객별로 합산했을 때, 미수 잔액이 해당 고객 여신한도(USD)의 10%를 초과하는 고객은 몇 명인가요? 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: 명, 반올림: 정수)
- H29: 2025년 주문(취소 주문 제외)의 품목 순매출(USD 환산) 중 한국 소재 공장/물류센터(인천 물류센터, 평택 공장, 부산 물류센터)에 배정된 품목이 차지하는 비중은 몇 %인가요? 환율은 1 USD = 1,350 KRW = 150 JPY = 7.2 CNY, 1 EUR = 1.08 USD로 고정 적용해 주세요. (단위: %, 반올림: 소수 첫째 자리)
- H30: Texas Plant에 배정된 2025년 주문(주문일 기준, 취소 주문 제외) 품목의 주문수량 합계 대비, 해당 품목들 중 고객 인도가 완료(DELIVERED)된 출하 수량 합계의 비율(납품 이행률)은 몇 %인가요? (단위: %, 반올림: 소수 첫째 자리)

## 답 형식
답을 `/home/claude/exp/hard/runs_b/out_RUN_ID.json` 파일에 JSON 객체 하나로 쓴다. 예: {"H01": "KR", "H02": 12.3}
숫자는 질문이 요구한 단위·자릿수의 JSON 숫자로(쉼표·단위 없이), 이름은 데이터에 있는 그대로의 문자열로 쓴다. 답을 구하지 못한 질문은 null.
