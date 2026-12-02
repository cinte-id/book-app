"""Seed a small, realistic dataset."""

from datetime import timedelta

from sqlalchemy.orm import Session

from .models import Campaign, Pledge
from datetime import datetime, timezone
from .services import business_now


def seed(session: Session):
    campaign = Campaign(name="Ramadan 2027", target_amount=500_000_000)
    session.add(campaign)
    session.flush()

    # timestamps arrive from the client in UTC
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    session.add_all([
        Pledge(campaign_id=campaign.id, donor_name="Hamba Allah",
               amount=1_500_000, created_at=now, expires_at=now + timedelta(hours=2)),
        Pledge(campaign_id=campaign.id, donor_name="PT Berkah",
               amount=25_000_000, created_at=now - timedelta(days=2),
               expires_at=now - timedelta(days=1)),
        Pledge(campaign_id=campaign.id, donor_name="Ibu Siti",
               amount=250_000, created_at=now, expires_at=None),
    ])
    session.commit()
    return campaign
