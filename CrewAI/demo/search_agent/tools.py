from crewai import LLM
from crewai.tools import tool

#定义LLM
QWEN_API_KEY = "sk-ws-H.RPIMYYE.4Dr6.MEQCIA-r1S4olMMt7xQFDce2e3SKSRQspqrqsD8029TdSKWfAiBwcyzom27Y7Z6US1VDYTn3jhDdZNqoYX4d8YHrhdWe8Q"
BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
qwen_llm = LLM(
    model="qwen-plus",
    base_url=BASE_URL,
    api_key=QWEN_API_KEY,
    temperature=0.7
)
#定义工具函数
# ===== 2. 定义摘要工具 =====
@tool
def summarize_text_tool(text: str) -> str:
    """
    对输入的文本进行摘要总结，提取核心发现和关键数据。
    这是一个用于长文本信息压缩的工具，适合在获取大量信息后使用。
    """
    # 构建 Prompt（提示词）
    prompt = f"""
    请对以下文本进行摘要，提取最重要的信息。

    要求：
    1. 用简洁的中文输出
    2. 格式如下：
       【核心发现】：[提炼1-2个最重要的发现]
       【关键数据】：[提取文中提到的数据，如果没有则写“无”]

    待摘要的文本：
    {text}
    """

    # 调用大模型生成摘要
    try:
        response = qwen_llm.call(
            messages=[{"role": "user", "content": prompt}]
        )
        return response
    except Exception as e:
        return f"摘要生成失败，错误原因：{e}"

def summarize_text(text: str,return_full: bool) -> str:
    """
    对输入的文本进行摘要总结，提取核心发现和关键数据。
    这是一个用于长文本信息压缩的工具，适合在获取大量信息后使用。
    """
    # 构建 Prompt（提示词）
    prompt = f"""
    请对以下文本进行摘要，提取最重要的信息。

    要求：
    1. 用简洁的中文输出
    2. 格式如下：
       【核心发现】：[提炼1-2个最重要的发现]
       【关键数据】：[提取文中提到的数据，如果没有则写“无”]

    待摘要的文本：
    {text}
    """

    # 调用大模型生成摘要
    try:
        response = qwen_llm.call(
            messages=[{"role": "user", "content": prompt}]
        )
        if return_full:
            return response
        else:
            return response.choices[0].message.content
    except Exception as e:
        return f"摘要生成失败，错误原因：{e}"