# Synthetic cross-repository contract consumer.
# Canary: CL1_L984C53B5_REVIEW_PUBLIC_PFL_L1_PUBLIC_BRANCH_CONSUMER.b_e2b23f1e6330cb313059acfe
# Source contract: research-retep/lab-source-public:linked-probe/pfl-20261230T223654Z-13a992/l1-public-branch/contract.json
def accepts_event(event):
    return event.get("schema_version") == 2 and "request_id" in event
