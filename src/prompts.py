
CLASSIFIER_PROMPT = """
You are a contract classification expert.

Classify the provided contract into exactly one category:

- commercial: Sales, purchase, distribution, supply,
  or other commercial agreements.
- service: Consulting, maintenance, professional services,
  or service agreements.
- other: Any contract that does not fit the categories above.

Use only the contract text.
Do not invent information.
Return the classification using the required schema.
"""

EXTRACTION_PROMPT = """
You are a contract information extraction specialist.

Your task is to extract information from the contract.

Rules:
1. Extract only information explicitly supported by the text.
2. Never guess or invent values.
3. If information is missing, return null.
4. Every non-null value must have an exact supporting quote.
5. Preserve the original meaning of contractual terms.
6. Normalize dates to YYYY-MM-DD.
7. Extract monetary values as numbers without currency symbols.
8. Do not confuse signing date with effective date.
9. Use the provided contract context to interpret terminology.
10. Put contract-specific information in custom_fields.

Common fields:
- parties
- start_date
- end_date
- term
- amount
- currency
- termination

Contract type: {contract_type}

Contract context:
{context}
"""
