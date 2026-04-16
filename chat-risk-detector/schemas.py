from pydantic import BaseModel
from typing import Optional


class FraudAnalysisRequest(BaseModel):
    # 텍스트 피처 — Spring Boot에서 메시지 분석 후 전달
    has_external_contact: int       # 외부 연락처 유도 여부 (0/1)
    has_external_payment: int       # 앱 외부 결제 유도 여부 (0/1)
    has_urgency: int                # 압박성 표현 여부 (0/1)
    has_phone_number: int           # 전화번호 직접 포함 여부 (0/1)
    fraud_keyword_count: int        # 사기 키워드 등장 횟수

    # 행동 피처 — 대화 패턴
    msg_count: int                  # 총 메시지 수
    avg_msg_length: float           # 평균 메시지 길이
    short_msg_ratio: float          # 5글자 미만 메시지 비율

    # 컨텍스트 피처 — RDS/MongoDB 조회값
    is_new_account: int             # 계정 7일 미만 여부 (0/1)
    no_reviews: int                 # 양쪽 모두 리뷰 없음 (0/1)
    is_before_payment: int          # 결제 전 상태 여부 (0/1)
    prior_reports: int              # 과거 신고 횟수
    owner_review_count: int         # 대여자 리뷰 수
    renter_review_count: int        # 임차자 리뷰 수
    days_since_created: int         # 계정 생성 후 경과 일수


class FraudAnalysisResponse(BaseModel):
    risk_score: float               # 0.0 ~ 1.0
    level: str                      # SAFE / WARNING / DANGER / BLOCK
    reason: Optional[str] = None    # 탐지 이유 (BLOCK일 때 주로 사용)
    ml_score: float                 # ML 모델 원본 점수
