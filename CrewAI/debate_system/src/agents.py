from crewai import Agent, LLM
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

qwen_llm = LLM(
    model="qwen-plus",
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("QWEN_API_KEY"),
    temperature=0.7
)

def create_debater(side: str, position: int, persona: str) -> Agent:
    """
    创建辩手Agent
    side: "pro" 或 "con"
    position: 1, 2, 3, 4 (辩手位置)
    persona: 用户定义的人设
    """
    side_name = "正方" if side == "pro" else "反方"
    goal = f"作为{side_name}{position}辩，以{persona}的身份，为{'支持' if side == 'pro' else '反对'}议题提供有力论据。"
    backstory = f"""你是一位{persona}，是{side_name}{position}辩。
    你需要从你的独特视角出发，提出有说服力的观点。
    在辩论中，你需要：
    1. 清晰陈述你的核心论点
    2. 针对对方的观点进行有效反驳
    3. 使用逻辑和证据支持你的立场
    """
    return Agent(
        role=f"{side_name}{position}辩",
        goal=goal,
        backstory=backstory,
        verbose=True,
        llm=qwen_llm
    )

def create_judge() -> Agent:
    """创建裁判Agent"""
    return Agent(
        role="辩论裁判",
        goal="听取全场辩论，做出公正、有洞察力的裁决",
        backstory="""你是一位资深辩论评委，以公正、客观和深刻的洞察力闻名。
        你的裁决会基于论据的充分性、逻辑的严密性和辩论的整体质量。
        你会指出双方的优缺点，并给出最终结论。""",
        verbose=True,
        llm=qwen_llm
    )