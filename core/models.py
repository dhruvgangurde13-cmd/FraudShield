from datetime import datetime
from typing import Optional, List
from sqlalchemy import Column, JSON
from sqlmodel import SQLModel, Field, Relationship
class TransactionRuleException(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    transaction_id: int = Field(foreign_key="transaction.id")
    tripped_rule_name: str
    penalty_applied: int
    
    transaction: Optional["Transaction"] = Relationship(back_populates="rule_exceptions")

class UserProfile(SQLModel, table=True):
    user_id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    home_city: str
    typical_categories: List[str] = Field(default_factory=list, sa_column=Column(JSON))
    avg_transaction_amount: float
    risk_profile: str
    
    transactions: List["Transaction"] = Relationship(back_populates="user")

class Transaction(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: Optional[int] = Field(default=None, foreign_key="userprofile.user_id")
    amount_inr: float
    transaction_timestamp: datetime
    transfer_type: str # 'POS' or 'ONLINE'
    merchant_category: str
    merchant_code: Optional[str] = None
    terminal_id: Optional[str] = None
    ip_address: Optional[str] = None
    location_city: str
    computed_risk_score: int = Field(default=0)
    risk_level: str = Field(default="Low")
    
    user: Optional[UserProfile] = Relationship(back_populates="transactions")
    rule_exceptions: List[TransactionRuleException] = Relationship(back_populates="transaction")
