from decimal import Decimal

from flask import Blueprint, current_app, jsonify

from .models import Campaign, Pledge
from .services import active_pledges, allocate

bp = Blueprint("api", __name__)


def _session():
    return current_app.config["Session"]()


@bp.get("/campaigns/<int:campaign_id>/pledges")
def list_pledges(campaign_id: int):
    session = _session()
    try:
        pledges = active_pledges(session, campaign_id)
        return jsonify([
            {
                "id": p.id,
                "donor": p.donor_name,
                "amount": str(p.amount),
                "currency": p.currency,
                "expires_at": p.expires_at.isoformat() if p.expires_at else None,
            }
            for p in pledges
        ])
    finally:
        session.close()


@bp.get("/pledges/<int:pledge_id>")
def get_pledge(pledge_id: int):
    session = _session()
    try:
        pledge = session.get(Pledge, pledge_id)
        if pledge is None or pledge.status != "open":
            return jsonify({"error": "not found"}), 404
        active = {p.id for p in active_pledges(session, pledge.campaign_id)}
        if pledge.id not in active:
            return jsonify({"error": "not found"}), 404
        return jsonify({"id": pledge.id, "donor": pledge.donor_name,
                        "amount": str(pledge.amount), "status": pledge.status})
    finally:
        session.close()


@bp.post("/pledges/<int:pledge_id>/allocations")
def post_allocation(pledge_id: int):
    from flask import request

    session = _session()
    try:
        body = request.get_json(force=True) or {}
        amount = Decimal(str(body.get("amount", "0")))
        allocation = allocate(session, pledge_id, amount)
        return jsonify({"id": allocation.id, "amount": str(allocation.amount)}), 201
    except LookupError:
        return jsonify({"error": "not found"}), 404
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    finally:
        session.close()
