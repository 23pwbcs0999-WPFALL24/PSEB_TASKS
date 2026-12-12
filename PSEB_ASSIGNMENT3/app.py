# Name: Muhammad Afnan
# Roll No / Trainee ID: TRN-2026-003588
# Cohort: PSEB-AI-PEW-01
# Date: 12 December 2026
import streamlit as st
from typing import Literal
from pydantic import BaseModel, Field, ValidationError


# Define the required response structure
class Ticket(BaseModel):
    category: Literal["billing", "delivery", "other"]
    priority: Literal["low", "medium", "high"]
    summary: str = Field(min_length=1)


st.title("Customer Support Ticket Validator")

st.write("Paste an LLM response below to check whether it is valid.")

reply = st.text_area("LLM Response", height=200)

if st.button("Validate Response"):
    try:
        ticket = Ticket.model_validate_json(reply.strip())

        st.success("Valid response!")

        st.write("**Category:**", ticket.category)
        st.write("**Priority:**", ticket.priority)
        st.write("**Summary:**", ticket.summary)

    except ValidationError:
        st.error(
            "Invalid response. Please provide valid JSON "
            "with category, priority and summary."
        )