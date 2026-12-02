from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()


class Campaign(Base):
    __tablename__ = "campaigns"
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    target_amount = Column(Numeric(12, 2), nullable=False, default=0)
    pledges = relationship("Pledge", back_populates="campaign")


class Pledge(Base):
    __tablename__ = "pledges"
    id = Column(Integer, primary_key=True)
    campaign_id = Column(Integer, ForeignKey("campaigns.id"), nullable=False)
    donor_name = Column(String(120), nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    currency = Column(String(3), nullable=False, default="IDR")
    status = Column(String(20), nullable=False, default="open")
    created_at = Column(DateTime, nullable=False)
    expires_at = Column(DateTime, nullable=True)
    campaign = relationship("Campaign", back_populates="pledges")
    allocations = relationship("Allocation", back_populates="pledge")


class Allocation(Base):
    __tablename__ = "allocations"
    id = Column(Integer, primary_key=True)
    pledge_id = Column(Integer, ForeignKey("pledges.id"), nullable=False)
    amount = Column(Numeric(12, 2), nullable=False)
    disbursed_at = Column(DateTime, nullable=False)
    pledge = relationship("Pledge", back_populates="allocations")
