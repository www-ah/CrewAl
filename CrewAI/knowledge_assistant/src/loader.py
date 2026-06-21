import os
from pypdf import PdfReader
from langchain_community.document_loaders import TextLoader


def load_document(file_path: str):
    """
    根据文件扩展名加载文档内容
    支持 .txt 和 .pdf 格式
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.txt':
        loader = TextLoader(file_path, encoding='utf-8')
        documents = loader.load()
        return [doc.page_content for doc in documents]

    elif ext == '.pdf':
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() or ""
        return [text]

    else:
        raise ValueError(f"不支持的文件格式: {ext}")