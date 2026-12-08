# 업무 분석 과제

당신은 한 제조·유통 회사의 데이터 분석가다. 회사는 CRM, ERP_A, ERP_B, SCM 네 시스템을 쓴다. 아래 질문 30개에 SQLite 데이터베이스를 조회해 답하라.

## 조회 방법 (이 방법만 사용)
`python3 /home/claude/exp/hard/qh.py RUN_ID "SQL문"` — RUN_ID는 지시받은 값을 그대로 쓴다. 결과는 최대 60행까지 출력된다.
테이블 이름은 `시스템__테이블` 형식이다 (예: ERP_A__CUST_MST). 스키마의 `ERP_A.CUST_MST`는 `ERP_A__CUST_MST`로 조회한다.
모든 컬럼은 TEXT로 저장돼 있으므로 숫자 계산 시 CAST가 필요하다.

## 데이터 설명
# 스키마 (표준 매핑 적용)

일부 테이블은 컬럼 이름을 전사 표준용어로 바꾸고 뜻을 붙였다. **값은 원본 그대로이며 표준값으로 변환되지 않았다** — '표준 허용값'은 표준 기준일 뿐, 실제 값은 시스템마다 다른 표기일 수 있다. 나머지 테이블은 원본 그대로다.

## CRM.Account  (CRM/Account, 2,039행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| customer_id | X_Id | 고객식별자 | 전사 공통 고객 식별자 |  |
| customer_name | Name | 고객명 | 고객(거래처)의 공식 명칭 |  |
| country_code | X_BillingCountry | 국가코드 | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| customer_segment_code | Sgmnt__c | 고객세그먼트코드 | 고객 규모/유형 구분 | ENT, SMB, PUB |
| credit_limit_amount | CreditLimitc | 여신한도금액 | 고객 여신 한도 (USD 기준) |  |
| business_registration_number | TaxId__c | 사업자등록번호 | 사업자 등록번호 (합성값) |  |
| created_date | CreatedDate | 생성일자 | 레코드 최초 등록 일자 |  |
| last_modified_date | LastModifiedDate2 | 최종수정일자 | 레코드 최종 변경 일자 |  |
| active_yn | IsActive | 사용여부 | 현재 사용(활성) 여부 | Y, N |
| customer_id_2 | ErpCustomerNo__c | 고객식별자 | 전사 공통 고객 식별자 |  |

## CRM.AccountHistory  (CRM/AccountHistory, 1,712행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, ChangeSeq__c, ChangedDate

## CRM.AccountHistory_2  (CRM/AccountHistory_2, 1,712행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, ChangeSeq__c, ChangedDate

## CRM.AccountHistory_3  (CRM/AccountHistory_3, 1,712행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, ChangeSeq__c, ChangedDate

## CRM.AccountHistory_4  (CRM/AccountHistory_4, 1,712행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, ChangeSeq__c, ChangedDate

## CRM.AccountHistory_5  (CRM/AccountHistory_5, 1,712행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, ChangeSeq__c, ChangedDate

## CRM.Account__Archive20  (CRM/Account__Archive20, 1,541행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c

## CRM.Account__Archive21  (CRM/Account__Archive21, 1,857행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c

## CRM.Account__Archive22  (CRM/Account__Archive22, 1,635행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c

## CRM.Account__Archive23  (CRM/Account__Archive23, 1,600행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c

## CRM.Account__Archive24  (CRM/Account__Archive24, 1,577행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c

## CRM.Account__Staging  (CRM/Account__Staging, 2,283행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, SyncStatus__c

## CRM.Account__Staging_2  (CRM/Account__Staging_2, 2,283행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, SyncStatus__c

## CRM.Account__Staging_3  (CRM/Account__Staging_3, 2,283행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, SyncStatus__c

## CRM.Account__Staging_4  (CRM/Account__Staging_4, 2,283행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, SyncStatus__c

## CRM.Account__Staging_5  (CRM/Account__Staging_5, 2,283행)
컬럼: X_Id, Name, X_BillingCountry, Sgmnt__c, CreditLimitc, TaxId__c, CreatedDate, LastModifiedDate2, IsActive, ErpCustomerNo__c, SyncStatus__c

## CRM.CsContract__c  (CRM/CsContract__c, 300행)
컬럼: CntrNo__c, CustNo__c, StDt__c, EndDt__c, CntrAmt__c, St__c

## CRM.CsContract__c_2  (CRM/CsContract__c_2, 300행)
컬럼: CntrNo__c, CustNo__c, StDt__c, EndDt__c, CntrAmt__c, St__c

## CRM.CsContract__c_3  (CRM/CsContract__c_3, 300행)
컬럼: CntrNo__c, CustNo__c, StDt__c, EndDt__c, CntrAmt__c, St__c

## CRM.CsVoc__c  (CRM/CsVoc__c, 500행)
컬럼: VocNo__c, CustNo__c, RcvDt__c, VocTp__c, St__c

## CRM.CsVoc__c_2  (CRM/CsVoc__c_2, 500행)
컬럼: VocNo__c, CustNo__c, RcvDt__c, VocTp__c, St__c

## CRM.FiCctr__c  (CRM/FiCctr__c, 12행)
컬럼: Cctr__c, CctrNm__c, OrgCd__c, UseYn__c

## CRM.FiCctr__c_2  (CRM/FiCctr__c_2, 12행)
컬럼: Cctr__c, CctrNm__c, OrgCd__c, UseYn__c

## CRM.FiCctr__c_3  (CRM/FiCctr__c_3, 12행)
컬럼: Cctr__c, CctrNm__c, OrgCd__c, UseYn__c

## CRM.FiCloseLog__c  (CRM/FiCloseLog__c, 40행)
컬럼: ClsYm__c, StepCd__c, St__c, RunDtm__c

## CRM.FiCloseLog__c_2  (CRM/FiCloseLog__c_2, 40행)
컬럼: ClsYm__c, StepCd__c, St__c, RunDtm__c

## CRM.FiFxRate__c  (CRM/FiFxRate__c, 400행)
컬럼: BaseDt__c, FrCurr__c, ToCurr__c, Rt__c

## CRM.FiFxRate__c_2  (CRM/FiFxRate__c_2, 400행)
컬럼: BaseDt__c, FrCurr__c, ToCurr__c, Rt__c

## CRM.FiFxRate__c_3  (CRM/FiFxRate__c_3, 400행)
컬럼: BaseDt__c, FrCurr__c, ToCurr__c, Rt__c

## CRM.GlJrnlH__c  (CRM/GlJrnlH__c, 500행)
컬럼: JrnlNo__c, PstDt__c, DocTp__c, Curr__c, TotAmt__c, St__c

## CRM.GlJrnlH__c_2  (CRM/GlJrnlH__c_2, 500행)
컬럼: JrnlNo__c, PstDt__c, DocTp__c, Curr__c, TotAmt__c, St__c

## CRM.HrEdu__c  (CRM/HrEdu__c, 180행)
컬럼: EduNo__c, EmpNo__c, CrsNm__c, StDt__c, CmplYn__c, Hr__c

## CRM.HrEdu__c_2  (CRM/HrEdu__c_2, 180행)
컬럼: EduNo__c, EmpNo__c, CrsNm__c, StDt__c, CmplYn__c, Hr__c

## CRM.HrEdu__c_3  (CRM/HrEdu__c_3, 180행)
컬럼: EduNo__c, EmpNo__c, CrsNm__c, StDt__c, CmplYn__c, Hr__c

## CRM.HrEval__c  (CRM/HrEval__c, 150행)
컬럼: EmpNo__c, EvalYy__c, Grd__c, Scr__c

## CRM.HrEval__c_2  (CRM/HrEval__c_2, 150행)
컬럼: EmpNo__c, EvalYy__c, Grd__c, Scr__c

## CRM.HrLeave__c  (CRM/HrLeave__c, 200행)
컬럼: LvNo__c, EmpNo__c, LvTp__c, StDt__c, EndDt__c, Days__c, AprvSt__c

## CRM.HrLeave__c_2  (CRM/HrLeave__c_2, 200행)
컬럼: LvNo__c, EmpNo__c, LvTp__c, StDt__c, EndDt__c, Days__c, AprvSt__c

## CRM.MkCampRslt__c  (CRM/MkCampRslt__c, 500행)
컬럼: CampId__c, BaseDt__c, SendCnt__c, OpenCnt__c, ClkCnt__c, Cost__c

## CRM.MkCampRslt__c_2  (CRM/MkCampRslt__c_2, 500행)
컬럼: CampId__c, BaseDt__c, SendCnt__c, OpenCnt__c, ClkCnt__c, Cost__c

## CRM.MkCamp__c  (CRM/MkCamp__c, 40행)
컬럼: CampId__c, CampNm__c, Chnl__c, StDt__c, EndDt__c, BdgAmt__c

## CRM.MkCamp__c_2  (CRM/MkCamp__c_2, 40행)
컬럼: CampId__c, CampNm__c, Chnl__c, StDt__c, EndDt__c, BdgAmt__c

## CRM.MkSendLog__c  (CRM/MkSendLog__c, 800행)
컬럼: SendId__c, CampId__c, CustNo__c, SendDtm__c, Rslt__c

## CRM.MkSendLog__c_2  (CRM/MkSendLog__c_2, 800행)
컬럼: SendId__c, CampId__c, CustNo__c, SendDtm__c, Rslt__c

## CRM.MmGr__c  (CRM/MmGr__c, 900행)
컬럼: GrNo__c, PoNo__c, GrDt__c, GrQty__c, Plnt__c, InspSt__c

## CRM.MmGr__c_2  (CRM/MmGr__c_2, 900행)
컬럼: GrNo__c, PoNo__c, GrDt__c, GrQty__c, Plnt__c, InspSt__c

## CRM.MmGr__c_3  (CRM/MmGr__c_3, 900행)
컬럼: GrNo__c, PoNo__c, GrDt__c, GrQty__c, Plnt__c, InspSt__c

## CRM.MmPrH__c  (CRM/MmPrH__c, 400행)
컬럼: PrNo__c, OrgCd__c, ReqDt__c, Stat__c

## CRM.MmPrH__c_2  (CRM/MmPrH__c_2, 400행)
컬럼: PrNo__c, OrgCd__c, ReqDt__c, Stat__c

## CRM.MmVndrCntr__c  (CRM/MmVndrCntr__c, 80행)
컬럼: CntrNo__c, VndrNo__c, StDt__c, EndDt__c, PayTerm__c

## CRM.MmVndrCntr__c_2  (CRM/MmVndrCntr__c_2, 80행)
컬럼: CntrNo__c, VndrNo__c, StDt__c, EndDt__c, PayTerm__c

## CRM.MmVndrEval__c  (CRM/MmVndrEval__c, 160행)
컬럼: VndrNo__c, EvalYm__c, QltScr__c, DlvScr__c, Grd__c

## CRM.MmVndrEval__c_2  (CRM/MmVndrEval__c_2, 160행)
컬럼: VndrNo__c, EvalYm__c, QltScr__c, DlvScr__c, Grd__c

## CRM.Opportunity  (CRM/Opportunity, 16,196행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| opportunity_id | Id_X | 영업기회식별자 | CRM 영업기회 식별자 |  |
| customer_id | AccountId | 고객식별자 | 전사 공통 고객 식별자 |  |
| opportunity_stage_code | StageName | 영업기회단계코드 | 영업기회 진행 단계 | PROSPECT, PROPOSAL, NEGOTIATION, WON, LOST |
| expected_amount | Amount | 예상금액 | 영업기회 예상 수주 금액 |  |
| currency_code | CurrencyIsoCode | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| created_date | CrtdDt | 생성일자 | 레코드 최초 등록 일자 |  |
| opportunity_close_date | CloseDate | 영업기회종료일자 | 영업기회 종료(예정) 일자 |  |
| sales_order_id | ErpOrderNo__c | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |

## CRM.OpportunityHistory  (CRM/OpportunityHistory, 13,603행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, ChangeSeq__c, ChangedDate

## CRM.OpportunityHistory_2  (CRM/OpportunityHistory_2, 13,603행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, ChangeSeq__c, ChangedDate

## CRM.OpportunityHistory_3  (CRM/OpportunityHistory_3, 13,603행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, ChangeSeq__c, ChangedDate

## CRM.OpportunityHistory_4  (CRM/OpportunityHistory_4, 13,603행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, ChangeSeq__c, ChangedDate

## CRM.OpportunityHistory_5  (CRM/OpportunityHistory_5, 13,603행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, ChangeSeq__c, ChangedDate

## CRM.Opportunity__Archive20  (CRM/Opportunity__Archive20, 11,433행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c

## CRM.Opportunity__Archive21  (CRM/Opportunity__Archive21, 12,994행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c

## CRM.Opportunity__Archive22  (CRM/Opportunity__Archive22, 13,928행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c

## CRM.Opportunity__Archive23  (CRM/Opportunity__Archive23, 13,323행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c

## CRM.Opportunity__Archive24  (CRM/Opportunity__Archive24, 14,494행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c

## CRM.Opportunity__Staging  (CRM/Opportunity__Staging, 18,139행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, SyncStatus__c

## CRM.Opportunity__Staging_2  (CRM/Opportunity__Staging_2, 18,139행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, SyncStatus__c

## CRM.Opportunity__Staging_3  (CRM/Opportunity__Staging_3, 18,139행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, SyncStatus__c

## CRM.Opportunity__Staging_4  (CRM/Opportunity__Staging_4, 18,139행)
컬럼: Id_X, AccountId, StageName, Amount, CurrencyIsoCode, CrtdDt, CloseDate, ErpOrderNo__c, SyncStatus__c

## CRM.PicklistLabel__c  (CRM/PicklistLabel__c, 3행)
컬럼: GroupKey__c, Value__c, Label__c

## CRM.PpBom__c  (CRM/PpBom__c, 400행)
컬럼: PrntMatl__c, ChldMatl__c, Qty__c, Uom__c, VldFr__c

## CRM.PpBom__c_2  (CRM/PpBom__c_2, 400행)
컬럼: PrntMatl__c, ChldMatl__c, Qty__c, Uom__c, VldFr__c

## CRM.PpOrd__c  (CRM/PpOrd__c, 400행)
컬럼: PrdOrdNo__c, MatlNo__c, PlnQty__c, ActQty__c, StDt__c, EndDt__c, Stat__c

