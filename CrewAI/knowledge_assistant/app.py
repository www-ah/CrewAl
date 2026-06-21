import streamlit as st
import os
import tempfile
from src.loader import load_document
from src.splitter import split_text
from src.embedder import Embedder
from src.qa_agent import answer_question

st.set_page_config(
    page_title="知识库问答助手",
    page_icon="📚",
    layout="wide"
)

st.title("📚 知识库问答助手")
st.markdown("管理你的文档知识库，并基于文档内容提问")


# ===== 初始化 Embedder =====
def get_embedder():
    if 'embedder' not in st.session_state:
        st.session_state['embedder'] = Embedder()
        st.session_state['embedder'].get_or_create_collection()
    return st.session_state['embedder']


embedder = get_embedder()

# ===== 本地文档目录 =====
DOCS_DIR = "data/documents"


def scan_local_documents():
    """扫描本地 documents 文件夹，自动添加新文档"""
    if not os.path.exists(DOCS_DIR):
        os.makedirs(DOCS_DIR)
        return

    existing_docs = embedder.get_all_documents()
    added_count = 0

    for filename in os.listdir(DOCS_DIR):
        # 只处理 txt 和 pdf
        if not filename.lower().endswith(('.txt', '.pdf')):
            continue

        # 如果文档已存在，跳过
        if filename in existing_docs:
            continue

        # 加载并添加
        file_path = os.path.join(DOCS_DIR, filename)
        try:
            texts = load_document(file_path)
            chunks = split_text(texts, chunk_size=500, chunk_overlap=50)
            embedder.add_document(filename, chunks)
            added_count += 1
        except Exception as e:
            st.warning(f"⚠️ 加载文档 {filename} 失败：{e}")

    if added_count > 0:
        st.success(f"✅ 自动加载了 {added_count} 个本地文档")


# 执行扫描（只执行一次）
if 'scanned' not in st.session_state:
    scan_local_documents()
    st.session_state['scanned'] = True

# ===== 侧边栏：文档管理 =====
with st.sidebar:
    st.header("📄 文档管理")

    # ---- 上传新文档 ----
    with st.expander("📤 上传新文档", expanded=True):
        uploaded_file = st.file_uploader(
            "选择文件（TXT / PDF）",
            type=["txt", "pdf"],
            key="uploader"
        )

        if uploaded_file:
            with tempfile.NamedTemporaryFile(delete=False, suffix=f".{uploaded_file.name.split('.')[-1]}") as tmp_file:
                tmp_file.write(uploaded_file.getvalue())
                tmp_path = tmp_file.name

            if st.button("📥 添加到知识库", type="primary"):
                with st.spinner("正在处理文档..."):
                    # 同时保存到本地 documents 目录
                    os.makedirs(DOCS_DIR, exist_ok=True)
                    save_path = os.path.join(DOCS_DIR, uploaded_file.name)
                    with open(save_path, "wb") as f:
                        f.write(uploaded_file.getvalue())

                    texts = load_document(tmp_path)
                    chunks = split_text(texts, chunk_size=500, chunk_overlap=50)
                    embedder.add_document(uploaded_file.name, chunks)
                    st.success(f"✅ 已添加 {len(chunks)} 个文本块")
                    st.rerun()

    # ---- 文档列表 ----
    st.divider()
    st.subheader("📋 已有文档")

    docs = embedder.get_all_documents()

    if docs:
        for doc in docs:
            col1, col2 = st.columns([4, 1])
            with col1:
                st.text(f"📄 {doc}")
            with col2:
                if st.button("🗑️", key=f"del_{doc}"):
                    # 同时删除本地文件
                    file_path = os.path.join(DOCS_DIR, doc)
                    if os.path.exists(file_path):
                        os.remove(file_path)
                    embedder.delete_document(doc)
                    st.success(f"已删除：{doc}")
                    st.rerun()

        if st.button("🗑️ 清空全部文档", use_container_width=True):
            # 删除所有本地文件
            for doc in docs:
                file_path = os.path.join(DOCS_DIR, doc)
                if os.path.exists(file_path):
                    os.remove(file_path)
            embedder.reset_collection()
            st.success("✅ 已清空全部文档")
            st.rerun()
    else:
        st.info("📭 暂无文档，请上传")

    # ---- 文档统计 ----
    st.divider()
    st.metric("📊 文档数", len(docs))

# ===== 主区域：问答 =====
st.subheader("💬 基于知识库问答")

docs = embedder.get_all_documents()
if docs:
    question = st.text_input("请输入你的问题：", placeholder="例如：CrewAI 支持哪些流程模式？")

    if question:
        with st.spinner("🔍 检索中..."):
            context_chunks = embedder.query(question, top_k=3)

        if context_chunks:
            # 显示检索到的相关片段
            with st.expander("📖 查看检索到的相关片段", expanded=False):
                for i, chunk in enumerate(context_chunks, 1):
                    st.markdown(f"**片段 {i}：**")
                    st.markdown(f"```\n{chunk}\n```")
                    st.divider()

            with st.spinner("💬 生成回答..."):
                answer = answer_question(question, context_chunks)

            st.success("✅ 回答：")
            st.markdown(answer)
        else:
            st.warning("❌ 未找到相关信息，请尝试其他问题")
else:
    st.info("👈 请先上传文档到知识库")