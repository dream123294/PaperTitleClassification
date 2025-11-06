@echo off
chcp 65001 >nul
cls
echo ========================================
echo 第二次Git提交 - Word2Vec模型
echo ========================================
echo.
echo 这次提交包含：
echo - Word2Vec + SVM分类器
echo - 主程序框架
echo - 更新文档
echo.
pause

cd /d "%~dp0"

echo.
echo [1/5] 添加Word2Vec模型...
git add model_word2vec_svm.py

echo.
echo [2/5] 创建主程序(部分功能)...
echo import config > main_v1.py
echo from model_naive_bayes import NaiveBayesClassifier >> main_v1.py
echo from model_word2vec_svm import Word2VecSVMClassifier >> main_v1.py
echo from data_loader import load_data, prepare_data >> main_v1.py
echo. >> main_v1.py
echo print("Paper Title Classification") >> main_v1.py
echo train_df, test_df = load_data() >> main_v1.py
echo # More features coming soon... >> main_v1.py

git add main_v1.py

echo.
echo [3/5] 更新requirements...
echo numpy^>=1.21.0 > requirements_v2.txt
echo pandas^>=1.3.0 >> requirements_v2.txt
echo scikit-learn^>=1.0.0 >> requirements_v2.txt
echo matplotlib^>=3.4.0 >> requirements_v2.txt
echo gensim^>=4.1.0 >> requirements_v2.txt

git add requirements_v2.txt

echo.
echo [4/5] 更新README...
echo # Paper Title Classification > README_v2.md
echo. >> README_v2.md
echo Project for classifying correct/incorrect paper titles from CiteSeer. >> README_v2.md
echo. >> README_v2.md
echo ## Implemented Models >> README_v2.md
echo - Naive Bayes with TF-IDF >> README_v2.md
echo - Word2Vec + SVM >> README_v2.md
echo. >> README_v2.md
echo ## Setup >> README_v2.md
echo pip install -r requirements_v2.txt >> README_v2.md
echo. >> README_v2.md
echo ## Usage >> README_v2.md
echo python main_v1.py >> README_v2.md

git add README_v2.md

echo.
echo [5/5] 提交到本地仓库...
git commit -m "Add Word2Vec + SVM classifier implementation"

echo.
echo ========================================
echo 第二次提交完成！
echo ========================================
echo.
echo 推送到GitHub：
echo    git push
echo.
pause