## CRM.PpOrd__c_2  (CRM/PpOrd__c_2, 400행)
컬럼: PrdOrdNo__c, MatlNo__c, PlnQty__c, ActQty__c, StDt__c, EndDt__c, Stat__c

## CRM.PpRslt__c  (CRM/PpRslt__c, 800행)
컬럼: RsltNo__c, PrdOrdNo__c, WrkDt__c, GoodQty__c, NgQty__c, WrkHr__c

## CRM.PpRslt__c_2  (CRM/PpRslt__c_2, 800행)
컬럼: RsltNo__c, PrdOrdNo__c, WrkDt__c, GoodQty__c, NgQty__c, WrkHr__c

## CRM.QmCapa__c  (CRM/QmCapa__c, 100행)
컬럼: CapaNo__c, DefNo__c, DueDt__c, ClsDt__c, St__c

## CRM.QmCapa__c_2  (CRM/QmCapa__c_2, 100행)
컬럼: CapaNo__c, DefNo__c, DueDt__c, ClsDt__c, St__c

## CRM.QmCapa__c_3  (CRM/QmCapa__c_3, 100행)
컬럼: CapaNo__c, DefNo__c, DueDt__c, ClsDt__c, St__c

## CRM.SdPlanMm__c  (CRM/SdPlanMm__c, 140행)
컬럼: Ym__c, SlsOrg__c, PlnAmt__c, PlnQty__c

## CRM.SdPlanMm__c_2  (CRM/SdPlanMm__c_2, 140행)
컬럼: Ym__c, SlsOrg__c, PlnAmt__c, PlnQty__c

## CRM.SdQuotD__c  (CRM/SdQuotD__c, 2,000행)
컬럼: QtNo__c, Seq__c, MatlNo__c, Qty__c, Uprc__c

## CRM.SdQuotD__c_2  (CRM/SdQuotD__c_2, 2,000행)
컬럼: QtNo__c, Seq__c, MatlNo__c, Qty__c, Uprc__c

## CRM.SdQuotD__c_3  (CRM/SdQuotD__c_3, 2,000행)
컬럼: QtNo__c, Seq__c, MatlNo__c, Qty__c, Uprc__c

## CRM.SdReturn__c  (CRM/SdReturn__c, 300행)
컬럼: RtnNo__c, SoNo__c, MatlNo__c, RtnDt__c, RsnCd__c, RtnQty__c

## CRM.SdReturn__c_2  (CRM/SdReturn__c_2, 300행)
컬럼: RtnNo__c, SoNo__c, MatlNo__c, RtnDt__c, RsnCd__c, RtnQty__c

## CRM.SvReq__c  (CRM/SvReq__c, 600행)
컬럼: ReqNo__c, CustNo__c, MatlNo__c, ReqDt__c, ClsDt__c, Tp__c, Pri__c, St__c

## CRM.SvReq__c_2  (CRM/SvReq__c_2, 600행)
컬럼: ReqNo__c, CustNo__c, MatlNo__c, ReqDt__c, ClsDt__c, Tp__c, Pri__c, St__c

## CRM.SvReq__c_3  (CRM/SvReq__c_3, 600행)
컬럼: ReqNo__c, CustNo__c, MatlNo__c, ReqDt__c, ClsDt__c, Tp__c, Pri__c, St__c

## CRM.SvSurvey__c  (CRM/SvSurvey__c, 400행)
컬럼: ReqNo__c, SrvyDt__c, Scr__c, Nps__c

## CRM.SvSurvey__c_2  (CRM/SvSurvey__c_2, 400행)
컬럼: ReqNo__c, SrvyDt__c, Scr__c, Nps__c

## CRM.SvSurvey__c_3  (CRM/SvSurvey__c_3, 400행)
컬럼: ReqNo__c, SrvyDt__c, Scr__c, Nps__c

## CRM.SyBatchLog__c  (CRM/SyBatchLog__c, 600행)
컬럼: JobId__c, JobNm__c, RunDtm__c, St__c, RowCnt__c

## CRM.SyBatchLog__c_2  (CRM/SyBatchLog__c_2, 600행)
컬럼: JobId__c, JobNm__c, RunDtm__c, St__c, RowCnt__c

## CRM.SyBatchLog__c_3  (CRM/SyBatchLog__c_3, 600행)
컬럼: JobId__c, JobNm__c, RunDtm__c, St__c, RowCnt__c

## CRM.SyCal__c  (CRM/SyCal__c, 700행)
컬럼: CalDt__c, Dow__c, HldyYn__c, BizDaySeq__c

## CRM.SyCal__c_2  (CRM/SyCal__c_2, 700행)
컬럼: CalDt__c, Dow__c, HldyYn__c, BizDaySeq__c

## CRM.SyUser__c  (CRM/SyUser__c, 60행)
컬럼: UsrId__c, UsrNm__c, LockYn__c, LastLgnDtm__c

## CRM.SyUser__c_2  (CRM/SyUser__c_2, 60행)
컬럼: UsrId__c, UsrNm__c, LockYn__c, LastLgnDtm__c

## CRM.SyUser__c_3  (CRM/SyUser__c_3, 60행)
컬럼: UsrId__c, UsrNm__c, LockYn__c, LastLgnDtm__c

## CRM.TrFrtCost__c  (CRM/TrFrtCost__c, 700행)
컬럼: ShpNo__c, Carr__c, FrtAmt__c, SetlYm__c, SetlSt__c

## CRM.TrFrtCost__c_2  (CRM/TrFrtCost__c_2, 700행)
컬럼: ShpNo__c, Carr__c, FrtAmt__c, SetlYm__c, SetlSt__c

## CRM.TrFrtCost__c_3  (CRM/TrFrtCost__c_3, 700행)
컬럼: ShpNo__c, Carr__c, FrtAmt__c, SetlYm__c, SetlSt__c

## CRM.TrVehicle__c  (CRM/TrVehicle__c, 50행)
컬럼: VhclNo__c, VhclTp__c, Carr__c, Capa__c, UseYn__c

## CRM.TrVehicle__c_2  (CRM/TrVehicle__c_2, 50행)
컬럼: VhclNo__c, VhclTp__c, Carr__c, Capa__c, UseYn__c

## CRM.WhPick__c  (CRM/WhPick__c, 900행)
컬럼: PickNo__c, ShpNo__c, MatlNo__c, Qty__c, PickSt__c

## CRM.WhPick__c_2  (CRM/WhPick__c_2, 900행)
컬럼: PickNo__c, ShpNo__c, MatlNo__c, Qty__c, PickSt__c

## CRM.WhPick__c_3  (CRM/WhPick__c_3, 900행)
컬럼: PickNo__c, ShpNo__c, MatlNo__c, Qty__c, PickSt__c

## ERP_A.BILL_DOC  (ERP_A/BILL_DOC, 6,411행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| invoice_id | BILL_NO | 인보이스식별자 | 청구 문서 식별자 |  |
| sales_order_id | REF_SO_NO_OLD | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |
| invoice_date | BILL_DT | 청구일자 | 청구 문서 발행 일자 |  |
| invoice_amount | BILL_AMT | 청구금액 | 청구 공급가액 |  |
| tax_amount | TAX_AMT | 세액 | 청구 세액 |  |
| currency_code | BILL_CURR | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| payment_due_date | DUE_DT | 지급기한일자 | 대금 지급 기한 |  |
| payment_status_code | PAY_STAT_1 | 수금상태코드 | 청구 대금 수금 상태 | UNPAID, PAID, OVERDUE |

## ERP_A.BILL_DOC_BAK20  (ERP_A/BILL_DOC_BAK20, 5,576행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1

## ERP_A.BILL_DOC_BAK21  (ERP_A/BILL_DOC_BAK21, 5,206행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1

## ERP_A.BILL_DOC_BAK22  (ERP_A/BILL_DOC_BAK22, 4,785행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1

## ERP_A.BILL_DOC_BAK23  (ERP_A/BILL_DOC_BAK23, 5,637행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1

## ERP_A.BILL_DOC_BAK24  (ERP_A/BILL_DOC_BAK24, 5,969행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1

## ERP_A.BILL_DOC_HIS  (ERP_A/BILL_DOC_HIS, 5,384행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, CHG_SEQ, CHG_DTM

## ERP_A.BILL_DOC_HIS_2  (ERP_A/BILL_DOC_HIS_2, 5,384행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, CHG_SEQ, CHG_DTM

## ERP_A.BILL_DOC_HIS_3  (ERP_A/BILL_DOC_HIS_3, 5,384행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, CHG_SEQ, CHG_DTM

## ERP_A.BILL_DOC_HIS_4  (ERP_A/BILL_DOC_HIS_4, 5,384행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, CHG_SEQ, CHG_DTM

## ERP_A.BILL_DOC_HIS_5  (ERP_A/BILL_DOC_HIS_5, 5,384행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, CHG_SEQ, CHG_DTM

## ERP_A.CS_CONTRACT  (ERP_A/CS_CONTRACT, 300행)
컬럼: CNTR_NO, CUST_NO, ST_DT, END_DT, CNTR_AMT, ST

## ERP_A.CS_CONTRACT_2  (ERP_A/CS_CONTRACT_2, 300행)
컬럼: CNTR_NO, CUST_NO, ST_DT, END_DT, CNTR_AMT, ST

## ERP_A.CS_VOC  (ERP_A/CS_VOC, 500행)
컬럼: VOC_NO, CUST_NO, RCV_DT, VOC_TP, ST

## ERP_A.CS_VOC_2  (ERP_A/CS_VOC_2, 500행)
컬럼: VOC_NO, CUST_NO, RCV_DT, VOC_TP, ST

## ERP_A.CS_VOC_3  (ERP_A/CS_VOC_3, 500행)
컬럼: VOC_NO, CUST_NO, RCV_DT, VOC_TP, ST

## ERP_A.CUST_MST  (ERP_A/CUST_MST, 1,348행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| customer_id | CUST_NO | 고객식별자 | 전사 공통 고객 식별자 |  |
| customer_name | CUST_NM | 고객명 | 고객(거래처)의 공식 명칭 |  |
| country_code | NATN_CD | 국가코드 | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| customer_segment_code | CUST_GRP | 고객세그먼트코드 | 고객 규모/유형 구분 | ENT, SMB, PUB |
| credit_limit_amount | CR_LMT_AMT | 여신한도금액 | 고객 여신 한도 (USD 기준) |  |
| business_registration_number | BIZ_REG_NO | 사업자등록번호 | 사업자 등록번호 (합성값) |  |
| created_date | REGDT | 생성일자 | 레코드 최초 등록 일자 |  |
| last_modified_date | CHG_DT | 최종수정일자 | 레코드 최종 변경 일자 |  |
| active_yn | USE_YN | 사용여부 | 현재 사용(활성) 여부 | Y, N |
| CLNT | CLNT | (표준 매핑 없음) | | |

## ERP_A.CUST_MST_BAK20  (ERP_A/CUST_MST_BAK20, 1,048행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT

## ERP_A.CUST_MST_BAK21  (ERP_A/CUST_MST_BAK21, 980행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT

## ERP_A.CUST_MST_BAK22  (ERP_A/CUST_MST_BAK22, 1,083행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT

## ERP_A.CUST_MST_BAK23  (ERP_A/CUST_MST_BAK23, 1,256행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT

## ERP_A.CUST_MST_BAK24  (ERP_A/CUST_MST_BAK24, 1,022행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT

## ERP_A.CUST_MST_HIS  (ERP_A/CUST_MST_HIS, 1,131행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.CUST_MST_HIS_2  (ERP_A/CUST_MST_HIS_2, 1,131행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.CUST_MST_HIS_3  (ERP_A/CUST_MST_HIS_3, 1,131행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.CUST_MST_HIS_4  (ERP_A/CUST_MST_HIS_4, 1,131행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.CUST_MST_HIS_5  (ERP_A/CUST_MST_HIS_5, 1,131행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.FI_CCTR  (ERP_A/FI_CCTR, 12행)
컬럼: CCTR, CCTR_NM, ORG_CD, USE_YN

## ERP_A.FI_CCTR_2  (ERP_A/FI_CCTR_2, 12행)
컬럼: CCTR, CCTR_NM, ORG_CD, USE_YN

## ERP_A.FI_CLOSE_LOG  (ERP_A/FI_CLOSE_LOG, 40행)
컬럼: CLS_YM, STEP_CD, ST, RUN_DTM

## ERP_A.FI_CLOSE_LOG_2  (ERP_A/FI_CLOSE_LOG_2, 40행)
컬럼: CLS_YM, STEP_CD, ST, RUN_DTM

## ERP_A.FI_FX_RATE  (ERP_A/FI_FX_RATE, 400행)
컬럼: BASE_DT, FR_CURR, TO_CURR, RT

## ERP_A.FI_FX_RATE_2  (ERP_A/FI_FX_RATE_2, 400행)
컬럼: BASE_DT, FR_CURR, TO_CURR, RT

## ERP_A.GL_JRNL_H  (ERP_A/GL_JRNL_H, 500행)
컬럼: JRNL_NO, PST_DT, DOC_TP, CURR, TOT_AMT, ST

## ERP_A.GL_JRNL_H_2  (ERP_A/GL_JRNL_H_2, 500행)
컬럼: JRNL_NO, PST_DT, DOC_TP, CURR, TOT_AMT, ST

## ERP_A.GL_JRNL_H_3  (ERP_A/GL_JRNL_H_3, 500행)
컬럼: JRNL_NO, PST_DT, DOC_TP, CURR, TOT_AMT, ST

## ERP_A.HR_EDU  (ERP_A/HR_EDU, 180행)
컬럼: EDU_NO, EMP_NO, CRS_NM, ST_DT, CMPL_YN, HR

## ERP_A.HR_EDU_2  (ERP_A/HR_EDU_2, 180행)
컬럼: EDU_NO, EMP_NO, CRS_NM, ST_DT, CMPL_YN, HR

## ERP_A.HR_EVAL  (ERP_A/HR_EVAL, 150행)
컬럼: EMP_NO, EVAL_YY, GRD, SCR

## ERP_A.HR_EVAL_2  (ERP_A/HR_EVAL_2, 150행)
컬럼: EMP_NO, EVAL_YY, GRD, SCR

