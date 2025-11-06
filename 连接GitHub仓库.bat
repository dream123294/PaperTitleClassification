@echo off
chcp 65001 >nul
cls
echo ========================================
echo 连接到 GitHub 仓库
echo ========================================
echo.
echo 你的 GitHub 仓库地址是：
echo https://github.com/dream123294/PaperTitleClassification.git
echo.
echo 现在将连接到这个仓库...
echo.
pause

cd /d "%~dp0"

echo.
echo 正在添加远程仓库...
git remote add origin https://github.com/dream123294/PaperTitleClassification.git

if %errorlevel% equ 0 (
    echo.
    echo ✓ 成功连接到 GitHub 仓库！
    echo.
    echo 验证连接：
    git remote -v
) else (
    echo.
    echo ✗ 连接失败（可能已经连接过了）
    echo.
    echo 当前远程仓库：
    git remote -v
)

echo.
echo ========================================
echo 下一步
echo ========================================
echo.
echo 运行以下命令推送代码到 GitHub：
echo.
echo     git push -u origin main
echo.
echo 首次推送需要输入：
echo   Username: dream123294
echo   Password: [你的GitHub Token]
echo.
echo （密码是 Token，不是 GitHub 密码！）
echo.
pause

