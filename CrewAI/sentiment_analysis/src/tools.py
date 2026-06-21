import os
from crewai import LLM
from crewai.tools import tool

# 获取通义千问 LLM
qwen_llm = LLM(
    model="qwen-plus",
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("QWEN_API_KEY"),
    temperature=0.3
)


@tool
def sentiment_analyze(text: str) -> str:
    """
    对给定的文本进行情感倾向分析。
    返回：正面、负面或中性，并附上简要理由。
    """
    prompt = f"""
    请分析以下文本的情感倾向，并给出判断。

    文本：{text}

    要求：
    1. 判断情感倾向：正面、负面、中性
    2. 用一句话说明判断理由
    3. 输出格式：【情感倾向】xxx 【理由】xxx
    """

    try:
        response = qwen_llm.call(messages=[{"role": "user", "content": prompt}])
        result = response.choices[0].message.content if hasattr(response, 'choices') else str(response)
        return result
    except Exception as e:
        return f"【情感倾向】分析失败 【理由】{str(e)}"