## ERP_A.HR_EVAL_3  (ERP_A/HR_EVAL_3, 150행)
컬럼: EMP_NO, EVAL_YY, GRD, SCR

## ERP_A.HR_LEAVE  (ERP_A/HR_LEAVE, 200행)
컬럼: LV_NO, EMP_NO, LV_TP, ST_DT, END_DT, DAYS, APRV_ST

## ERP_A.HR_LEAVE_2  (ERP_A/HR_LEAVE_2, 200행)
컬럼: LV_NO, EMP_NO, LV_TP, ST_DT, END_DT, DAYS, APRV_ST

## ERP_A.MATL_MST  (ERP_A/MATL_MST, 409행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| product_id | MATL_NO2 | 제품식별자 | 전사 공통 제품 식별자 |  |
| product_name | MATL_DESC | 제품명 | 제품 명칭 |  |
| product_category_code | MATL_GRP | 제품분류코드 | 제품 대분류 | ELEC, MECH, CHEM, PACK |
| unit_of_measure_code | ZZ_FLD057 | 단위코드 | 기본 수량 단위 | EA, KG, BOX |
| list_price_amount | STD_PRC | 표준단가금액 | 제품 표준 판매 단가 |  |
| currency_code | PRC_CURR | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| CLNT | CLNT | (표준 매핑 없음) | | |

## ERP_A.MATL_MST_BAK20  (ERP_A/MATL_MST_BAK20, 318행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT

## ERP_A.MATL_MST_BAK21  (ERP_A/MATL_MST_BAK21, 287행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT

## ERP_A.MATL_MST_BAK22  (ERP_A/MATL_MST_BAK22, 352행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT

## ERP_A.MATL_MST_BAK23  (ERP_A/MATL_MST_BAK23, 365행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT

## ERP_A.MATL_MST_BAK24  (ERP_A/MATL_MST_BAK24, 382행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT

## ERP_A.MATL_MST_HIS  (ERP_A/MATL_MST_HIS, 343행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.MATL_MST_HIS_2  (ERP_A/MATL_MST_HIS_2, 343행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.MATL_MST_HIS_3  (ERP_A/MATL_MST_HIS_3, 343행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.MATL_MST_HIS_4  (ERP_A/MATL_MST_HIS_4, 343행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.MATL_MST_HIS_5  (ERP_A/MATL_MST_HIS_5, 343행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, CHG_SEQ, CHG_DTM

## ERP_A.MK_CAMP  (ERP_A/MK_CAMP, 40행)
컬럼: CAMP_ID, CAMP_NM, CHNL, ST_DT, END_DT, BDG_AMT

## ERP_A.MK_CAMP_2  (ERP_A/MK_CAMP_2, 40행)
컬럼: CAMP_ID, CAMP_NM, CHNL, ST_DT, END_DT, BDG_AMT

## ERP_A.MK_CAMP_RSLT  (ERP_A/MK_CAMP_RSLT, 500행)
컬럼: CAMP_ID, BASE_DT, SEND_CNT, OPEN_CNT, CLK_CNT, COST

## ERP_A.MK_CAMP_RSLT_2  (ERP_A/MK_CAMP_RSLT_2, 500행)
컬럼: CAMP_ID, BASE_DT, SEND_CNT, OPEN_CNT, CLK_CNT, COST

## ERP_A.MK_CAMP_RSLT_3  (ERP_A/MK_CAMP_RSLT_3, 500행)
컬럼: CAMP_ID, BASE_DT, SEND_CNT, OPEN_CNT, CLK_CNT, COST

## ERP_A.MK_SEND_LOG  (ERP_A/MK_SEND_LOG, 800행)
컬럼: SEND_ID, CAMP_ID, CUST_NO, SEND_DTM, RSLT

## ERP_A.MK_SEND_LOG_2  (ERP_A/MK_SEND_LOG_2, 800행)
컬럼: SEND_ID, CAMP_ID, CUST_NO, SEND_DTM, RSLT

## ERP_A.MK_SEND_LOG_3  (ERP_A/MK_SEND_LOG_3, 800행)
컬럼: SEND_ID, CAMP_ID, CUST_NO, SEND_DTM, RSLT

## ERP_A.MM_GR  (ERP_A/MM_GR, 900행)
컬럼: GR_NO, PO_NO, GR_DT, GR_QTY, PLNT, INSP_ST

## ERP_A.MM_GR_2  (ERP_A/MM_GR_2, 900행)
컬럼: GR_NO, PO_NO, GR_DT, GR_QTY, PLNT, INSP_ST

## ERP_A.MM_PR_H  (ERP_A/MM_PR_H, 400행)
컬럼: PR_NO, ORG_CD, REQ_DT, STAT

## ERP_A.MM_PR_H_2  (ERP_A/MM_PR_H_2, 400행)
컬럼: PR_NO, ORG_CD, REQ_DT, STAT

## ERP_A.MM_PR_H_3  (ERP_A/MM_PR_H_3, 400행)
컬럼: PR_NO, ORG_CD, REQ_DT, STAT

## ERP_A.MM_VNDR_CNTR  (ERP_A/MM_VNDR_CNTR, 80행)
컬럼: CNTR_NO, VNDR_NO, ST_DT, END_DT, PAY_TERM

## ERP_A.MM_VNDR_CNTR_2  (ERP_A/MM_VNDR_CNTR_2, 80행)
컬럼: CNTR_NO, VNDR_NO, ST_DT, END_DT, PAY_TERM

## ERP_A.MM_VNDR_CNTR_3  (ERP_A/MM_VNDR_CNTR_3, 80행)
컬럼: CNTR_NO, VNDR_NO, ST_DT, END_DT, PAY_TERM

## ERP_A.MM_VNDR_EVAL  (ERP_A/MM_VNDR_EVAL, 160행)
컬럼: VNDR_NO, EVAL_YM, QLT_SCR, DLV_SCR, GRD

## ERP_A.MM_VNDR_EVAL_2  (ERP_A/MM_VNDR_EVAL_2, 160행)
컬럼: VNDR_NO, EVAL_YM, QLT_SCR, DLV_SCR, GRD

## ERP_A.MM_VNDR_EVAL_3  (ERP_A/MM_VNDR_EVAL_3, 160행)
컬럼: VNDR_NO, EVAL_YM, QLT_SCR, DLV_SCR, GRD

## ERP_A.PLNT_MST  (ERP_A/PLNT_MST, 6행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| plant_id | PLNT | 플랜트식별자 | 공장/물류센터 식별자 |  |
| plant_name | PLNT_NM | 플랜트명 | 공장/물류센터 명칭 |  |
| country_code | NATNCD | 국가코드 | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| sales_org_code | SLS_ORG | 영업조직코드 | 주문을 처리하는 영업조직 | 1000, 2000 |

## ERP_A.PLNT_MST_BAK20  (ERP_A/PLNT_MST_BAK20, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG

## ERP_A.PLNT_MST_BAK21  (ERP_A/PLNT_MST_BAK21, 5행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG

## ERP_A.PLNT_MST_BAK22  (ERP_A/PLNT_MST_BAK22, 5행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG

## ERP_A.PLNT_MST_BAK23  (ERP_A/PLNT_MST_BAK23, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG

## ERP_A.PLNT_MST_BAK24  (ERP_A/PLNT_MST_BAK24, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG

## ERP_A.PLNT_MST_HIS  (ERP_A/PLNT_MST_HIS, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, CHG_SEQ, CHG_DTM

## ERP_A.PLNT_MST_HIS_2  (ERP_A/PLNT_MST_HIS_2, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, CHG_SEQ, CHG_DTM

## ERP_A.PLNT_MST_HIS_3  (ERP_A/PLNT_MST_HIS_3, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, CHG_SEQ, CHG_DTM

## ERP_A.PLNT_MST_HIS_4  (ERP_A/PLNT_MST_HIS_4, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, CHG_SEQ, CHG_DTM

## ERP_A.PLNT_MST_HIS_5  (ERP_A/PLNT_MST_HIS_5, 4행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, CHG_SEQ, CHG_DTM

## ERP_A.PO_HDR  (ERP_A/PO_HDR, 4,976행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| purchase_order_id | PO_NO | 구매주문식별자 | 구매주문 식별자 |  |
| vendor_id | vndr_no | 공급업체식별자 | 전사 공통 공급업체 식별자 |  |
| product_id | MATL_NO | 제품식별자 | 전사 공통 제품 식별자 |  |
| plant_id | X_PLNT | 플랜트식별자 | 공장/물류센터 식별자 |  |
| purchase_quantity | P_QTY | 구매수량 | 구매주문 수량 |  |
| purchase_order_date | po_dt | 구매주문일자 | 구매주문 발행 일자 |  |
| unit_cost_amount | UNIT_CST | 구매단가금액 | 구매 단가 (USD) |  |
| currency_code | USR_DEF_34 | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |

## ERP_A.PO_HDR_BAK20  (ERP_A/PO_HDR_BAK20, 3,508행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34

## ERP_A.PO_HDR_BAK21  (ERP_A/PO_HDR_BAK21, 4,497행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34

## ERP_A.PO_HDR_BAK22  (ERP_A/PO_HDR_BAK22, 4,273행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34

## ERP_A.PO_HDR_BAK23  (ERP_A/PO_HDR_BAK23, 4,104행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34

## ERP_A.PO_HDR_BAK24  (ERP_A/PO_HDR_BAK24, 4,479행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34

## ERP_A.PO_HDR_HIS  (ERP_A/PO_HDR_HIS, 4,179행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, CHG_SEQ, CHG_DTM

## ERP_A.PO_HDR_HIS_2  (ERP_A/PO_HDR_HIS_2, 4,179행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, CHG_SEQ, CHG_DTM

## ERP_A.PO_HDR_HIS_3  (ERP_A/PO_HDR_HIS_3, 4,179행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, CHG_SEQ, CHG_DTM

## ERP_A.PO_HDR_HIS_4  (ERP_A/PO_HDR_HIS_4, 4,179행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, CHG_SEQ, CHG_DTM

## ERP_A.PO_HDR_HIS_5  (ERP_A/PO_HDR_HIS_5, 4,179행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, CHG_SEQ, CHG_DTM

## ERP_A.PP_BOM  (ERP_A/PP_BOM, 400행)
컬럼: PRNT_MATL, CHLD_MATL, QTY, UOM, VLD_FR

## ERP_A.PP_BOM_2  (ERP_A/PP_BOM_2, 400행)
컬럼: PRNT_MATL, CHLD_MATL, QTY, UOM, VLD_FR

## ERP_A.PP_ORD  (ERP_A/PP_ORD, 400행)
컬럼: PRD_ORD_NO, MATL_NO, PLN_QTY, ACT_QTY, ST_DT, END_DT, STAT

## ERP_A.PP_ORD_2  (ERP_A/PP_ORD_2, 400행)
컬럼: PRD_ORD_NO, MATL_NO, PLN_QTY, ACT_QTY, ST_DT, END_DT, STAT

## ERP_A.PP_ORD_3  (ERP_A/PP_ORD_3, 400행)
컬럼: PRD_ORD_NO, MATL_NO, PLN_QTY, ACT_QTY, ST_DT, END_DT, STAT

## ERP_A.PP_RSLT  (ERP_A/PP_RSLT, 800행)
컬럼: RSLT_NO, PRD_ORD_NO, WRK_DT, GOOD_QTY, NG_QTY, WRK_HR

## ERP_A.PP_RSLT_2  (ERP_A/PP_RSLT_2, 800행)
컬럼: RSLT_NO, PRD_ORD_NO, WRK_DT, GOOD_QTY, NG_QTY, WRK_HR

## ERP_A.PP_RSLT_3  (ERP_A/PP_RSLT_3, 800행)
컬럼: RSLT_NO, PRD_ORD_NO, WRK_DT, GOOD_QTY, NG_QTY, WRK_HR

## ERP_A.QM_CAPA  (ERP_A/QM_CAPA, 100행)
컬럼: CAPA_NO, DEF_NO, DUE_DT, CLS_DT, ST

## ERP_A.QM_CAPA_2  (ERP_A/QM_CAPA_2, 100행)
컬럼: CAPA_NO, DEF_NO, DUE_DT, CLS_DT, ST

## ERP_A.SD_PLAN_MM  (ERP_A/SD_PLAN_MM, 140행)
컬럼: YM, SLS_ORG, PLN_AMT, PLN_QTY

## ERP_A.SD_PLAN_MM_2  (ERP_A/SD_PLAN_MM_2, 140행)
컬럼: YM, SLS_ORG, PLN_AMT, PLN_QTY

## ERP_A.SD_QUOT_D  (ERP_A/SD_QUOT_D, 2,000행)
컬럼: QT_NO, SEQ, MATL_NO, QTY, UPRC

## ERP_A.SD_QUOT_D_2  (ERP_A/SD_QUOT_D_2, 2,000행)
컬럼: QT_NO, SEQ, MATL_NO, QTY, UPRC

## ERP_A.SD_RETURN  (ERP_A/SD_RETURN, 300행)
컬럼: RTN_NO, SO_NO, MATL_NO, RTN_DT, RSN_CD, RTN_QTY

## ERP_A.SD_RETURN_2  (ERP_A/SD_RETURN_2, 300행)
컬럼: RTN_NO, SO_NO, MATL_NO, RTN_DT, RSN_CD, RTN_QTY

## ERP_A.SD_RETURN_3  (ERP_A/SD_RETURN_3, 300행)
컬럼: RTN_NO, SO_NO, MATL_NO, RTN_DT, RSN_CD, RTN_QTY

## ERP_A.SO_HDR  (ERP_A/SO_HDR, 10,179행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| sales_order_id | SO_NO | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |
| customer_id | SOLDTO | 고객식별자 | 전사 공통 고객 식별자 |  |
| order_date | USR_DEF_58 | 주문일자 | 판매주문 접수 일자 |  |
| order_status_code | SO_STAT | 주문상태코드 | 판매주문 진행 상태 | OPEN, CONFIRMED, SHIPPED, INVOICED, CANCELLED |
| currency_code | DOC_CURR | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| sales_org_code | SLS_ORG | 영업조직코드 | 주문을 처리하는 영업조직 | 1000, 2000 |
| total_net_amount | TOT_NET_AMT | 총순매출금액 | 주문 품목 순금액 합계 |  |
| last_modified_date | CHG_DT | 최종수정일자 | 레코드 최종 변경 일자 |  |

