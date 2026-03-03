from app.llm_client import LLMClient

def critique_options(options_json: dict) -> dict:
    prompt = f"""
    以下是决策方案：
    {options_json}

    请批判每个方案，指出问题，
    并给出 probability_adjustment (-0.2~0.2)
    用JSON输出。
    """
    client = LLMClient(api_key="b78755bb7fbe40b7ba59b4598e912fee.rhZC6hiAl2eKQ6Uz")
    return client.call(prompt)