@echo off
chcp 65001 >nul
cls
echo ========================================
echo PaperTitleClassification
echo GitHub 提交向导
echo ========================================
echo.
echo 欢迎！这个脚本会引导你完成 GitHub 提交。
echo.
pause

REM 检查 Git
echo.
echo [步骤 1/5] 检查 Git 安装...
git --version >nul 2>&1

if %errorlevel% neq 0 (
    echo.
    echo ✗ 未检测到 Git
    echo.
    echo 请先安装 Git！
    echo.
    echo 现在为您打开安装指南...
    timeout /t 2 >nul
    notepad "安装Git指南.txt"
    echo.
    echo 安装完成后，请重新运行此脚本。
    pause
    exit /b 1
)

echo ✓ Git 已安装
git --version

REM 检查 Git 配置
echo.
echo [步骤 2/5] 检查 Git 配置...
git config --global user.name >nul 2>&1
if %errorlevel% neq 0 (
    echo.
    echo ✗ Git 用户信息未配置
    echo.
    echo 正在启动配置向导...
    timeout /t 2 >nul
    call "快速配置Git.bat"
) else (
    echo ✓ Git 已配置
    echo   用户名：
    git config --global user.name
    echo   邮箱：
    git config --global user.email
)

echo.
echo [步骤 3/5] 准备开始提交
echo.
echo 请确保你已经：
echo   ✓ 在 GitHub 创建了仓库
echo   ✓ 获取了 Personal Access Token
echo.
echo 如果还没有，请：
echo   1. 访问 https://github.com/new 创建仓库
echo   2. 仓库名：PaperTitleClassification
echo   3. 查看 "Git配置详细教程.md" 了解如何创建 Token
echo.

choice /C YN /M "准备好了吗"
if errorlevel 2 (
    echo.
    echo 没关系，准备好后再来！
    echo.
    echo 查看详细教程：
    notepad "Git配置详细教程.md"
    pause
    exit /b 0
)

echo.
echo [步骤 4/5] 开始第一次提交
echo.
pause

call "第一次提交.bat"

echo.
echo [步骤 5/5] 连接 GitHub 并推送
echo.
pause

call "连接GitHub仓库.bat"

echo.
echo ========================================
echo 引导完成！
echo ========================================
echo.
echo 现在请在命令行中运行：
echo.
echo   cd C:\Users\dream\Desktop\PaperTitleClassification
echo   git push -u origin main
echo.
echo 输入你的 GitHub 用户名和 Token 即可！
echo.
pause