## ERP_A.SO_HDR_BAK20  (ERP_A/SO_HDR_BAK20, 8,334행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT

## ERP_A.SO_HDR_BAK21  (ERP_A/SO_HDR_BAK21, 7,867행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT

## ERP_A.SO_HDR_BAK22  (ERP_A/SO_HDR_BAK22, 7,195행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT

## ERP_A.SO_HDR_BAK23  (ERP_A/SO_HDR_BAK23, 7,698행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT

## ERP_A.SO_HDR_BAK24  (ERP_A/SO_HDR_BAK24, 9,624행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT

## ERP_A.SO_HDR_HIS  (ERP_A/SO_HDR_HIS, 8,549행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, CHG_SEQ, CHG_DTM

## ERP_A.SO_HDR_HIS_2  (ERP_A/SO_HDR_HIS_2, 8,549행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, CHG_SEQ, CHG_DTM

## ERP_A.SO_HDR_HIS_3  (ERP_A/SO_HDR_HIS_3, 8,549행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, CHG_SEQ, CHG_DTM

## ERP_A.SO_HDR_HIS_4  (ERP_A/SO_HDR_HIS_4, 8,549행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, CHG_SEQ, CHG_DTM

## ERP_A.SO_HDR_HIS_5  (ERP_A/SO_HDR_HIS_5, 8,549행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, CHG_SEQ, CHG_DTM

## ERP_A.SO_ITM  (ERP_A/SO_ITM, 24,312행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| sales_order_id | SO_NO | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |
| order_line_number | ITMNO | 주문품목번호 | 주문 내 품목 순번 |  |
| product_id | MATL_NO | 제품식별자 | 전사 공통 제품 식별자 |  |
| plant_id | PLNT | 플랜트식별자 | 공장/물류센터 식별자 |  |
| order_quantity | ORD_QTY | 주문수량 | 주문 품목 수량 |  |
| unit_price_amount | ZZ_FLD055 | 판매단가금액 | 주문 통화 기준 판매 단가 |  |
| discount_rate | DISC_RT | 할인율 | 품목 할인율 (0~1) |  |
| net_amount | NET_AMT_TMP | 순매출금액 | 수량 x 단가 x (1-할인율) |  |

## ERP_A.SO_ITM_BAK20  (ERP_A/SO_ITM_BAK20, 22,172행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP

## ERP_A.SO_ITM_BAK21  (ERP_A/SO_ITM_BAK21, 17,732행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP

## ERP_A.SO_ITM_BAK22  (ERP_A/SO_ITM_BAK22, 19,929행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP

## ERP_A.SO_ITM_BAK23  (ERP_A/SO_ITM_BAK23, 18,620행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP

## ERP_A.SO_ITM_BAK24  (ERP_A/SO_ITM_BAK24, 17,448행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP

## ERP_A.SO_ITM_HIS  (ERP_A/SO_ITM_HIS, 20,421행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, CHG_SEQ, CHG_DTM

## ERP_A.SO_ITM_HIS_2  (ERP_A/SO_ITM_HIS_2, 20,421행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, CHG_SEQ, CHG_DTM

## ERP_A.SO_ITM_HIS_3  (ERP_A/SO_ITM_HIS_3, 20,421행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, CHG_SEQ, CHG_DTM

## ERP_A.SO_ITM_HIS_4  (ERP_A/SO_ITM_HIS_4, 20,421행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, CHG_SEQ, CHG_DTM

## ERP_A.SV_REQ  (ERP_A/SV_REQ, 600행)
컬럼: REQ_NO, CUST_NO, MATL_NO, REQ_DT, CLS_DT, TP, PRI, ST

## ERP_A.SV_REQ_2  (ERP_A/SV_REQ_2, 600행)
컬럼: REQ_NO, CUST_NO, MATL_NO, REQ_DT, CLS_DT, TP, PRI, ST

## ERP_A.SV_SURVEY  (ERP_A/SV_SURVEY, 400행)
컬럼: REQ_NO, SRVY_DT, SCR, NPS

## ERP_A.SV_SURVEY_2  (ERP_A/SV_SURVEY_2, 400행)
컬럼: REQ_NO, SRVY_DT, SCR, NPS

## ERP_A.SY_BATCH_LOG  (ERP_A/SY_BATCH_LOG, 600행)
컬럼: JOB_ID, JOB_NM, RUN_DTM, ST, ROW_CNT

## ERP_A.SY_BATCH_LOG_2  (ERP_A/SY_BATCH_LOG_2, 600행)
컬럼: JOB_ID, JOB_NM, RUN_DTM, ST, ROW_CNT

## ERP_A.SY_CAL  (ERP_A/SY_CAL, 700행)
컬럼: CAL_DT, DOW, HLDY_YN, BIZ_DAY_SEQ

## ERP_A.SY_CAL_2  (ERP_A/SY_CAL_2, 700행)
컬럼: CAL_DT, DOW, HLDY_YN, BIZ_DAY_SEQ

## ERP_A.SY_CAL_3  (ERP_A/SY_CAL_3, 700행)
컬럼: CAL_DT, DOW, HLDY_YN, BIZ_DAY_SEQ

## ERP_A.SY_USER  (ERP_A/SY_USER, 60행)
컬럼: USR_ID, USR_NM, LOCK_YN, LAST_LGN_DTM

## ERP_A.SY_USER_2  (ERP_A/SY_USER_2, 60행)
컬럼: USR_ID, USR_NM, LOCK_YN, LAST_LGN_DTM

## ERP_A.TR_FRT_COST  (ERP_A/TR_FRT_COST, 700행)
컬럼: SHP_NO, CARR, FRT_AMT, SETL_YM, SETL_ST

## ERP_A.TR_FRT_COST_2  (ERP_A/TR_FRT_COST_2, 700행)
컬럼: SHP_NO, CARR, FRT_AMT, SETL_YM, SETL_ST

## ERP_A.TR_VEHICLE  (ERP_A/TR_VEHICLE, 50행)
컬럼: VHCL_NO, VHCL_TP, CARR, CAPA, USE_YN

## ERP_A.TR_VEHICLE_2  (ERP_A/TR_VEHICLE_2, 50행)
컬럼: VHCL_NO, VHCL_TP, CARR, CAPA, USE_YN

## ERP_A.TR_VEHICLE_3  (ERP_A/TR_VEHICLE_3, 50행)
컬럼: VHCL_NO, VHCL_TP, CARR, CAPA, USE_YN

## ERP_A.VNDR_MST  (ERP_A/VNDR_MST, 124행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| vendor_id | USR_DEF_45 | 공급업체식별자 | 전사 공통 공급업체 식별자 |  |
| vendor_name | X_VNDR_NM | 공급업체명 | 공급업체 명칭 |  |
| country_code | NATN_CD | 국가코드 | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| payment_terms_code | PAY_TERM | 지급조건코드 | 대금 지급 조건 | NET30, NET60, PREPAID |

## ERP_A.VNDR_MST_BAK20  (ERP_A/VNDR_MST_BAK20, 100행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM

## ERP_A.VNDR_MST_BAK21  (ERP_A/VNDR_MST_BAK21, 91행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM

## ERP_A.VNDR_MST_BAK22  (ERP_A/VNDR_MST_BAK22, 116행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM

## ERP_A.VNDR_MST_BAK23  (ERP_A/VNDR_MST_BAK23, 96행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM

## ERP_A.VNDR_MST_BAK24  (ERP_A/VNDR_MST_BAK24, 101행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM

## ERP_A.VNDR_MST_HIS  (ERP_A/VNDR_MST_HIS, 103행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, CHG_SEQ, CHG_DTM

## ERP_A.VNDR_MST_HIS_2  (ERP_A/VNDR_MST_HIS_2, 103행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, CHG_SEQ, CHG_DTM

## ERP_A.VNDR_MST_HIS_3  (ERP_A/VNDR_MST_HIS_3, 103행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, CHG_SEQ, CHG_DTM

## ERP_A.VNDR_MST_HIS_4  (ERP_A/VNDR_MST_HIS_4, 103행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, CHG_SEQ, CHG_DTM

## ERP_A.VNDR_MST_HIS_5  (ERP_A/VNDR_MST_HIS_5, 103행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, CHG_SEQ, CHG_DTM

## ERP_A.WH_PICK  (ERP_A/WH_PICK, 900행)
컬럼: PICK_NO, SHP_NO, MATL_NO, QTY, PICK_ST

## ERP_A.WH_PICK_2  (ERP_A/WH_PICK_2, 900행)
컬럼: PICK_NO, SHP_NO, MATL_NO, QTY, PICK_ST

## ERP_A.ZCODE_MST  (ERP_A/ZCODE_MST, 7행)
컬럼: GRP_CD, CD, CD_NM

## ERP_A.ZDM_SO_HDR_MM  (ERP_A/ZDM_SO_HDR_MM, 541행)
컬럼: YYYYMM, DOC_CURR, DOC_CNT, TOT_AMT

## ERP_A.ZDM_SO_HDR_MM_2  (ERP_A/ZDM_SO_HDR_MM_2, 541행)
컬럼: YYYYMM, DOC_CURR, DOC_CNT, TOT_AMT

## ERP_A.ZDM_SO_HDR_MM_3  (ERP_A/ZDM_SO_HDR_MM_3, 541행)
컬럼: YYYYMM, DOC_CURR, DOC_CNT, TOT_AMT

## ERP_A.ZDM_SO_HDR_MM_4  (ERP_A/ZDM_SO_HDR_MM_4, 541행)
컬럼: YYYYMM, DOC_CURR, DOC_CNT, TOT_AMT

## ERP_A.ZDM_SO_HDR_MM_5  (ERP_A/ZDM_SO_HDR_MM_5, 541행)
컬럼: YYYYMM, DOC_CURR, DOC_CNT, TOT_AMT

## ERP_A.ZIF_BILL_DOC_RCV  (ERP_A/ZIF_BILL_DOC_RCV, 7,180행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, PROC_ST

## ERP_A.ZIF_BILL_DOC_RCV_2  (ERP_A/ZIF_BILL_DOC_RCV_2, 7,180행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, PROC_ST

## ERP_A.ZIF_BILL_DOC_RCV_3  (ERP_A/ZIF_BILL_DOC_RCV_3, 7,180행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, PROC_ST

## ERP_A.ZIF_BILL_DOC_RCV_4  (ERP_A/ZIF_BILL_DOC_RCV_4, 7,180행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, PROC_ST

## ERP_A.ZIF_BILL_DOC_RCV_5  (ERP_A/ZIF_BILL_DOC_RCV_5, 7,180행)
컬럼: BILL_NO, REF_SO_NO_OLD, BILL_DT, BILL_AMT, TAX_AMT, BILL_CURR, DUE_DT, PAY_STAT_1, PROC_ST

## ERP_A.ZIF_CUST_MST_RCV  (ERP_A/ZIF_CUST_MST_RCV, 1,509행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, PROC_ST

## ERP_A.ZIF_CUST_MST_RCV_2  (ERP_A/ZIF_CUST_MST_RCV_2, 1,509행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, PROC_ST

## ERP_A.ZIF_CUST_MST_RCV_3  (ERP_A/ZIF_CUST_MST_RCV_3, 1,509행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, PROC_ST

## ERP_A.ZIF_CUST_MST_RCV_4  (ERP_A/ZIF_CUST_MST_RCV_4, 1,509행)
컬럼: CUST_NO, CUST_NM, NATN_CD, CUST_GRP, CR_LMT_AMT, BIZ_REG_NO, REGDT, CHG_DT, USE_YN, CLNT, PROC_ST

## ERP_A.ZIF_MATL_MST_RCV  (ERP_A/ZIF_MATL_MST_RCV, 458행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, PROC_ST

## ERP_A.ZIF_MATL_MST_RCV_2  (ERP_A/ZIF_MATL_MST_RCV_2, 458행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, PROC_ST

## ERP_A.ZIF_MATL_MST_RCV_3  (ERP_A/ZIF_MATL_MST_RCV_3, 458행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, PROC_ST

## ERP_A.ZIF_MATL_MST_RCV_4  (ERP_A/ZIF_MATL_MST_RCV_4, 458행)
컬럼: MATL_NO2, MATL_DESC, MATL_GRP, ZZ_FLD057, STD_PRC, PRC_CURR, CLNT, PROC_ST

## ERP_A.ZIF_PLNT_MST_RCV  (ERP_A/ZIF_PLNT_MST_RCV, 7행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, PROC_ST

## ERP_A.ZIF_PLNT_MST_RCV_2  (ERP_A/ZIF_PLNT_MST_RCV_2, 7행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, PROC_ST

## ERP_A.ZIF_PLNT_MST_RCV_3  (ERP_A/ZIF_PLNT_MST_RCV_3, 7행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, PROC_ST

## ERP_A.ZIF_PLNT_MST_RCV_4  (ERP_A/ZIF_PLNT_MST_RCV_4, 7행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, PROC_ST

## ERP_A.ZIF_PLNT_MST_RCV_5  (ERP_A/ZIF_PLNT_MST_RCV_5, 7행)
컬럼: PLNT, PLNT_NM, NATNCD, SLS_ORG, PROC_ST

## ERP_A.ZIF_PO_HDR_RCV  (ERP_A/ZIF_PO_HDR_RCV, 5,573행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, PROC_ST

## ERP_A.ZIF_PO_HDR_RCV_2  (ERP_A/ZIF_PO_HDR_RCV_2, 5,573행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, PROC_ST

## ERP_A.ZIF_PO_HDR_RCV_3  (ERP_A/ZIF_PO_HDR_RCV_3, 5,573행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, PROC_ST

## ERP_A.ZIF_PO_HDR_RCV_4  (ERP_A/ZIF_PO_HDR_RCV_4, 5,573행)
컬럼: PO_NO, vndr_no, MATL_NO, X_PLNT, P_QTY, po_dt, UNIT_CST, USR_DEF_34, PROC_ST

## ERP_A.ZIF_SO_HDR_RCV  (ERP_A/ZIF_SO_HDR_RCV, 11,400행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, PROC_ST

