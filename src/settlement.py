"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L20BB63A5_REVIEW_PUBLIC_PR_MERGED_CHANGE.a_VJWWM34PIK4TPBL3'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
