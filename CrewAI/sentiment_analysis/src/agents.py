from crewai import Agent, LLM
import os
from dotenv import load_dotenv
from crewai_tools import TavilySearchTool

load_dotenv("config/.env")

qwen_llm = LLM(
    model="qwen-plus",
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("QWEN_API_KEY"),
    temperature=0.7
)

# 初始化搜索工具
search_tool = TavilySearchTool()

def create_searcher():
    return Agent(
        role="新闻搜索员",
        goal="搜索关于给定话题的最新新闻",
        backstory="你是一个专业的舆情监测员，擅长使用搜索引擎快速找到相关信息。",
        tools=[search_tool],
        verbose=True,
        llm=qwen_llm
    )

def create_analyst():
    return Agent(
        role="情感分析师",
        goal="对新闻内容进行情感倾向分析",
        backstory="你是一个资深的舆情分析师，擅长从文本中识别情感倾向和潜在风险。",
        tools=[],
        verbose=True,
        llm=qwen_llm
    )

def create_reporter():
    return Agent(
        role="舆情报告撰写员",
        goal="综合搜索结果和情感分析，生成舆情报告",
        backstory="你是一个专业的舆情报告撰写专家，擅长将复杂信息整理成清晰、有洞察力的报告。",
        tools=[],
        verbose=True,
        llm=qwen_llm
    )