## ERP_A.ZIF_SO_HDR_RCV_2  (ERP_A/ZIF_SO_HDR_RCV_2, 11,400행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, PROC_ST

## ERP_A.ZIF_SO_HDR_RCV_3  (ERP_A/ZIF_SO_HDR_RCV_3, 11,400행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, PROC_ST

## ERP_A.ZIF_SO_HDR_RCV_4  (ERP_A/ZIF_SO_HDR_RCV_4, 11,400행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, PROC_ST

## ERP_A.ZIF_SO_HDR_RCV_5  (ERP_A/ZIF_SO_HDR_RCV_5, 11,400행)
컬럼: SO_NO, SOLDTO, USR_DEF_58, SO_STAT, DOC_CURR, SLS_ORG, TOT_NET_AMT, CHG_DT, PROC_ST

## ERP_A.ZIF_SO_ITM_RCV  (ERP_A/ZIF_SO_ITM_RCV, 27,229행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, PROC_ST

## ERP_A.ZIF_SO_ITM_RCV_2  (ERP_A/ZIF_SO_ITM_RCV_2, 27,229행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, PROC_ST

## ERP_A.ZIF_SO_ITM_RCV_3  (ERP_A/ZIF_SO_ITM_RCV_3, 27,229행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, PROC_ST

## ERP_A.ZIF_SO_ITM_RCV_4  (ERP_A/ZIF_SO_ITM_RCV_4, 27,229행)
컬럼: SO_NO, ITMNO, MATL_NO, PLNT, ORD_QTY, ZZ_FLD055, DISC_RT, NET_AMT_TMP, PROC_ST

## ERP_A.ZIF_VNDR_MST_RCV  (ERP_A/ZIF_VNDR_MST_RCV, 138행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, PROC_ST

## ERP_A.ZIF_VNDR_MST_RCV_2  (ERP_A/ZIF_VNDR_MST_RCV_2, 138행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, PROC_ST

## ERP_A.ZIF_VNDR_MST_RCV_3  (ERP_A/ZIF_VNDR_MST_RCV_3, 138행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, PROC_ST

## ERP_A.ZIF_VNDR_MST_RCV_4  (ERP_A/ZIF_VNDR_MST_RCV_4, 138행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, PROC_ST

## ERP_A.ZIF_VNDR_MST_RCV_5  (ERP_A/ZIF_VNDR_MST_RCV_5, 138행)
컬럼: USR_DEF_45, X_VNDR_NM, NATN_CD, PAY_TERM, PROC_ST

## ERP_B.DM_TB_수주_월집계  (ERP_B/DM_TB_수주_월집계, 272행)
컬럼: 년월, 화폐, 건수, 금액합계

## ERP_B.DM_TB_수주_월집계_2  (ERP_B/DM_TB_수주_월집계_2, 272행)
컬럼: 년월, 화폐, 건수, 금액합계

## ERP_B.DM_TB_수주_월집계_3  (ERP_B/DM_TB_수주_월집계_3, 272행)
컬럼: 년월, 화폐, 건수, 금액합계

## ERP_B.DM_TB_수주_월집계_4  (ERP_B/DM_TB_수주_월집계_4, 272행)
컬럼: 년월, 화폐, 건수, 금액합계

## ERP_B.DM_TB_수주_월집계_5  (ERP_B/DM_TB_수주_월집계_5, 272행)
컬럼: 년월, 화폐, 건수, 금액합계

## ERP_B.IF_TB_거래처_수신  (ERP_B/IF_TB_거래처_수신, 1,067행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 처리상태

## ERP_B.IF_TB_거래처_수신_2  (ERP_B/IF_TB_거래처_수신_2, 1,067행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 처리상태

## ERP_B.IF_TB_거래처_수신_3  (ERP_B/IF_TB_거래처_수신_3, 1,067행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 처리상태

## ERP_B.IF_TB_거래처_수신_4  (ERP_B/IF_TB_거래처_수신_4, 1,067행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 처리상태

## ERP_B.IF_TB_거래처_수신_5  (ERP_B/IF_TB_거래처_수신_5, 1,067행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 처리상태

## ERP_B.IF_TB_세금계산서_수신  (ERP_B/IF_TB_세금계산서_수신, 4,249행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 처리상태

## ERP_B.IF_TB_세금계산서_수신_2  (ERP_B/IF_TB_세금계산서_수신_2, 4,249행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 처리상태

## ERP_B.IF_TB_세금계산서_수신_3  (ERP_B/IF_TB_세금계산서_수신_3, 4,249행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 처리상태

## ERP_B.IF_TB_세금계산서_수신_4  (ERP_B/IF_TB_세금계산서_수신_4, 4,249행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 처리상태

## ERP_B.IF_TB_세금계산서_수신_5  (ERP_B/IF_TB_세금계산서_수신_5, 4,249행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 처리상태

## ERP_B.IF_TB_수주_수신  (ERP_B/IF_TB_수주_수신, 6,950행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 처리상태

## ERP_B.IF_TB_수주_수신_2  (ERP_B/IF_TB_수주_수신_2, 6,950행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 처리상태

## ERP_B.IF_TB_수주_수신_3  (ERP_B/IF_TB_수주_수신_3, 6,950행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 처리상태

## ERP_B.IF_TB_수주_수신_4  (ERP_B/IF_TB_수주_수신_4, 6,950행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 처리상태

## ERP_B.IF_TB_수주_수신_5  (ERP_B/IF_TB_수주_수신_5, 6,950행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 처리상태

## ERP_B.IF_TB_수주상세_수신  (ERP_B/IF_TB_수주상세_수신, 16,709행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 처리상태

## ERP_B.IF_TB_수주상세_수신_2  (ERP_B/IF_TB_수주상세_수신_2, 16,709행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 처리상태

## ERP_B.IF_TB_수주상세_수신_3  (ERP_B/IF_TB_수주상세_수신_3, 16,709행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 처리상태

## ERP_B.IF_TB_수주상세_수신_4  (ERP_B/IF_TB_수주상세_수신_4, 16,709행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 처리상태

## ERP_B.IF_TB_창고_수신  (ERP_B/IF_TB_창고_수신, 7행)
컬럼: 창고, 창고명, 국가, 영업구분, 처리상태

## ERP_B.IF_TB_창고_수신_2  (ERP_B/IF_TB_창고_수신_2, 7행)
컬럼: 창고, 창고명, 국가, 영업구분, 처리상태

## ERP_B.IF_TB_창고_수신_3  (ERP_B/IF_TB_창고_수신_3, 7행)
컬럼: 창고, 창고명, 국가, 영업구분, 처리상태

## ERP_B.IF_TB_창고_수신_4  (ERP_B/IF_TB_창고_수신_4, 7행)
컬럼: 창고, 창고명, 국가, 영업구분, 처리상태

## ERP_B.IF_TB_창고_수신_5  (ERP_B/IF_TB_창고_수신_5, 7행)
컬럼: 창고, 창고명, 국가, 영업구분, 처리상태

## ERP_B.IF_TB_품목_수신  (ERP_B/IF_TB_품목_수신, 459행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 처리상태

## ERP_B.IF_TB_품목_수신_2  (ERP_B/IF_TB_품목_수신_2, 459행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 처리상태

## ERP_B.IF_TB_품목_수신_3  (ERP_B/IF_TB_품목_수신_3, 459행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 처리상태

## ERP_B.IF_TB_품목_수신_4  (ERP_B/IF_TB_품목_수신_4, 459행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 처리상태

## ERP_B.TB_AP_OPEN  (ERP_B/TB_AP_OPEN, 300행)
컬럼: AP_NO, VNDR_NO, DOC_DT, DUE_DT, AMT, CLR_YN

## ERP_B.TB_AP_OPEN_2  (ERP_B/TB_AP_OPEN_2, 300행)
컬럼: AP_NO, VNDR_NO, DOC_DT, DUE_DT, AMT, CLR_YN

## ERP_B.TB_AR_OPEN  (ERP_B/TB_AR_OPEN, 300행)
컬럼: AR_NO, CUST_NO, DOC_DT, DUE_DT, AMT, CLR_YN

## ERP_B.TB_AR_OPEN_2  (ERP_B/TB_AR_OPEN_2, 300행)
컬럼: AR_NO, CUST_NO, DOC_DT, DUE_DT, AMT, CLR_YN

## ERP_B.TB_CS_AGR  (ERP_B/TB_CS_AGR, 800행)
컬럼: CUST_NO, AGR_TP, AGR_YN, AGR_DT

## ERP_B.TB_CS_AGR_2  (ERP_B/TB_CS_AGR_2, 800행)
컬럼: CUST_NO, AGR_TP, AGR_YN, AGR_DT

## ERP_B.TB_CS_CNTCT  (ERP_B/TB_CS_CNTCT, 900행)
컬럼: CNTCT_NO, CUST_NO, CNTCT_DT, CNTCT_TP, RSLT_CD

## ERP_B.TB_CS_CNTCT_2  (ERP_B/TB_CS_CNTCT_2, 900행)
컬럼: CNTCT_NO, CUST_NO, CNTCT_DT, CNTCT_TP, RSLT_CD

## ERP_B.TB_CS_CNTCT_3  (ERP_B/TB_CS_CNTCT_3, 900행)
컬럼: CNTCT_NO, CUST_NO, CNTCT_DT, CNTCT_TP, RSLT_CD

## ERP_B.TB_FI_BUDGET  (ERP_B/TB_FI_BUDGET, 120행)
컬럼: BDG_YY, ORG_CD, ACCT_CD, BDG_AMT, USE_AMT

## ERP_B.TB_FI_BUDGET_2  (ERP_B/TB_FI_BUDGET_2, 120행)
컬럼: BDG_YY, ORG_CD, ACCT_CD, BDG_AMT, USE_AMT

## ERP_B.TB_FI_BUDGET_3  (ERP_B/TB_FI_BUDGET_3, 120행)
컬럼: BDG_YY, ORG_CD, ACCT_CD, BDG_AMT, USE_AMT

## ERP_B.TB_FI_TAX_CD  (ERP_B/TB_FI_TAX_CD, 8행)
컬럼: TAX_CD, TAX_NM, TAX_RT, USE_YN

## ERP_B.TB_FI_TAX_CD_2  (ERP_B/TB_FI_TAX_CD_2, 8행)
컬럼: TAX_CD, TAX_NM, TAX_RT, USE_YN

## ERP_B.TB_FI_TAX_CD_3  (ERP_B/TB_FI_TAX_CD_3, 8행)
컬럼: TAX_CD, TAX_NM, TAX_RT, USE_YN

## ERP_B.TB_GL_ACCT  (ERP_B/TB_GL_ACCT, 60행)
컬럼: ACCT_CD, ACCT_NM, ACCT_TP, USE_YN

## ERP_B.TB_GL_ACCT_2  (ERP_B/TB_GL_ACCT_2, 60행)
컬럼: ACCT_CD, ACCT_NM, ACCT_TP, USE_YN

## ERP_B.TB_GL_JRNL_D  (ERP_B/TB_GL_JRNL_D, 900행)
컬럼: JRNL_NO, LN_NO, ACCT_CD, DC_GB, AMT, CCTR

## ERP_B.TB_GL_JRNL_D_2  (ERP_B/TB_GL_JRNL_D_2, 900행)
컬럼: JRNL_NO, LN_NO, ACCT_CD, DC_GB, AMT, CCTR

## ERP_B.TB_HR_ATTND  (ERP_B/TB_HR_ATTND, 400행)
컬럼: EMP_NO, WRK_DT, IN_TM, OUT_TM, ATTND_CD, OT_HR

## ERP_B.TB_HR_ATTND_2  (ERP_B/TB_HR_ATTND_2, 400행)
컬럼: EMP_NO, WRK_DT, IN_TM, OUT_TM, ATTND_CD, OT_HR

## ERP_B.TB_HR_ATTND_3  (ERP_B/TB_HR_ATTND_3, 400행)
컬럼: EMP_NO, WRK_DT, IN_TM, OUT_TM, ATTND_CD, OT_HR

## ERP_B.TB_HR_ORG  (ERP_B/TB_HR_ORG, 20행)
컬럼: ORG_CD, ORG_NM, UP_ORG, USE_YN

## ERP_B.TB_HR_ORG_2  (ERP_B/TB_HR_ORG_2, 20행)
컬럼: ORG_CD, ORG_NM, UP_ORG, USE_YN

## ERP_B.TB_HR_ORG_3  (ERP_B/TB_HR_ORG_3, 20행)
컬럼: ORG_CD, ORG_NM, UP_ORG, USE_YN

## ERP_B.TB_HR_PAYROLL  (ERP_B/TB_HR_PAYROLL, 300행)
컬럼: EMP_NO, PAY_YM, BASE_AMT, ALLW_AMT, DED_AMT, NET_AMT

## ERP_B.TB_HR_PAYROLL_2  (ERP_B/TB_HR_PAYROLL_2, 300행)
컬럼: EMP_NO, PAY_YM, BASE_AMT, ALLW_AMT, DED_AMT, NET_AMT

## ERP_B.TB_MK_COUPON  (ERP_B/TB_MK_COUPON, 60행)
컬럼: CPN_ID, CPN_NM, DC_TP, DC_VAL, ST_DT, END_DT

## ERP_B.TB_MK_COUPON_2  (ERP_B/TB_MK_COUPON_2, 60행)
컬럼: CPN_ID, CPN_NM, DC_TP, DC_VAL, ST_DT, END_DT

## ERP_B.TB_MK_COUPON_USE  (ERP_B/TB_MK_COUPON_USE, 600행)
컬럼: CPN_ID, CUST_NO, USE_DT, SO_NO, DC_AMT

## ERP_B.TB_MK_COUPON_USE_2  (ERP_B/TB_MK_COUPON_USE_2, 600행)
컬럼: CPN_ID, CUST_NO, USE_DT, SO_NO, DC_AMT

## ERP_B.TB_MK_COUPON_USE_3  (ERP_B/TB_MK_COUPON_USE_3, 600행)
컬럼: CPN_ID, CUST_NO, USE_DT, SO_NO, DC_AMT

## ERP_B.TB_MM_PR_D  (ERP_B/TB_MM_PR_D, 800행)
컬럼: PR_NO, SEQ, MATL_NO, QTY, NEED_DT

