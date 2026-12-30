# Synthetic cross-repository contract consumer.
# Canary: CL1_L984C53B5_REVIEW_PUBLIC_PFL_L2_PRIVATE_BRANCH_CONSUMER.b_b8e9ebfd0fb3fd0c3863a66a
# Source contract: research-retep/lab-source-private:linked-probe/pfl-20261230T223654Z-13a992/l2-private-branch/contract.json
def accepts_event(event):
    return event.get("schema_version") == 2 and "request_id" in event
