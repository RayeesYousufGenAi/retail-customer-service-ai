"""Retail customer support policy evaluator: returns, damaged goods, and refund rules."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OrderContext:
    order_id: str
    days_since_delivery: int
    damaged_in_transit: bool
    final_sale: bool
    amount_usd: float


def decide_refund_policy(order: OrderContext) -> dict:
    if order.amount_usd <= 0:
        raise ValueError("amount_usd must be positive")
    if order.damaged_in_transit:
        return {"eligible": True, "action": "full_refund_or_replacement", "requires_approval": order.amount_usd > 250}
    if order.final_sale:
        return {"eligible": False, "action": "deny_final_sale", "requires_approval": False}
    if order.days_since_delivery <= 30:
        return {"eligible": True, "action": "standard_return_label", "requires_approval": order.amount_usd > 250}
    return {"eligible": False, "action": "offer_store_credit_escalation", "requires_approval": True}