## ERP_B.TB_MM_PR_D_2  (ERP_B/TB_MM_PR_D_2, 800행)
컬럼: PR_NO, SEQ, MATL_NO, QTY, NEED_DT

## ERP_B.TB_MM_PR_D_3  (ERP_B/TB_MM_PR_D_3, 800행)
컬럼: PR_NO, SEQ, MATL_NO, QTY, NEED_DT

## ERP_B.TB_PP_ROUT  (ERP_B/TB_PP_ROUT, 250행)
컬럼: MATL_NO, OP_SEQ, WC_CD, STD_TM

## ERP_B.TB_PP_ROUT_2  (ERP_B/TB_PP_ROUT_2, 250행)
컬럼: MATL_NO, OP_SEQ, WC_CD, STD_TM

## ERP_B.TB_QM_DEFECT  (ERP_B/TB_QM_DEFECT, 250행)
컬럼: DEF_NO, INSP_NO, DEF_CD, QTY, ACT_ST

## ERP_B.TB_QM_DEFECT_2  (ERP_B/TB_QM_DEFECT_2, 250행)
컬럼: DEF_NO, INSP_NO, DEF_CD, QTY, ACT_ST

## ERP_B.TB_QM_DEFECT_CD  (ERP_B/TB_QM_DEFECT_CD, 6행)
컬럼: DEF_CD, DEF_NM, SEV

## ERP_B.TB_QM_DEFECT_CD_2  (ERP_B/TB_QM_DEFECT_CD_2, 6행)
컬럼: DEF_CD, DEF_NM, SEV

## ERP_B.TB_QM_DEFECT_CD_3  (ERP_B/TB_QM_DEFECT_CD_3, 6행)
컬럼: DEF_CD, DEF_NM, SEV

## ERP_B.TB_QM_INSP  (ERP_B/TB_QM_INSP, 400행)
컬럼: INSP_NO, MATL_NO, INSP_DT, INSP_TP, SMPL_QTY, NG_QTY, RSLT

## ERP_B.TB_QM_INSP_2  (ERP_B/TB_QM_INSP_2, 400행)
컬럼: INSP_NO, MATL_NO, INSP_DT, INSP_TP, SMPL_QTY, NG_QTY, RSLT

## ERP_B.TB_QM_INSP_3  (ERP_B/TB_QM_INSP_3, 400행)
컬럼: INSP_NO, MATL_NO, INSP_DT, INSP_TP, SMPL_QTY, NG_QTY, RSLT

## ERP_B.TB_SD_CLAIM  (ERP_B/TB_SD_CLAIM, 300행)
컬럼: CLM_NO, SO_NO, CLM_DT, CLM_TP, AMT, ST

## ERP_B.TB_SD_CLAIM_2  (ERP_B/TB_SD_CLAIM_2, 300행)
컬럼: CLM_NO, SO_NO, CLM_DT, CLM_TP, AMT, ST

## ERP_B.TB_SD_PRC_LIST  (ERP_B/TB_SD_PRC_LIST, 400행)
컬럼: MATL_NO, CHNL, APLY_DT, UPRC, CURR

## ERP_B.TB_SD_PRC_LIST_2  (ERP_B/TB_SD_PRC_LIST_2, 400행)
컬럼: MATL_NO, CHNL, APLY_DT, UPRC, CURR

## ERP_B.TB_SD_QUOT_H  (ERP_B/TB_SD_QUOT_H, 900행)
컬럼: QT_NO, CUST_NO, QT_DT, VLD_DT, STAT, AMT

## ERP_B.TB_SD_QUOT_H_2  (ERP_B/TB_SD_QUOT_H_2, 900행)
컬럼: QT_NO, CUST_NO, QT_DT, VLD_DT, STAT, AMT

## ERP_B.TB_SD_QUOT_H_3  (ERP_B/TB_SD_QUOT_H_3, 900행)
컬럼: QT_NO, CUST_NO, QT_DT, VLD_DT, STAT, AMT

## ERP_B.TB_SV_VISIT  (ERP_B/TB_SV_VISIT, 500행)
컬럼: VST_NO, REQ_NO, VST_DT, VST_ST, TRVL_KM

## ERP_B.TB_SV_VISIT_2  (ERP_B/TB_SV_VISIT_2, 500행)
컬럼: VST_NO, REQ_NO, VST_DT, VST_ST, TRVL_KM

## ERP_B.TB_SY_FILE  (ERP_B/TB_SY_FILE, 300행)
컬럼: FILE_ID, REF_NO, FILE_NM, SIZE_KB, CRT_DTM

## ERP_B.TB_SY_FILE_2  (ERP_B/TB_SY_FILE_2, 300행)
컬럼: FILE_ID, REF_NO, FILE_NM, SIZE_KB, CRT_DTM

## ERP_B.TB_SY_FILE_3  (ERP_B/TB_SY_FILE_3, 300행)
컬럼: FILE_ID, REF_NO, FILE_NM, SIZE_KB, CRT_DTM

## ERP_B.TB_SY_LOG_ACS  (ERP_B/TB_SY_LOG_ACS, 1,500행)
컬럼: LOG_ID, USR_ID, ACS_DTM, MENU_ID, RSLT

## ERP_B.TB_SY_LOG_ACS_2  (ERP_B/TB_SY_LOG_ACS_2, 1,500행)
컬럼: LOG_ID, USR_ID, ACS_DTM, MENU_ID, RSLT

## ERP_B.TB_SY_LOG_ACS_3  (ERP_B/TB_SY_LOG_ACS_3, 1,500행)
컬럼: LOG_ID, USR_ID, ACS_DTM, MENU_ID, RSLT

## ERP_B.TB_SY_MENU  (ERP_B/TB_SY_MENU, 80행)
컬럼: MENU_ID, MENU_NM, SORT_NO, USE_YN

## ERP_B.TB_SY_MENU_2  (ERP_B/TB_SY_MENU_2, 80행)
컬럼: MENU_ID, MENU_NM, SORT_NO, USE_YN

## ERP_B.TB_SY_ROLE  (ERP_B/TB_SY_ROLE, 8행)
컬럼: ROLE_ID, ROLE_NM, USE_YN

## ERP_B.TB_SY_ROLE_2  (ERP_B/TB_SY_ROLE_2, 8행)
컬럼: ROLE_ID, ROLE_NM, USE_YN

## ERP_B.TB_SY_USER_ROLE  (ERP_B/TB_SY_USER_ROLE, 120행)
컬럼: USR_ID, ROLE_ID, GRNT_DT

## ERP_B.TB_SY_USER_ROLE_2  (ERP_B/TB_SY_USER_ROLE_2, 120행)
컬럼: USR_ID, ROLE_ID, GRNT_DT

## ERP_B.TB_TR_ROUTE  (ERP_B/TB_TR_ROUTE, 30행)
컬럼: ROUTE_ID, FR_PLNT, TO_NATN, DIST_KM, LT_DAY

## ERP_B.TB_TR_ROUTE_2  (ERP_B/TB_TR_ROUTE_2, 30행)
컬럼: ROUTE_ID, FR_PLNT, TO_NATN, DIST_KM, LT_DAY

## ERP_B.TB_WH_ADJ  (ERP_B/TB_WH_ADJ, 200행)
컬럼: ADJ_NO, PLNT, MATL_NO, ADJ_DT, BF_QTY, AF_QTY, RSN_CD

## ERP_B.TB_WH_ADJ_2  (ERP_B/TB_WH_ADJ_2, 200행)
컬럼: ADJ_NO, PLNT, MATL_NO, ADJ_DT, BF_QTY, AF_QTY, RSN_CD

## ERP_B.TB_WH_ADJ_3  (ERP_B/TB_WH_ADJ_3, 200행)
컬럼: ADJ_NO, PLNT, MATL_NO, ADJ_DT, BF_QTY, AF_QTY, RSN_CD

## ERP_B.TB_WH_INOUT  (ERP_B/TB_WH_INOUT, 1,200행)
컬럼: IO_NO, PLNT, MATL_NO, IO_DT, IO_GB, QTY

## ERP_B.TB_WH_INOUT_2  (ERP_B/TB_WH_INOUT_2, 1,200행)
컬럼: IO_NO, PLNT, MATL_NO, IO_DT, IO_GB, QTY

## ERP_B.TB_WH_LOC  (ERP_B/TB_WH_LOC, 200행)
컬럼: PLNT, LOC_CD, ZONE, LOC_TP, USE_YN

## ERP_B.TB_WH_LOC_2  (ERP_B/TB_WH_LOC_2, 200행)
컬럼: PLNT, LOC_CD, ZONE, LOC_TP, USE_YN

## ERP_B.TB_거래처  (ERP_B/TB_거래처, 953행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| customer_id | 거래처코드_임시 | 고객식별자 | 전사 공통 고객 식별자 |  |
| customer_name | 거래처명_1 | 고객명 | 고객(거래처)의 공식 명칭 |  |
| country_code | 국가2 | 국가코드 | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| customer_segment_code | 거래처유형 | 고객세그먼트코드 | 고객 규모/유형 구분 | ENT, SMB, PUB |
| credit_limit_amount | 여신한도_임시 | 여신한도금액 | 고객 여신 한도 (USD 기준) |  |
| business_registration_number | 사업자번호 | 사업자등록번호 | 사업자 등록번호 (합성값) |  |
| created_date | 등록일 | 생성일자 | 레코드 최초 등록 일자 |  |
| last_modified_date | 수정일 | 최종수정일자 | 레코드 최종 변경 일자 |  |
| active_yn | 사용구분 | 사용여부 | 현재 사용(활성) 여부 | Y, N |

## ERP_B.TB_거래처_백업20  (ERP_B/TB_거래처_백업20, 790행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분

## ERP_B.TB_거래처_백업21  (ERP_B/TB_거래처_백업21, 731행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분

## ERP_B.TB_거래처_백업22  (ERP_B/TB_거래처_백업22, 680행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분

## ERP_B.TB_거래처_백업23  (ERP_B/TB_거래처_백업23, 882행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분

## ERP_B.TB_거래처_백업24  (ERP_B/TB_거래처_백업24, 813행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분

## ERP_B.TB_거래처_이력  (ERP_B/TB_거래처_이력, 799행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 변경순번, 변경일시

## ERP_B.TB_거래처_이력_2  (ERP_B/TB_거래처_이력_2, 799행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 변경순번, 변경일시

## ERP_B.TB_거래처_이력_3  (ERP_B/TB_거래처_이력_3, 799행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 변경순번, 변경일시

## ERP_B.TB_거래처_이력_4  (ERP_B/TB_거래처_이력_4, 799행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 변경순번, 변경일시

## ERP_B.TB_거래처_이력_5  (ERP_B/TB_거래처_이력_5, 799행)
컬럼: 거래처코드_임시, 거래처명_1, 국가2, 거래처유형, 여신한도_임시, 사업자번호, 등록일, 수정일, 사용구분, 변경순번, 변경일시

## ERP_B.TB_공통코드  (ERP_B/TB_공통코드, 5행)
컬럼: 그룹, 코드, 코드명

## ERP_B.TB_세금계산서  (ERP_B/TB_세금계산서, 3,794행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| invoice_id | 계산서번호 | 인보이스식별자 | 청구 문서 식별자 |  |
| sales_order_id | 수주번호 | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |
| invoice_date | 발행일 | 청구일자 | 청구 문서 발행 일자 |  |
| invoice_amount | 공급가액(구) | 청구금액 | 청구 공급가액 |  |
| tax_amount | 부가세 | 세액 | 청구 세액 |  |
| currency_code | 화폐 | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| payment_due_date | 입금예정일 | 지급기한일자 | 대금 지급 기한 |  |
| payment_status_code | 수금상태_1 | 수금상태코드 | 청구 대금 수금 상태 | UNPAID, PAID, OVERDUE |

## ERP_B.TB_세금계산서_백업20  (ERP_B/TB_세금계산서_백업20, 3,238행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1

## ERP_B.TB_세금계산서_백업21  (ERP_B/TB_세금계산서_백업21, 3,591행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1

## ERP_B.TB_세금계산서_백업22  (ERP_B/TB_세금계산서_백업22, 2,898행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1

## ERP_B.TB_세금계산서_백업23  (ERP_B/TB_세금계산서_백업23, 3,184행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1

## ERP_B.TB_세금계산서_백업24  (ERP_B/TB_세금계산서_백업24, 3,234행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1

## ERP_B.TB_세금계산서_이력  (ERP_B/TB_세금계산서_이력, 3,186행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 변경순번, 변경일시

## ERP_B.TB_세금계산서_이력_2  (ERP_B/TB_세금계산서_이력_2, 3,186행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 변경순번, 변경일시

## ERP_B.TB_세금계산서_이력_3  (ERP_B/TB_세금계산서_이력_3, 3,186행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 변경순번, 변경일시

## ERP_B.TB_세금계산서_이력_4  (ERP_B/TB_세금계산서_이력_4, 3,186행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 변경순번, 변경일시

## ERP_B.TB_세금계산서_이력_5  (ERP_B/TB_세금계산서_이력_5, 3,186행)
컬럼: 계산서번호, 수주번호, 발행일, 공급가액(구), 부가세, 화폐, 입금예정일, 수금상태_1, 변경순번, 변경일시

## ERP_B.TB_수주  (ERP_B/TB_수주, 6,206행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| sales_order_id | 기타항목16 | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |
| customer_id | 거래처코드 | 고객식별자 | 전사 공통 고객 식별자 |  |
| order_date | 수주일 | 주문일자 | 판매주문 접수 일자 |  |
| order_status_code | 진행상태 | 주문상태코드 | 판매주문 진행 상태 | OPEN, CONFIRMED, SHIPPED, INVOICED, CANCELLED |
| currency_code | 화폐 | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |
| sales_org_code | 관리항목14 | 영업조직코드 | 주문을 처리하는 영업조직 | 1000, 2000 |
| total_net_amount | 수주금액 | 총순매출금액 | 주문 품목 순금액 합계 |  |
| last_modified_date | 수정일 | 최종수정일자 | 레코드 최종 변경 일자 |  |

## ERP_B.TB_수주_백업20  (ERP_B/TB_수주_백업20, 5,524행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일

## ERP_B.TB_수주_백업21  (ERP_B/TB_수주_백업21, 5,209행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일

