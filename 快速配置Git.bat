@echo off
chcp 65001 >nul
cls
echo ========================================
echo Git 快速配置工具
echo ========================================
echo.
echo 这个脚本将帮助你配置 Git 用户信息
echo.
pause

echo.
echo [步骤 1/3] 配置用户名
echo.
set /p USERNAME="请输入你的名字（例如：Zhang San）: "

git config --global user.name "%USERNAME%"
echo ✓ 用户名设置为: %USERNAME%

echo.
echo [步骤 2/3] 配置邮箱
echo.
set /p USEREMAIL="请输入你的邮箱（建议使用GitHub注册邮箱）: "

git config --global user.email "%USEREMAIL%"
echo ✓ 邮箱设置为: %USEREMAIL%

echo.
echo [步骤 3/3] 配置完成！
echo.
echo 当前 Git 配置：
git config --global --list | findstr user

echo.
echo ========================================
echo 配置成功！
echo ========================================
echo.
echo 你现在可以：
echo 1. 双击 "第一次提交.bat" 开始第一次提交
echo 2. 查看 "Git配置详细教程.md" 了解更多
echo.
pause

