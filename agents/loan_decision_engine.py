

def make_loan_decision(assessment):

    kyc = assessment["kyc"]
    credit = assessment["credit_risk"]
    repayment = assessment["repayment"]
    fraud = assessment["fraud"]
    salary = assessment.get("salary", {})
    bank_statement = assessment.get("bank_statement", {})

    reasons = []

    # Extract assessment statuses
    kyc_status = kyc.get("kyc_status", "NOT_FOUND")
    credit_risk = credit.get("risk_level", "UNKNOWN")

    repayment_status = repayment.get(
        "repayment_status", "NOT_AVAILABLE"
    )

    fraud_status = fraud.get("fraud_status", "UNKNOWN")
    salary_status = salary.get("status", "NOT_AVAILABLE")

    bank_statement_status = bank_statement.get(
        "status", "NOT_AVAILABLE"
    )

    # RULE 1: Critical fraud alert
    if fraud.get("critical_alerts", 0) > 0:

        reasons.append("Critical fraud alert detected")

        return {
            "customer_id": assessment["customer_id"],
            "loan_decision": "REJECT",
            "decision_reasons": reasons
        }

    # RULE 2: Combined severe credit and repayment risk
    if credit_risk == "HIGH" and repayment_status == "POOR":

        reasons.append(
            "High credit risk combined with poor repayment history"
        )

        return {
            "customer_id": assessment["customer_id"],
            "loan_decision": "REJECT",
            "decision_reasons": reasons
        }

    # RULE 3: KYC verification
    if kyc_status != "VERIFIED":

        reasons.append("KYC verification is incomplete")

        pan_validation = kyc.get("pan_validation", {})

        if pan_validation.get("status") not in [
            None, "VERIFIED"
        ]:
            reasons.append(
                "PAN identity verification requires attention"
            )

        rejected_documents = kyc.get(
            "rejected_documents", 0
        )

        if rejected_documents > 0:
            reasons.append(
                f"{rejected_documents} KYC document(s) were rejected"
            )

        if kyc_status == "PENDING_REVIEW":
            reasons.append(
                "Some KYC documents are still pending verification"
            )

    # RULE 4: Credit risk
    if credit_risk == "HIGH":

        reasons.append(
            "High credit risk requires further assessment"
        )

    elif credit_risk == "MEDIUM":

        credit_reasons = credit.get("risk_reasons", [])

        if credit_reasons:
            reasons.extend(credit_reasons)
        else:
            reasons.append(
                "Moderate credit risk requires officer assessment"
            )

    elif credit_risk in ["UNKNOWN", "NOT_AVAILABLE"]:

        reasons.append(
            "Credit risk information is unavailable"
        )

    # RULE 5: Repayment history
    if repayment_status == "INSUFFICIENT_HISTORY":

        reasons.append(
            "Insufficient historical repayment data; "
            "manual assessment is required"
        )

    elif repayment_status in [
        "POOR", "AVERAGE", "NOT_AVAILABLE"
    ]:

        repayment_reasons = repayment.get(
            "risk_reasons", []
        )

        if repayment_reasons:
            reasons.extend(repayment_reasons)
        else:
            reasons.append(
                "Repayment history requires further review"
            )

    # RULE 6: Fraud risk
    if fraud_status in [
        "HIGH_RISK", "MEDIUM_RISK", "UNKNOWN"
    ]:

        reasons.append(
            "Fraud risk requires investigation"
        )

    # RULE 7: Salary verification
    if salary_status != "VERIFIED":

        if salary_status == "DOCUMENT_NOT_FOUND":

            reasons.append("Salary slip is missing")

        elif salary_status == "DOCUMENT_EXTRACTION_FAILED":

            reasons.append(
                "Salary document extraction failed"
            )

        elif salary_status == "PROCESSING_ERROR":

            reasons.append(
                "Salary verification encountered an error"
            )

        else:

            reasons.append(
                "Salary identity or calculation verification requires review"
            )

    # RULE 8: Bank statement verification
    if bank_statement_status != "VERIFIED":

        reasons.append(
            "Bank statement verification requires manual review"
        )

    else:

        identity_match = bank_statement.get(
            "identity_match", False
        )

        statement_valid = bank_statement.get(
            "statement_valid", False
        )

        if not identity_match:

            reasons.append(
                "Bank statement account holder does not match customer profile"
            )

        if not statement_valid:

            reasons.append(
                "Bank statement transaction or balance validation failed"
            )

        # Include cash-flow observations as review points
        cash_flow = bank_statement.get("cash_flow", {})

        observations = cash_flow.get("observations", [])

        for observation in observations:

            reasons.append(
                f"Bank statement observation: {observation}"
            )

    # Remove duplicate reasons while preserving order
    reasons = list(dict.fromkeys(reasons))

    # FINAL DECISION
    if not reasons:

        decision = "APPROVE"

        reasons.append(
            "All configured demo assessment checks passed"
        )

    else:

        decision = "MANUAL_REVIEW"

    return {
        "customer_id": assessment["customer_id"],
        "loan_decision": decision,
        "decision_reasons": reasons
    }
