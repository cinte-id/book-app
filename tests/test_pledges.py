from datetime import datetime, timedelta, timezone

from app.models import Campaign, Pledge
from app.services import business_now, total_pledged


def utc_now():
    """Timestamps are stored in UTC, as the client sends them."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


def _campaign(session, name="Qurban"):
    c = Campaign(name=name, target_amount=100_000_000)
    session.add(c)
    session.commit()
    return c


def test_open_pledge_without_expiry_is_listed(session):
    c = _campaign(session)
    session.add(Pledge(campaign_id=c.id, donor_name="A", amount=100_000,
                       created_at=utc_now(), expires_at=None))
    session.commit()
    resp = session.query(Pledge).filter_by(campaign_id=c.id).all()
    assert len(resp) == 1


def test_pledge_expiring_in_two_hours_is_still_active(session):
    from app.services import active_pledges

    c = _campaign(session, "Ramadan")
    session.add(Pledge(campaign_id=c.id, donor_name="B", amount=1_500_000,
                       created_at=utc_now(),
                       expires_at=utc_now() + timedelta(hours=2)))
    session.commit()

    active = active_pledges(session, c.id)
    assert len(active) == 1, "a pledge that expires in two hours must still be active"


def test_expired_pledge_is_hidden(session):
    from app.services import active_pledges

    c = _campaign(session, "Zakat")
    session.add(Pledge(campaign_id=c.id, donor_name="C", amount=500_000,
                       created_at=utc_now() - timedelta(days=3),
                       expires_at=utc_now() - timedelta(days=1)))
    session.commit()

    assert active_pledges(session, c.id) == []


def test_total_counts_only_active(session):
    c = _campaign(session, "Wakaf")
    session.add_all([
        Pledge(campaign_id=c.id, donor_name="D", amount=1_000_000,
               created_at=utc_now(), expires_at=None),
        Pledge(campaign_id=c.id, donor_name="E", amount=9_000_000,
               created_at=utc_now() - timedelta(days=5),
               expires_at=utc_now() - timedelta(days=1)),
    ])
    session.commit()

    assert total_pledged(session, c.id) == 1_000_000


def test_unknown_pledge_returns_404(client):
    assert client.get("/pledges/999").status_code == 404
