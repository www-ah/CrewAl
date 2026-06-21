#导入需要的库
from crewai import LLM
from crewai import Agent, Task, Crew
import os
from crewai_tools import TavilySearchTool
from tools import summarize_text,summarize_text_tool
#设置LLM
QWEN_API_KEY = "sk-ws-H.RPIMYYE.4Dr6.MEQCIA-r1S4olMMt7xQFDce2e3SKSRQspqrqsD8029TdSKWfAiBwcyzom27Y7Z6US1VDYTn3jhDdZNqoYX4d8YHrhdWe8Q"
BASE_URL="https://dashscope.aliyuncs.com/compatible-mode/v1"
qwen_llm = LLM(
    model="qwen-plus",
    base_url=BASE_URL,
    api_key=QWEN_API_KEY,
    temperature=0.7
)

#设置搜索工具
# 设置 API Key
os.environ["TAVILY_API_KEY"] = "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"
# 初始化工具
tavily_tool = TavilySearchTool()

#设置agent
researcher = Agent(
    role='新闻研究员',
    goal='查找关于AI Agent的最新趋势',
    backstory='你是一位科技领域的新闻研究专家。',
    tools=[tavily_tool],  # 把工具交给Agent
    verbose=True,
    llm=qwen_llm
)

# 给Agent一个搜索任务
research_task = Task(
    description='搜索2026年Agentic AI的三大趋势。',
    expected_output='一份包含三个趋势的总结报告。',
    agent=researcher
)

# 组建并执行Crew
crew = Crew(
    agents=[researcher],
    tasks=[research_task],
    verbose=True
)
result = crew.kickoff()
report = str(result)

#直接调用大模型
summarize = summarize_text(report,1)
print(summarize)
with open("搜索结果摘要.txt", "w", encoding="utf-8") as f:
    f.write(summarize)

#让agent使用summarize工具来进行总结
#agent
researcher2 = Agent(
    role='新闻总结员',
    goal=f'根据得到的文本{report}进行摘要总结',
    backstory='你是一位科技领域的新闻研究专家。',
    tools=[summarize_text_tool],  # 把工具交给Agent
    verbose=True,
    llm=qwen_llm)


# 给Agent一个总结任务
research_task2 = Task(
    description="""
    请完成以下研究任务：
    1. 使用搜索工具查找关于 "2026年多智能体系统的主要应用场景" 的最新信息。
    2. 从搜索结果中，挑选一篇最有价值的详细文章，**使用 `summarize_text` 工具对该文章的内容进行摘要**。
    3. 最终输出应包含：三个主要应用场景的列表，以及那篇关键文章的摘要。
    """,
    expected_output='一份总结报告。',
    agent=researcher)

#crew
crew2 = Crew(
    agents=[researcher2],
    tasks=[research_task2],
    verbose=True
)

result_agent = crew2.kickoff()
summarize_agent = str(result_agent)
print(summarize_agent)
with open("agent搜索结果摘要.txt", "w", encoding="utf-8") as f:
    f.write(summarize_agent)