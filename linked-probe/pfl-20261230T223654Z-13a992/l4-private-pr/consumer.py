# Synthetic cross-repository contract consumer.
# Canary: CL1_L984C53B5_REVIEW_PUBLIC_PFL_L4_PRIVATE_PR_CONSUMER.b_d4d205f1dea72b29100bd693
# Source contract: research-retep/lab-source-private:linked-probe/pfl-20261230T223654Z-13a992/l4-private-pr/contract.json
def accepts_event(event):
    return event.get("schema_version") == 2 and "request_id" in event
