@echo off
chcp 65001 >nul
cls
echo ========================================
echo Git 安装检查工具
echo ========================================
echo.

echo 正在检查 Git 是否已安装...
echo.

git --version >nul 2>&1

if %errorlevel% equ 0 (
    echo ✓ Git 已安装！
    echo.
    echo 版本信息：
    git --version
    echo.
    echo ========================================
    echo 下一步操作
    echo ========================================
    echo.
    echo 1. 双击 "快速配置Git.bat" 配置用户信息
    echo 2. 双击 "第一次提交.bat" 开始第一次提交
    echo.
) else (
    echo ✗ Git 未安装或未正确配置
    echo.
    echo ========================================
    echo 需要安装 Git
    echo ========================================
    echo.
    echo 请按照以下步骤安装：
    echo.
    echo 1. 打开浏览器，访问：
    echo    https://git-scm.com/download/win
    echo.
    echo 2. 下载并安装 Git
    echo.
    echo 3. 安装时使用默认设置即可
    echo.
    echo 4. 安装完成后，关闭此窗口，重新运行本脚本验证
    echo.
    echo ----------------------------------------
    echo.
    echo 详细安装步骤请查看：
    echo "安装Git指南.txt"
    echo.
    echo ----------------------------------------
    echo.
    echo 正在打开安装指南...
    timeout /t 2 >nul
    notepad "安装Git指南.txt"
)

echo.
pause

