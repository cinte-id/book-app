"""Domain logic for pledges and disbursements."""

from datetime import datetime

from sqlalchemy import or_
from sqlalchemy.orm import Session

from .config import LOCAL_TZ
from .models import Allocation, Campaign, Pledge


def business_now() -> datetime:
    """Current time on the business clock, naive, for comparison with stored values."""
    return datetime.now(LOCAL_TZ).replace(tzinfo=None)


def active_pledges(session: Session, campaign_id: int):
    """Open pledges that have not expired."""
    return (
        session.query(Pledge)
        .filter(
            Pledge.campaign_id == campaign_id,
            Pledge.status == "open",
            or_(Pledge.expires_at.is_(None), Pledge.expires_at > business_now()),
        )
        .all()
    )


def total_pledged(session: Session, campaign_id: int):
    return sum((p.amount for p in active_pledges(session, campaign_id)), start=0)


def allocate(session: Session, pledge_id: int, amount, when=None):
    pledge = session.get(Pledge, pledge_id)
    if pledge is None:
        raise LookupError("pledge not found")
    if amount <= 0:
        raise ValueError("allocation must be positive")
    allocation = Allocation(
        pledge_id=pledge_id,
        amount=amount,
        disbursed_at=when or business_now(),
    )
    session.add(allocation)
    session.commit()
    return allocation
