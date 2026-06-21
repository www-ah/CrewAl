@echo off
echo 🎯 正在启动多智能体辩论系统...
echo.

REM 激活虚拟环境（如果你用了虚拟环境，请取消下面一行的注释，并修改路径）
REM call venv\Scripts\activate

REM 启动 Streamlit 应用，并自动打开浏览器
start "" http://localhost:8501
streamlit run app.py --server.headless true

pause