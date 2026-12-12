# Name: Muhammad Afnan
# Roll No / Trainee ID: TRN-2026-003588
# Cohort: PSEB-AI-PEW-01
# Date: 12 December 2026
PROMPT_A = [
    r"""We're sorry to hear that your package hasn't arrived. We understand how frustrating this must be.

Please share your order number so we can check the delivery status with our courier partner and investigate what happened. We'll do our best to resolve this as quickly as possible, either by arranging a replacement or issuing a refund if necessary.

Thank you for your patience, and we apologize for the inconvenience.""",
    r"""We're sorry for the inconvenience! We understand how frustrating it can be to be charged twice for the same order.

Please share your order number or transaction details so we can investigate this issue. If a duplicate charge is confirmed, we'll arrange a refund for the extra payment as soon as possible.

Thank you for your patience and understanding!""",
    r"""Thank you for your interest! 😊 I'd be happy to check that for you. Could you please share the shirt's product name or a link to it so I can confirm whether it's available in blue?""",
    r"""We're sorry to hear that something is wrong with your order. We'd be happy to help resolve this for you! Could you please share a few details about the issue you're experiencing? Our team will look into it and work to make things right as quickly as possible. Thank you for your patience!""",
    r"""Hi! I'd be happy to help you update your email address.

Please provide the new email address you'd like to use. For security, we may need to verify your identity before making the change.

Thank you for contacting us!""",
]

PROMPT_B = [
    r"""{
  "category": "delivery",
  "priority": "high",
  "summary": "Customer reports that their package never arrived."
}""",
    r"""{
  "category": "billing",
  "priority": "high",
  "summary": "Customer reports being charged twice for the same order."
}""",
    r"""{
  "category": "other",
  "priority": "low",
  "summary": "Customer is asking whether the shirt is available in blue."
}""",
    r"""{
  "category": "other",
  "priority": "medium",
  "summary": "Customer reports an issue with their order but has not provided specific details."
}""",
    r"""{
  "category": "other",
  "priority": "low",
  "summary": "Customer wants to change their email address."
}""",
]
