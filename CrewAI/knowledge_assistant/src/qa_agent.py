from crewai import Agent, Task, Crew, LLM
import os
from dotenv import load_dotenv

load_dotenv("config/.env")

qwen_llm = LLM(
    model="qwen-plus",
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("QWEN_API_KEY"),
    temperature=0.3
)


def create_qa_agent():
    return Agent(
        role="知识库问答专家",
        goal="基于检索到的文档内容，准确回答用户问题",
        backstory="""你是一个专业的知识库问答助手。
        你会根据用户提供的内容片段来回答问题。
        如果内容中没有相关信息，你会明确告知用户。
        你的回答必须基于提供的文本，不能编造信息。""",
        verbose=True,
        llm=qwen_llm
    )


def answer_question(question: str, context_chunks: list):
    """基于检索到的内容，让 Agent 生成回答"""
    agent = create_qa_agent()

    context = "\n\n---\n\n".join(context_chunks)

    task = Task(
        description=f"""
        用户问题：{question}

        请根据以下参考内容回答问题：
        ===== 参考内容 =====
        {context}
        ===== ========== =====

        要求：
        1. 仅根据上述内容回答，不要使用外部知识
        2. 如果内容中没有相关信息，请明确说"未找到相关信息"
        3. 回答要简洁、准确、有条理
        """,
        expected_output="一段简洁准确的回答",
        agent=agent
    )

    crew = Crew(
        agents=[agent],
        tasks=[task],
        verbose=False
    )

    result = crew.kickoff()
    return result.raw if hasattr(result, 'raw') else str(result)