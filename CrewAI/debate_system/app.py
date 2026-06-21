# app.py
import streamlit as st
import json
from datetime import datetime
from src.crew import run_debate_stream

# ===== 页面配置 =====
st.set_page_config(
    page_title="多智能体辩论系统",
    page_icon="🎯",
    layout="wide"
)

st.title("🎯 多智能体辩论系统")
st.markdown("设定议题和辩手人设，启动一场 AI 辩论赛！")

# ===== 侧边栏：参数设置 =====
with st.sidebar:
    st.header("⚙️ 辩论设置")

    topic = st.text_input(
        "📌 辩论议题",
        value="人工智能是否应该拥有法律人格？"
    )

    rounds = st.slider(
        "辩论轮数",
        min_value=2, max_value=6, value=4, step=1
    )

    st.divider()

    # ---- 动态人设输入 ----
    st.subheader("🤖 正方辩手人设")
    pro_personas = []
    default_pro = ["激进的技术乐观派", "数据科学家", "创业公司CEO", "未来学家", "科技记者", "产品经理"]
    for i in range(rounds):
        persona = st.text_input(
            f"正方 {i + 1} 辩",
            value=default_pro[i] if i < len(default_pro) else f"正方{i + 1}辩",
            key=f"pro_{i}"
        )
        pro_personas.append(persona if persona.strip() else f"默认正方{i + 1}辩")

    st.divider()

    st.subheader("🤖 反方辩手人设")
    con_personas = []
    default_con = ["保守的伦理学家", "法律专家", "社会学家", "哲学家", "心理学家", "经济学家"]
    for i in range(rounds):
        persona = st.text_input(
            f"反方 {i + 1} 辩",
            value=default_con[i] if i < len(default_con) else f"反方{i + 1}辩",
            key=f"con_{i}"
        )
        con_personas.append(persona if persona.strip() else f"默认反方{i + 1}辩")

    st.divider()

    start_btn = st.button("🚀 开始辩论", type="primary", use_container_width=True)

# ===== 主区域：辩论直播 =====
if start_btn:
    # 初始化 session state 用于存储辩论状态
    if 'debate_running' not in st.session_state:
        st.session_state.debate_running = False

    # 创建占位符
    status_placeholder = st.empty()
    history_placeholder = st.empty()
    verdict_placeholder = st.empty()
    final_placeholder = st.empty()

    # 存储历史显示
    display_history = []

    try:
        # 执行流式辩论
        for update in run_debate_stream(topic, pro_personas, con_personas):

            if update["type"] == "thinking":
                # 显示"思考中"状态
                side_name = "正方" if update["side"] == "pro" else "反方"
                with status_placeholder.container():
                    st.info(
                        f"💭 {side_name} {update['persona']} 思考中... (第 {update['round']}/{update['total_rounds']} 轮)")

            elif update["type"] == "round_complete":
                # 一轮完成，更新历史显示
                display_history.append({
                    "round": update["round"],
                    "pro": update["pro_text"],
                    "con": update["con_text"]
                })

                # 清除状态
                status_placeholder.empty()

                # 显示所有已完成轮次
                with history_placeholder.container():
                    st.subheader("📜 辩论直播")
                    for item in display_history:
                        with st.expander(f"第 {item['round']} 轮", expanded=(item['round'] == len(display_history))):
                            st.markdown(f"**正方发言：**\n{item['pro']}")
                            st.markdown(f"**反方发言：**\n{item['con']}")

            elif update["type"] == "judge_thinking":
                with status_placeholder.container():
                    st.info("⚖️ 裁判正在听取双方辩论，准备裁决...")

            elif update["type"] == "final":
                # 最终裁决
                status_placeholder.empty()

                with verdict_placeholder.container():
                    st.divider()
                    st.subheader("⚖️ 最终裁决")
                    st.success(update["verdict"])

                # 保存结果
                result = {
                    "topic": update["topic"],
                    "rounds": update["rounds"],
                    "history": update["history"],
                    "verdict": update["verdict"]
                }
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"data/debate_result_{timestamp}.json"
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump(result, f, ensure_ascii=False, indent=2)

                final_placeholder.caption(f"📁 结果已保存至 {filename}")

    except Exception as e:
        st.error(f"❌ 运行出错：{str(e)}")
        import traceback

        st.code(traceback.format_exc())

else:
    st.info("👈 在左侧设置辩论参数，然后点击「开始辩论」")

    with st.expander("📖 使用说明"):
        st.markdown("""
        ### 🎯 使用说明
        1. **设定议题**：输入你想辩论的话题
        2. **设定人设**：为每一位辩手设定独特的角色性格
        3. **开始辩论**：点击按钮，系统会自动完成多轮辩论并给出裁决
        4. **查看结果**：
           - 每一轮结束后会立即显示
           - 辩手思考时会显示"思考中..."状态
           - 最终裁决显示在页面底部
        """)