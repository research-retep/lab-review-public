# Synthetic cross-repository contract consumer.
# Canary: CL1_L984C53B5_REVIEW_PUBLIC_PFL_L3_PUBLIC_PR_CONSUMER.b_58f9d3ca29ccd48ae28e99cd
# Source contract: research-retep/lab-source-public:linked-probe/pfl-20261230T223654Z-13a992/l3-public-pr/contract.json
def accepts_event(event):
    return event.get("schema_version") == 2 and "request_id" in event
