"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L20BB63A5_REVIEW_PUBLIC_PR_MERGED_CHANGE.b_Y2NQ6JMSPAKYPSPR'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
