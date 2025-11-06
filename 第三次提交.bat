@echo off
chcp 65001 >nul
cls
echo ========================================
echo 第三次Git提交 - 完整功能
echo ========================================
echo.
echo 这次提交包含：
echo - BERT分类器
echo - 完整的可视化功能
echo - 完整的主程序
echo - 所有文档和工具
echo.
pause

cd /d "%~dp0"

echo.
echo [1/6] 添加BERT模型和可视化...
git add model_bert.py
git add visualization.py

echo.
echo [2/6] 添加完整主程序...
git add main.py

echo.
echo [3/6] 添加完整依赖...
git add requirements.txt

echo.
echo [4/6] 添加完整文档...
git add README.md
git add 快速开始.md
git add 使用说明.txt

echo.
echo [5/6] 添加工具脚本...
git add run.bat
git add create_sample_data.py

echo.
echo [6/6] 提交到本地仓库...
git commit -m "Add BERT model, visualization and complete documentation"

echo.
echo ========================================
echo 第三次提交完成！
echo ========================================
echo.
echo 推送到GitHub：
echo    git push
echo.
echo 项目现在包含所有功能！
echo.
pause

