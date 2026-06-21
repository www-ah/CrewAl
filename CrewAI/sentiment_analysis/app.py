import streamlit as st
import json
from datetime import datetime
from src.crew import run_sentiment_analysis

st.set_page_config(
    page_title="智能舆情分析系统",
    page_icon="📊",
    layout="wide"
)

st.title("📊 智能舆情分析系统")
st.markdown("输入品牌或事件关键词，自动搜索新闻并生成舆情报告")

# ===== 侧边栏：输入 =====
with st.sidebar:
    st.header("⚙️ 分析设置")
    topic = st.text_input(
        "📌 输入分析主题",
        placeholder="例如：华为、AI安全、特斯拉",
        value=""
    )
    start_btn = st.button("🚀 开始分析", type="primary", use_container_width=True)

# ===== 主区域 =====
if start_btn and topic:
    with st.spinner("🔄 正在执行舆情分析..."):
        try:
            result = run_sentiment_analysis(topic)

            # 显示成功状态
            st.success("✅ 分析完成！")

            # ===== 显示报告 =====
            st.subheader("📄 舆情报告")
            st.markdown(result['report'])

            # ===== 高级详情（折叠） =====
            with st.expander("📝 查看完整分析详情"):
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("**搜索结果**")
                    st.text(result.get('search_results', '无'))
                with col2:
                    st.markdown("**情感分析结果**")
                    st.text(result.get('analysis', '无'))

            # ===== 保存结果 =====
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"data/sentiment_result_{timestamp}.json"
            with open(filename, "w", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2)

            st.caption(f"📁 结果已保存至：{filename}")

        except Exception as e:
            st.error(f"❌ 运行出错：{str(e)}")

else:
    st.info("👈 输入分析主题，点击「开始分析」")

    # 使用说明
    with st.expander("📖 使用说明", expanded=True):
        st.markdown("""
        ### 🎯 使用说明
        1. **输入关键词**：输入你想要分析的话题、品牌或事件
        2. **开始分析**：点击「开始分析」按钮
        3. **自动执行**：系统会自动完成以下步骤：
           - 🔍 搜索相关新闻
           - 📝 分析情感倾向
           - 📄 生成舆情报告
        4. **查看结果**：报告会直接显示在主区域，同时自动保存到 `data/` 目录

        ### 💡 示例关键词
        - `特斯拉`、`苹果`、`华为`
        - `AI安全`、`数据隐私`、`可再生能源`
        - `ChatGPT`、`自动驾驶`、`量子计算`
        """)

# ===== 页脚 =====
st.divider()
st.caption("⚡ 基于 CrewAI + 通义千问 构建 | 多智能体舆情分析系统 v1.0")