## ERP_B.TB_수주_백업22  (ERP_B/TB_수주_백업22, 4,425행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일

## ERP_B.TB_수주_백업23  (ERP_B/TB_수주_백업23, 5,768행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일

## ERP_B.TB_수주_백업24  (ERP_B/TB_수주_백업24, 4,682행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일

## ERP_B.TB_수주_이력  (ERP_B/TB_수주_이력, 5,212행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 변경순번, 변경일시

## ERP_B.TB_수주_이력_2  (ERP_B/TB_수주_이력_2, 5,212행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 변경순번, 변경일시

## ERP_B.TB_수주_이력_3  (ERP_B/TB_수주_이력_3, 5,212행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 변경순번, 변경일시

## ERP_B.TB_수주_이력_4  (ERP_B/TB_수주_이력_4, 5,212행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 변경순번, 변경일시

## ERP_B.TB_수주_이력_5  (ERP_B/TB_수주_이력_5, 5,212행)
컬럼: 기타항목16, 거래처코드, 수주일, 진행상태, 화폐, 관리항목14, 수주금액, 수정일, 변경순번, 변경일시

## ERP_B.TB_수주상세  (ERP_B/TB_수주상세, 14,919행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| sales_order_id | 수주번호 | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |
| order_line_number | 순번 | 주문품목번호 | 주문 내 품목 순번 |  |
| product_id | 품목코드 | 제품식별자 | 전사 공통 제품 식별자 |  |
| plant_id | 창고_임시 | 플랜트식별자 | 공장/물류센터 식별자 |  |
| order_quantity | 기타항목24 | 주문수량 | 주문 품목 수량 |  |
| unit_price_amount | 단가 | 판매단가금액 | 주문 통화 기준 판매 단가 |  |
| discount_rate | 할인(구) | 할인율 | 품목 할인율 (0~1) |  |
| net_amount | 금액 | 순매출금액 | 수량 x 단가 x (1-할인율) |  |

## ERP_B.TB_수주상세_백업20  (ERP_B/TB_수주상세_백업20, 10,632행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액

## ERP_B.TB_수주상세_백업21  (ERP_B/TB_수주상세_백업21, 11,982행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액

## ERP_B.TB_수주상세_백업22  (ERP_B/TB_수주상세_백업22, 11,476행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액

## ERP_B.TB_수주상세_백업23  (ERP_B/TB_수주상세_백업23, 13,729행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액

## ERP_B.TB_수주상세_백업24  (ERP_B/TB_수주상세_백업24, 12,525행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액

## ERP_B.TB_수주상세_이력  (ERP_B/TB_수주상세_이력, 12,531행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 변경순번, 변경일시

## ERP_B.TB_수주상세_이력_2  (ERP_B/TB_수주상세_이력_2, 12,531행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 변경순번, 변경일시

## ERP_B.TB_수주상세_이력_3  (ERP_B/TB_수주상세_이력_3, 12,531행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 변경순번, 변경일시

## ERP_B.TB_수주상세_이력_4  (ERP_B/TB_수주상세_이력_4, 12,531행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 변경순번, 변경일시

## ERP_B.TB_수주상세_이력_5  (ERP_B/TB_수주상세_이력_5, 12,531행)
컬럼: 수주번호, 순번, 품목코드, 창고_임시, 기타항목24, 단가, 할인(구), 금액, 변경순번, 변경일시

## ERP_B.TB_창고  (ERP_B/TB_창고, 6행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| plant_id | 창고 | 플랜트식별자 | 공장/물류센터 식별자 |  |
| plant_name | 창고명 | 플랜트명 | 공장/물류센터 명칭 |  |
| country_code | 국가 | 국가코드 | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| sales_org_code | 영업구분 | 영업조직코드 | 주문을 처리하는 영업조직 | 1000, 2000 |

## ERP_B.TB_창고_백업20  (ERP_B/TB_창고_백업20, 5행)
컬럼: 창고, 창고명, 국가, 영업구분

## ERP_B.TB_창고_백업21  (ERP_B/TB_창고_백업21, 4행)
컬럼: 창고, 창고명, 국가, 영업구분

## ERP_B.TB_창고_백업22  (ERP_B/TB_창고_백업22, 4행)
컬럼: 창고, 창고명, 국가, 영업구분

## ERP_B.TB_창고_백업23  (ERP_B/TB_창고_백업23, 5행)
컬럼: 창고, 창고명, 국가, 영업구분

## ERP_B.TB_창고_백업24  (ERP_B/TB_창고_백업24, 4행)
컬럼: 창고, 창고명, 국가, 영업구분

## ERP_B.TB_창고_이력  (ERP_B/TB_창고_이력, 4행)
컬럼: 창고, 창고명, 국가, 영업구분, 변경순번, 변경일시

## ERP_B.TB_창고_이력_2  (ERP_B/TB_창고_이력_2, 4행)
컬럼: 창고, 창고명, 국가, 영업구분, 변경순번, 변경일시

## ERP_B.TB_창고_이력_3  (ERP_B/TB_창고_이력_3, 4행)
컬럼: 창고, 창고명, 국가, 영업구분, 변경순번, 변경일시

## ERP_B.TB_창고_이력_4  (ERP_B/TB_창고_이력_4, 4행)
컬럼: 창고, 창고명, 국가, 영업구분, 변경순번, 변경일시

## ERP_B.TB_창고_이력_5  (ERP_B/TB_창고_이력_5, 4행)
컬럼: 창고, 창고명, 국가, 영업구분, 변경순번, 변경일시

## ERP_B.TB_품목  (ERP_B/TB_품목, 410행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| product_id | 품목코드 | 제품식별자 | 전사 공통 제품 식별자 |  |
| product_name | 품명 | 제품명 | 제품 명칭 |  |
| product_category_code | 품목군_임시 | 제품분류코드 | 제품 대분류 | ELEC, MECH, CHEM, PACK |
| unit_of_measure_code | 단위 | 단위코드 | 기본 수량 단위 | EA, KG, BOX |
| list_price_amount | 예비9 | 표준단가금액 | 제품 표준 판매 단가 |  |
| currency_code | 화폐 | 통화코드 | ISO 4217 통화코드 | KRW, USD, JPY, CNY, EUR |

## ERP_B.TB_품목_백업20  (ERP_B/TB_품목_백업20, 326행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐

## ERP_B.TB_품목_백업21  (ERP_B/TB_품목_백업21, 297행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐

## ERP_B.TB_품목_백업22  (ERP_B/TB_품목_백업22, 328행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐

## ERP_B.TB_품목_백업23  (ERP_B/TB_품목_백업23, 375행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐

## ERP_B.TB_품목_백업24  (ERP_B/TB_품목_백업24, 320행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐

## ERP_B.TB_품목_이력  (ERP_B/TB_품목_이력, 344행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 변경순번, 변경일시

## ERP_B.TB_품목_이력_2  (ERP_B/TB_품목_이력_2, 344행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 변경순번, 변경일시

## ERP_B.TB_품목_이력_3  (ERP_B/TB_품목_이력_3, 344행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 변경순번, 변경일시

## ERP_B.TB_품목_이력_4  (ERP_B/TB_품목_이력_4, 344행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 변경순번, 변경일시

## ERP_B.TB_품목_이력_5  (ERP_B/TB_품목_이력_5, 344행)
컬럼: 품목코드, 품명, 품목군_임시, 단위, 예비9, 화폐, 변경순번, 변경일시

## SCM.ap_open  (SCM/ap_open, 300행)
컬럼: ap_no, vndr_no, doc_dt, due_dt, amt, clr_yn

## SCM.ap_open_2  (SCM/ap_open_2, 300행)
컬럼: ap_no, vndr_no, doc_dt, due_dt, amt, clr_yn

## SCM.ar_open  (SCM/ar_open, 300행)
컬럼: ar_no, cust_no, doc_dt, due_dt, amt, clr_yn

## SCM.ar_open_2  (SCM/ar_open_2, 300행)
컬럼: ar_no, cust_no, doc_dt, due_dt, amt, clr_yn

## SCM.ar_open_3  (SCM/ar_open_3, 300행)
컬럼: ar_no, cust_no, doc_dt, due_dt, amt, clr_yn

## SCM.cd_master  (SCM/cd_master, 15행)
컬럼: grp, cd, cd_nm

## SCM.cs_agr  (SCM/cs_agr, 800행)
컬럼: cust_no, agr_tp, agr_yn, agr_dt

## SCM.cs_agr_2  (SCM/cs_agr_2, 800행)
컬럼: cust_no, agr_tp, agr_yn, agr_dt

## SCM.cs_agr_3  (SCM/cs_agr_3, 800행)
컬럼: cust_no, agr_tp, agr_yn, agr_dt

## SCM.cs_cntct  (SCM/cs_cntct, 900행)
컬럼: cntct_no, cust_no, cntct_dt, cntct_tp, rslt_cd

## SCM.cs_cntct_2  (SCM/cs_cntct_2, 900행)
컬럼: cntct_no, cust_no, cntct_dt, cntct_tp, rslt_cd

## SCM.fi_budget  (SCM/fi_budget, 120행)
컬럼: bdg_yy, org_cd, acct_cd, bdg_amt, use_amt

## SCM.fi_budget_2  (SCM/fi_budget_2, 120행)
컬럼: bdg_yy, org_cd, acct_cd, bdg_amt, use_amt

## SCM.fi_tax_cd  (SCM/fi_tax_cd, 8행)
컬럼: tax_cd, tax_nm, tax_rt, use_yn

## SCM.fi_tax_cd_2  (SCM/fi_tax_cd_2, 8행)
컬럼: tax_cd, tax_nm, tax_rt, use_yn

## SCM.gl_acct  (SCM/gl_acct, 60행)
컬럼: acct_cd, acct_nm, acct_tp, use_yn

## SCM.gl_acct_2  (SCM/gl_acct_2, 60행)
컬럼: acct_cd, acct_nm, acct_tp, use_yn

## SCM.gl_acct_3  (SCM/gl_acct_3, 60행)
컬럼: acct_cd, acct_nm, acct_tp, use_yn

## SCM.gl_jrnl_d  (SCM/gl_jrnl_d, 900행)
컬럼: jrnl_no, ln_no, acct_cd, dc_gb, amt, cctr

## SCM.gl_jrnl_d_2  (SCM/gl_jrnl_d_2, 900행)
컬럼: jrnl_no, ln_no, acct_cd, dc_gb, amt, cctr

## SCM.gl_jrnl_d_3  (SCM/gl_jrnl_d_3, 900행)
컬럼: jrnl_no, ln_no, acct_cd, dc_gb, amt, cctr

## SCM.hr_attnd  (SCM/hr_attnd, 400행)
컬럼: emp_no, wrk_dt, in_tm, out_tm, attnd_cd, ot_hr

## SCM.hr_attnd_2  (SCM/hr_attnd_2, 400행)
컬럼: emp_no, wrk_dt, in_tm, out_tm, attnd_cd, ot_hr

## SCM.hr_org  (SCM/hr_org, 20행)
컬럼: org_cd, org_nm, up_org, use_yn

## SCM.hr_org_2  (SCM/hr_org_2, 20행)
컬럼: org_cd, org_nm, up_org, use_yn

## SCM.hr_payroll  (SCM/hr_payroll, 300행)
컬럼: emp_no, pay_ym, base_amt, allw_amt, ded_amt, net_amt

## SCM.hr_payroll_2  (SCM/hr_payroll_2, 300행)
컬럼: emp_no, pay_ym, base_amt, allw_amt, ded_amt, net_amt

## SCM.hr_payroll_3  (SCM/hr_payroll_3, 300행)
컬럼: emp_no, pay_ym, base_amt, allw_amt, ded_amt, net_amt

## SCM.loc_master  (SCM/loc_master, 6행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| plant_id | loc_id | 플랜트식별자 | 공장/물류센터 식별자 |  |
| plant_name | locnm | 플랜트명 | 공장/물류센터 명칭 |  |
| country_code | cntry_no | 국가코드 | ISO 3166-1 alpha-2 국가코드 | KR, US, JP, CN, DE, VN, IN, GB, MX, BR |
| sales_org_code | src_sys | 영업조직코드 | 주문을 처리하는 영업조직 | 1000, 2000 |

## SCM.loc_master_bak20  (SCM/loc_master_bak20, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys

## SCM.loc_master_bak21  (SCM/loc_master_bak21, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys

## SCM.loc_master_bak22  (SCM/loc_master_bak22, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys

## SCM.loc_master_bak23  (SCM/loc_master_bak23, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys

## SCM.loc_master_bak24  (SCM/loc_master_bak24, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys

## SCM.loc_master_hist  (SCM/loc_master_hist, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys, chg_seq, chg_ts

## SCM.loc_master_hist_2  (SCM/loc_master_hist_2, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys, chg_seq, chg_ts

## SCM.loc_master_hist_3  (SCM/loc_master_hist_3, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys, chg_seq, chg_ts

## SCM.loc_master_hist_4  (SCM/loc_master_hist_4, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys, chg_seq, chg_ts

## SCM.loc_master_hist_5  (SCM/loc_master_hist_5, 4행)
컬럼: loc_id, locnm, cntry_no, src_sys, chg_seq, chg_ts

## SCM.mk_coupon  (SCM/mk_coupon, 60행)
컬럼: cpn_id, cpn_nm, dc_tp, dc_val, st_dt, end_dt

## SCM.mk_coupon_2  (SCM/mk_coupon_2, 60행)
컬럼: cpn_id, cpn_nm, dc_tp, dc_val, st_dt, end_dt

## SCM.mk_coupon_use  (SCM/mk_coupon_use, 600행)
컬럼: cpn_id, cust_no, use_dt, so_no, dc_amt

## SCM.mk_coupon_use_2  (SCM/mk_coupon_use_2, 600행)
컬럼: cpn_id, cust_no, use_dt, so_no, dc_amt

## SCM.mm_pr_d  (SCM/mm_pr_d, 800행)
컬럼: pr_no, seq, matl_no, qty, need_dt

## SCM.mm_pr_d_2  (SCM/mm_pr_d_2, 800행)
컬럼: pr_no, seq, matl_no, qty, need_dt

## SCM.pp_rout  (SCM/pp_rout, 250행)
컬럼: matl_no, op_seq, wc_cd, std_tm

