
from datetime import datetime, timezone
import uuid


def search_cersai_records(
    customer_id,
    applicant_name=None,
    asset_type=None
):
    """
    Simulated CERSAI registry lookup.

    This is a mock external service for the BankFlow AI demo.
    It does not connect to the actual CERSAI registry.
    """

    reference_id = (
        "MOCK-CERSAI-" + uuid.uuid4().hex[:10].upper()
    )

    # Simulated lookup response
    return {
        "customer_id": customer_id,

        "status": "SUCCESS",

        "source": "MOCK_CERSAI_REGISTRY",

        "is_simulated": True,

        "reference_id": reference_id,

        "search_details": {
            "applicant_name": applicant_name,
            "asset_type": asset_type,
            "search_timestamp": datetime.now(
                timezone.utc
            ).isoformat()
        },

        "registry_result": {
            "search_completed": True,
            "records_found": 0,
            "existing_charges": False,
            "charge_details": []
        },

        "risk_level": "LOW",

        "risk_reasons": [],

        "message": (
            "Simulated CERSAI lookup completed. "
            "No matching security interest records "
            "were returned by the mock service."
        )
    }
