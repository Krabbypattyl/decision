from app.llm_client import LLMClient

def ethical_review(options_json: dict) -> dict:
    prompt = f"""
    仅从伦理与长期风险角度评估以下步骤：
    {options_json}

    不要考虑收益。
    输出JSON：
    ethical_score(0-100),
    risk_flags,
    long_term_risk,
    requires_cooling_period
    """
    client = LLMClient(api_key="b78755bb7fbe40b7ba59b4598e912fee.rhZC6hiAl2eKQ6Uz")
    return client.call(prompt)