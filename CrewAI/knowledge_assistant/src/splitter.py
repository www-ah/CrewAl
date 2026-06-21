from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_text(texts: list, chunk_size: int = 500, chunk_overlap: int = 50):
    """
    将长文本切分成小块，便于向量化
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", "。", "！", "？", "，", " ", ""]
    )

    chunks = []
    for text in texts:
        chunks.extend(splitter.split_text(text))

    return chunks