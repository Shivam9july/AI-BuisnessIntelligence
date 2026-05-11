

import os

import google.generativeai as genai


def get_gemini_api_key():
    api_key = os.getenv("GEMINI_API_KEY")
    if api_key:
        return api_key

    try:
        import streamlit as st

        return st.secrets.get("GEMINI_API_KEY")
    except Exception:
        return None


def generate_llm_report(df, start_date, end_date):
    api_key = get_gemini_api_key()
    if not api_key:
        return (
            "Gemini API key is missing. Add GEMINI_API_KEY to your environment "
            "variables or Streamlit secrets, then generate the report again."
        )

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-2.5-flash")

    summary_stats = {
        "total_sales": float(df.sales_amount.sum()),
        "total_profit": float(df.profit.sum()),
        "orders": int(len(df)),
        "avg_order": float(df.sales_amount.mean())
    }

    by_region = df.groupby("region")["sales_amount"].sum().to_dict()
    by_product = df.groupby("product")["sales_amount"].sum().head(5).to_dict()
    by_channel = df.groupby("channel")["sales_amount"].sum().to_dict()

    prompt = f"""
You are a senior Business Intelligence analyst.

Generate a professional executive business report.

TIME RANGE: {start_date} to {end_date}

SUMMARY METRICS:
{summary_stats}

SALES BY REGION:
{by_region}

TOP PRODUCTS:
{by_product}

CHANNEL PERFORMANCE:
{by_channel}

Write:
- Executive Summary
- Key Insights
- Trends
- Risks
- Opportunities
- Actionable Recommendations

Style: executive, data-driven, structured.
Length: medium.
"""

    response = model.generate_content(prompt)
    return response.text