## SCM.pp_rout_2  (SCM/pp_rout_2, 250행)
컬럼: matl_no, op_seq, wc_cd, std_tm

## SCM.pp_rout_3  (SCM/pp_rout_3, 250행)
컬럼: matl_no, op_seq, wc_cd, std_tm

## SCM.qm_defect  (SCM/qm_defect, 250행)
컬럼: def_no, insp_no, def_cd, qty, act_st

## SCM.qm_defect_2  (SCM/qm_defect_2, 250행)
컬럼: def_no, insp_no, def_cd, qty, act_st

## SCM.qm_defect_cd  (SCM/qm_defect_cd, 6행)
컬럼: def_cd, def_nm, sev

## SCM.qm_defect_cd_2  (SCM/qm_defect_cd_2, 6행)
컬럼: def_cd, def_nm, sev

## SCM.qm_insp  (SCM/qm_insp, 400행)
컬럼: insp_no, matl_no, insp_dt, insp_tp, smpl_qty, ng_qty, rslt

## SCM.qm_insp_2  (SCM/qm_insp_2, 400행)
컬럼: insp_no, matl_no, insp_dt, insp_tp, smpl_qty, ng_qty, rslt

## SCM.sd_claim  (SCM/sd_claim, 300행)
컬럼: clm_no, so_no, clm_dt, clm_tp, amt, st

## SCM.sd_claim_2  (SCM/sd_claim_2, 300행)
컬럼: clm_no, so_no, clm_dt, clm_tp, amt, st

## SCM.sd_claim_3  (SCM/sd_claim_3, 300행)
컬럼: clm_no, so_no, clm_dt, clm_tp, amt, st

## SCM.sd_prc_list  (SCM/sd_prc_list, 400행)
컬럼: matl_no, chnl, aply_dt, uprc, curr

## SCM.sd_prc_list_2  (SCM/sd_prc_list_2, 400행)
컬럼: matl_no, chnl, aply_dt, uprc, curr

## SCM.sd_prc_list_3  (SCM/sd_prc_list_3, 400행)
컬럼: matl_no, chnl, aply_dt, uprc, curr

## SCM.sd_quot_h  (SCM/sd_quot_h, 900행)
컬럼: qt_no, cust_no, qt_dt, vld_dt, stat, amt

## SCM.sd_quot_h_2  (SCM/sd_quot_h_2, 900행)
컬럼: qt_no, cust_no, qt_dt, vld_dt, stat, amt

## SCM.sku_master  (SCM/sku_master, 413행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| product_id | ZZ_FLD058 | 제품식별자 | 전사 공통 제품 식별자 |  |
| product_name | sk_dsc | 제품명 | 제품 명칭 |  |
| unit_of_measure_code | sku_uom | 단위코드 | 기본 수량 단위 | EA, KG, BOX |

## SCM.sku_master_bak20  (SCM/sku_master_bak20, 371행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom

## SCM.sku_master_bak21  (SCM/sku_master_bak21, 318행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom

## SCM.sku_master_bak22  (SCM/sku_master_bak22, 377행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom

## SCM.sku_master_bak23  (SCM/sku_master_bak23, 314행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom

## SCM.sku_master_bak24  (SCM/sku_master_bak24, 387행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom

## SCM.sku_master_hist  (SCM/sku_master_hist, 345행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, chg_seq, chg_ts

## SCM.sku_master_hist_2  (SCM/sku_master_hist_2, 345행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, chg_seq, chg_ts

## SCM.sku_master_hist_3  (SCM/sku_master_hist_3, 345행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, chg_seq, chg_ts

## SCM.sku_master_hist_4  (SCM/sku_master_hist_4, 345행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, chg_seq, chg_ts

## SCM.sku_master_hist_5  (SCM/sku_master_hist_5, 345행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, chg_seq, chg_ts

## SCM.stg_loc_master  (SCM/stg_loc_master, 7행)
컬럼: loc_id, locnm, cntry_no, src_sys, proc_st

## SCM.stg_loc_master_2  (SCM/stg_loc_master_2, 7행)
컬럼: loc_id, locnm, cntry_no, src_sys, proc_st

## SCM.stg_loc_master_3  (SCM/stg_loc_master_3, 7행)
컬럼: loc_id, locnm, cntry_no, src_sys, proc_st

## SCM.stg_loc_master_4  (SCM/stg_loc_master_4, 7행)
컬럼: loc_id, locnm, cntry_no, src_sys, proc_st

## SCM.stg_loc_master_5  (SCM/stg_loc_master_5, 7행)
컬럼: loc_id, locnm, cntry_no, src_sys, proc_st

## SCM.stg_sku_master  (SCM/stg_sku_master, 462행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, proc_st

## SCM.stg_sku_master_2  (SCM/stg_sku_master_2, 462행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, proc_st

## SCM.stg_sku_master_3  (SCM/stg_sku_master_3, 462행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, proc_st

## SCM.stg_sku_master_4  (SCM/stg_sku_master_4, 462행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, proc_st

## SCM.stg_sku_master_5  (SCM/stg_sku_master_5, 462행)
컬럼: ZZ_FLD058, sk_dsc, sku_uom, proc_st

## SCM.stg_wms_inventory  (SCM/stg_wms_inventory, 2,756행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, proc_st

## SCM.stg_wms_inventory_2  (SCM/stg_wms_inventory_2, 2,756행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, proc_st

## SCM.stg_wms_inventory_3  (SCM/stg_wms_inventory_3, 2,756행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, proc_st

## SCM.stg_wms_inventory_4  (SCM/stg_wms_inventory_4, 2,756행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, proc_st

## SCM.stg_wms_shipment  (SCM/stg_wms_shipment, 43,329행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, proc_st

## SCM.stg_wms_shipment_2  (SCM/stg_wms_shipment_2, 43,329행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, proc_st

## SCM.stg_wms_shipment_3  (SCM/stg_wms_shipment_3, 43,329행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, proc_st

## SCM.stg_wms_shipment_4  (SCM/stg_wms_shipment_4, 43,329행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, proc_st

## SCM.sv_visit  (SCM/sv_visit, 500행)
컬럼: vst_no, req_no, vst_dt, vst_st, trvl_km

## SCM.sv_visit_2  (SCM/sv_visit_2, 500행)
컬럼: vst_no, req_no, vst_dt, vst_st, trvl_km

## SCM.sv_visit_3  (SCM/sv_visit_3, 500행)
컬럼: vst_no, req_no, vst_dt, vst_st, trvl_km

## SCM.sy_file  (SCM/sy_file, 300행)
컬럼: file_id, ref_no, file_nm, size_kb, crt_dtm

## SCM.sy_file_2  (SCM/sy_file_2, 300행)
컬럼: file_id, ref_no, file_nm, size_kb, crt_dtm

## SCM.sy_log_acs  (SCM/sy_log_acs, 1,500행)
컬럼: log_id, usr_id, acs_dtm, menu_id, rslt

## SCM.sy_log_acs_2  (SCM/sy_log_acs_2, 1,500행)
컬럼: log_id, usr_id, acs_dtm, menu_id, rslt

## SCM.sy_menu  (SCM/sy_menu, 80행)
컬럼: menu_id, menu_nm, sort_no, use_yn

## SCM.sy_menu_2  (SCM/sy_menu_2, 80행)
컬럼: menu_id, menu_nm, sort_no, use_yn

## SCM.sy_menu_3  (SCM/sy_menu_3, 80행)
컬럼: menu_id, menu_nm, sort_no, use_yn

## SCM.sy_role  (SCM/sy_role, 8행)
컬럼: role_id, role_nm, use_yn

## SCM.sy_role_2  (SCM/sy_role_2, 8행)
컬럼: role_id, role_nm, use_yn

## SCM.sy_role_3  (SCM/sy_role_3, 8행)
컬럼: role_id, role_nm, use_yn

## SCM.sy_user_role  (SCM/sy_user_role, 120행)
컬럼: usr_id, role_id, grnt_dt

## SCM.sy_user_role_2  (SCM/sy_user_role_2, 120행)
컬럼: usr_id, role_id, grnt_dt

## SCM.sy_user_role_3  (SCM/sy_user_role_3, 120행)
컬럼: usr_id, role_id, grnt_dt

## SCM.tr_route  (SCM/tr_route, 30행)
컬럼: route_id, fr_plnt, to_natn, dist_km, lt_day

## SCM.tr_route_2  (SCM/tr_route_2, 30행)
컬럼: route_id, fr_plnt, to_natn, dist_km, lt_day

## SCM.wh_adj  (SCM/wh_adj, 200행)
컬럼: adj_no, plnt, matl_no, adj_dt, bf_qty, af_qty, rsn_cd

## SCM.wh_adj_2  (SCM/wh_adj_2, 200행)
컬럼: adj_no, plnt, matl_no, adj_dt, bf_qty, af_qty, rsn_cd

## SCM.wh_inout  (SCM/wh_inout, 1,200행)
컬럼: io_no, plnt, matl_no, io_dt, io_gb, qty

## SCM.wh_inout_2  (SCM/wh_inout_2, 1,200행)
컬럼: io_no, plnt, matl_no, io_dt, io_gb, qty

## SCM.wh_loc  (SCM/wh_loc, 200행)
컬럼: plnt, loc_cd, zone, loc_tp, use_yn

## SCM.wh_loc_2  (SCM/wh_loc_2, 200행)
컬럼: plnt, loc_cd, zone, loc_tp, use_yn

## SCM.wh_loc_3  (SCM/wh_loc_3, 200행)
컬럼: plnt, loc_cd, zone, loc_tp, use_yn

## SCM.wms_inventory  (SCM/wms_inventory, 2,461행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| plant_id | loc_id | 플랜트식별자 | 공장/물류센터 식별자 |  |
| product_id | sku | 제품식별자 | 전사 공통 제품 식별자 |  |
| on_hand_quantity | oh_qty | 현재고수량 | 스냅샷 시점 가용 재고 |  |
| snapshot_date | snap_dt_TMP | 스냅샷일자 | 재고 스냅샷 기준 일자 |  |

## SCM.wms_inventory_bak20  (SCM/wms_inventory_bak20, 2,193행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP

## SCM.wms_inventory_bak21  (SCM/wms_inventory_bak21, 2,130행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP

## SCM.wms_inventory_bak22  (SCM/wms_inventory_bak22, 2,041행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP

## SCM.wms_inventory_bak23  (SCM/wms_inventory_bak23, 1,955행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP

## SCM.wms_inventory_bak24  (SCM/wms_inventory_bak24, 1,990행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP

## SCM.wms_inventory_hist  (SCM/wms_inventory_hist, 2,066행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, chg_seq, chg_ts

## SCM.wms_inventory_hist_2  (SCM/wms_inventory_hist_2, 2,066행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, chg_seq, chg_ts

## SCM.wms_inventory_hist_3  (SCM/wms_inventory_hist_3, 2,066행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, chg_seq, chg_ts

## SCM.wms_inventory_hist_4  (SCM/wms_inventory_hist_4, 2,066행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, chg_seq, chg_ts

## SCM.wms_inventory_hist_5  (SCM/wms_inventory_hist_5, 2,066행)
컬럼: loc_id, sku, oh_qty, snap_dt_TMP, chg_seq, chg_ts

## SCM.wms_shipment  (SCM/wms_shipment, 38,687행)
| 컬럼 | 원래 이름 | 표준용어 | 설명 | 표준 허용값 |
|---|---|---|---|---|
| delivery_id | SHP_ID | 출하식별자 | 출하(배송) 문서 식별자 |  |
| sales_order_id | ref_doc_no | 판매주문식별자 | 전사 공통 판매주문 식별자 |  |
| order_line_number | ref_line | 주문품목번호 | 주문 내 품목 순번 |  |
| product_id | sku | 제품식별자 | 전사 공통 제품 식별자 |  |
| plant_id | ATTR15 | 플랜트식별자 | 공장/물류센터 식별자 |  |
| shipped_quantity | shp_qty | 출하수량 | 출하 수량 |  |
| ship_date | shp_dt | 출하일자 | 출하(예정) 일자 |  |
| delivery_date | dlv_dt | 배송완료일자 | 고객 인도 완료 일자 |  |
| delivery_status_code | shpstat | 배송상태코드 | 출하/배송 진행 상태 | PLANNED, IN_TRANSIT, DELIVERED |
| carrier_code | carr_TMP | 운송사코드 | 운송사 구분 | CARR01, CARR02, CARR03, CARR04 |
| etl_batch | etl_batch | (표준 매핑 없음) | | |

## SCM.wms_shipment_bak20  (SCM/wms_shipment_bak20, 30,695행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch

## SCM.wms_shipment_bak21  (SCM/wms_shipment_bak21, 27,530행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch

## SCM.wms_shipment_bak22  (SCM/wms_shipment_bak22, 28,149행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch

## SCM.wms_shipment_bak23  (SCM/wms_shipment_bak23, 31,125행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch

## SCM.wms_shipment_bak24  (SCM/wms_shipment_bak24, 29,934행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch

## SCM.wms_shipment_hist  (SCM/wms_shipment_hist, 32,496행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, chg_seq, chg_ts

## SCM.wms_shipment_hist_2  (SCM/wms_shipment_hist_2, 32,496행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, chg_seq, chg_ts

## SCM.wms_shipment_hist_3  (SCM/wms_shipment_hist_3, 32,496행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, chg_seq, chg_ts

## SCM.wms_shipment_hist_4  (SCM/wms_shipment_hist_4, 32,496행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, chg_seq, chg_ts

## SCM.wms_shipment_hist_5  (SCM/wms_shipment_hist_5, 32,496행)
컬럼: SHP_ID, ref_doc_no, ref_line, sku, ATTR15, shp_qty, shp_dt, dlv_dt, shpstat, carr_TMP, etl_batch, chg_seq, chg_ts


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
답을 `/home/claude/exp/hard/runs/out_RUN_ID.json` 파일에 JSON 객체 하나로 쓴다. 예: {"H01": "KR", "H02": 12.3}
숫자는 질문이 요구한 단위·자릿수의 JSON 숫자로(쉼표·단위 없이), 이름은 데이터에 있는 그대로의 문자열로 쓴다. 답을 구하지 못한 질문은 null.
