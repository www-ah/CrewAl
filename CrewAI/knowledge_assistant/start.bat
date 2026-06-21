@echo off
chcp 65001 >nul
title 知识库问答助手
color 0A

echo ╔═══════════════════════════════════════╗
echo ║   📚 知识库问答助手  v1.0            ║
echo ║   正在启动... 请稍候                 ║
echo ╚═══════════════════════════════════════╝
echo.

REM 设置环境变量，阻止 Streamlit 自动打开浏览器
set BROWSER=none

REM 后台启动 Streamlit，把输出扔到 NUL 避免刷屏
start /b streamlit run app.py --server.headless true --browser.gatherUsageStats false

REM 等待 3 秒让服务完全启动
timeout /t 3 /nobreak >nul

REM 使用默认浏览器打开（只开一次）
start http://localhost:8501

echo.
echo ✅ 系统已启动！
echo 📌 浏览器应自动打开 http://localhost:8501
echo.
echo ℹ️  关闭此窗口不会停止后台服务
echo ℹ️  如需停止，请在任务管理器中结束 Python 进程
echo.
pause