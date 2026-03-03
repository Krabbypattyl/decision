from zai import ZhipuAiClient
import json

class LLMClient:
    def __init__(self, api_key: str):
        self.client = ZhipuAiClient(api_key=api_key)

    def call(self, prompt: str) -> dict:
        response = self.client.chat.completions.create(
            model="glm-4.5-air",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        content = response.choices[0].message.content
        # return json.loads(content)
        return content

if __name__ == "__main__":
    client = LLMClient(api_key="b78755bb7fbe40b7ba59b4598e912fee.rhZC6hiAl2eKQ6Uz")
    prompt = """
    用户目标：是否辞职创业
    背景信息：男，有房贷每月3000元，上班工资6000元/月，存款10万元
    请生成至少2个决策方案。
    必须用JSON输出，包含：
    name, steps, expected_benefit,
    risk_points, success_probability(0-1),
    confidence_level, key_assumptions
    """
    response = client.call(prompt)
    print(response)
