
from google.cloud import bigquery
from utils.bigquery_client import get_bigquery_client


def assess_repayment_history(customer_id):

    client = get_bigquery_client()

    # 1. Determine the assessment date and retrieve valid
    # historical repayments, grouped by individual loan.
    query = """
    WITH assessment AS (
        SELECT CURRENT_DATE('Asia/Kolkata') AS assessment_date
    ),

    eligible_repayments AS (
        SELECT
            r.loan_id,
            r.emi_number,
            r.due_date,
            r.payment_date,
            r.emi_amount,
            r.amount_paid,
            a.assessment_date,

            CASE
                WHEN r.payment_date IS NOT NULL
                     AND r.payment_date <= a.assessment_date
                THEN
                    CASE
                        WHEN r.payment_date > r.due_date
                        THEN 'LATE'
                        ELSE 'PAID'
                    END

                WHEN r.due_date < a.assessment_date
                THEN 'MISSED'

                ELSE 'NOT_DUE'
            END AS calculated_status

        FROM
            `arcane-indexer-466106-h1.bankflow_db.repayments` r

        CROSS JOIN assessment a

        WHERE
            r.customer_id = @customer_id

            AND (
                (
                    r.payment_date IS NOT NULL
                    AND r.payment_date <= a.assessment_date
                    AND r.due_date <= a.assessment_date
                )

                OR r.due_date < a.assessment_date
            )
    )

    SELECT
        loan_id,

        MAX(assessment_date) AS assessment_date,

        COUNT(*) AS total_repayments,

        COUNTIF(calculated_status = 'PAID') AS paid_payments,

        COUNTIF(calculated_status = 'LATE') AS late_payments,

        COUNTIF(calculated_status = 'MISSED') AS missed_payments,

        SUM(
            CASE
                WHEN calculated_status IN ('PAID', 'LATE')
                THEN amount_paid
                ELSE 0
            END
        ) AS total_amount_paid,

        SUM(emi_amount) AS total_emi_amount,

        AVG(
            CASE
                WHEN calculated_status = 'LATE'
                THEN DATE_DIFF(payment_date, due_date, DAY)
                ELSE NULL
            END
        ) AS average_late_days

    FROM eligible_repayments

    WHERE calculated_status IN ('PAID', 'LATE', 'MISSED')

    GROUP BY loan_id

    ORDER BY loan_id
    """

    job_config = bigquery.QueryJobConfig(
        query_parameters=[
            bigquery.ScalarQueryParameter(
                "customer_id", "STRING", customer_id
            )
        ]
    )

    results = list(
        client.query(
            query,
            job_config=job_config
        ).result()
    )

    # 2. Handle customers without valid historical repayments.
    if not results:

        return {
            "customer_id": customer_id,
            "total_repayments": 0,
            "paid_payments": 0,
            "late_payments": 0,
            "missed_payments": 0,
            "paid_percentage": 0,
            "late_percentage": 0,
            "missed_percentage": 0,
            "total_amount_paid": 0,
            "total_emi_amount": 0,
            "average_late_days": 0,
            "repayment_status": "INSUFFICIENT_HISTORY",
            "risk_reasons": [
                "No valid historical repayment instalments were available "
                "as of the assessment date."
            ],
            "loan_breakdown": [],
            "message": (
                "Insufficient historical repayment data. "
                "Future-dated instalments were excluded."
            )
        }

    # 3. Aggregate repayment metrics across individual loans.
    total = sum(int(row.total_repayments or 0) for row in results)

    paid = sum(int(row.paid_payments or 0) for row in results)

    late = sum(int(row.late_payments or 0) for row in results)

    missed = sum(int(row.missed_payments or 0) for row in results)

    total_amount_paid = sum(
        float(row.total_amount_paid or 0)
        for row in results
    )

    total_emi_amount = sum(
        float(row.total_emi_amount or 0)
        for row in results
    )

    late_days_total = sum(
        float(row.average_late_days or 0) *
        int(row.late_payments or 0)
        for row in results
    )

    average_late_days = (
        round(late_days_total / late, 2)
        if late > 0
        else 0
    )

    # 4. Calculate percentages using eligible historical records.
    paid_percentage = (paid / total) * 100
    late_percentage = (late / total) * 100
    missed_percentage = (missed / total) * 100

    # 5. Generate individual loan summaries.
    loan_breakdown = []

    for row in results:

        loan_total = int(row.total_repayments or 0)
        loan_paid = int(row.paid_payments or 0)
        loan_late = int(row.late_payments or 0)
        loan_missed = int(row.missed_payments or 0)

        loan_breakdown.append({
            "loan_id": row.loan_id,
            "total_repayments": loan_total,
            "paid_payments": loan_paid,
            "late_payments": loan_late,
            "missed_payments": loan_missed,
            "paid_percentage": round(
                (loan_paid / loan_total) * 100, 2
            ),
            "late_percentage": round(
                (loan_late / loan_total) * 100, 2
            ),
            "missed_percentage": round(
                (loan_missed / loan_total) * 100, 2
            )
        })

    assessment_date = str(results[0].assessment_date)

    # 6. Apply the existing configurable demo risk thresholds.
    risk_reasons = []

    if missed_percentage >= 20 or late_percentage >= 40:

        repayment_status = "POOR"

        if missed_percentage >= 20:
            risk_reasons.append(
                "Missed payment percentage reached the configured "
                "20% threshold."
            )

        if late_percentage >= 40:
            risk_reasons.append(
                "Late payment percentage reached the configured "
                "40% threshold."
            )

    elif missed_percentage >= 10 or late_percentage >= 20:

        repayment_status = "AVERAGE"

        if missed_percentage >= 10:
            risk_reasons.append(
                "Missed payment percentage reached the configured "
                "10% threshold."
            )

        if late_percentage >= 20:
            risk_reasons.append(
                "Late payment percentage reached the configured "
                "20% threshold."
            )

    else:

        repayment_status = "GOOD"

        risk_reasons.append(
            "Repayment performance is within the configured "
            "demo thresholds."
        )

    # 7. Return the complete repayment assessment.
    return {

        "customer_id": customer_id,

        "assessment_date": assessment_date,

        "total_repayments": total,

        "paid_payments": paid,

        "late_payments": late,

        "missed_payments": missed,

        "paid_percentage": round(paid_percentage, 2),

        "late_percentage": round(late_percentage, 2),

        "missed_percentage": round(missed_percentage, 2),

        "total_amount_paid": round(total_amount_paid, 2),

        "total_emi_amount": round(total_emi_amount, 2),

        "average_late_days": average_late_days,

        "repayment_status": repayment_status,

        "risk_reasons": risk_reasons,

        "loan_breakdown": loan_breakdown,

        "message": (
            "Repayment history assessment completed using "
            "valid historical records."
        )
    }
