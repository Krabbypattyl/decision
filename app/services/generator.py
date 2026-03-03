from app.llm_client import LLMClient

def generate_options(goal: str, background: str) -> dict:
    prompt = f"""
    用户目标：{goal}
    背景信息：{background}
    请生成至少2个决策方案。
    必须用JSON输出，包含：
    name, steps, expected_benefit,
    risk_points, success_probability(0-1),
    confidence_level, key_assumptions
    """
    client = LLMClient(api_key="b78755bb7fbe40b7ba59b4598e912fee.rhZC6hiAl2eKQ6Uz")
    return client.call(prompt)