@echo off
chcp 65001 >nul
cls
echo ========================================
echo 第一次Git提交 - 基础框架
echo ========================================
echo.
echo 这次提交包含：
echo - 项目基础配置
echo - 数据加载模块
echo - 朴素贝叶斯分类器
echo - 基础文档
echo.
pause

cd /d "%~dp0"

echo.
echo [1/6] 初始化Git仓库...
git init

echo.
echo [2/6] 添加基础文件...
git add config.py
git add data_loader.py
git add model_naive_bayes.py
git add .gitignore
git add data/

echo.
echo [3/6] 创建第一版README...
echo # Paper Title Classification > README_v1.md
echo. >> README_v1.md
echo Project for classifying correct/incorrect paper titles. >> README_v1.md
echo. >> README_v1.md
echo ## Current Features >> README_v1.md
echo - Naive Bayes classifier >> README_v1.md
echo - Basic data loading >> README_v1.md
echo. >> README_v1.md
echo ## Setup >> README_v1.md
echo pip install numpy pandas scikit-learn >> README_v1.md

git add README_v1.md

echo.
echo [4/6] 创建简化的requirements...
echo numpy^>=1.21.0 > requirements_v1.txt
echo pandas^>=1.3.0 >> requirements_v1.txt
echo scikit-learn^>=1.0.0 >> requirements_v1.txt
echo matplotlib^>=3.4.0 >> requirements_v1.txt

git add requirements_v1.txt

echo.
echo [5/6] 提交到本地仓库...
git commit -m "Initial commit: project setup and naive bayes classifier"

echo.
echo [6/6] 设置主分支...
git branch -M main

echo.
echo ========================================
echo 第一次提交完成！
echo ========================================
echo.
echo 下一步：
echo 1. 在GitHub创建新仓库
echo 2. 复制仓库地址
echo 3. 运行以下命令：
echo    git remote add origin [你的仓库地址]
echo    git push -u origin main
echo.
pause

