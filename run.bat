@echo off
chcp 65001 >nul
cls
echo ========================================
echo Paper Title Classification
echo ========================================
echo.

REM Check data directory
if not exist "data\positive_train.txt" (
    echo [Warning] Data files not found in data/ directory
    echo.
    echo Please put data files in data/ directory:
    echo   - data\positive_train.txt
    echo   - data\negative_train.txt
    echo   - data\test.txt
    echo.
    pause
    exit /b 1
)

echo.
echo Select model to run:
echo   1. All models (recommended)
echo   2. Naive Bayes only
echo   3. Word2Vec + SVM only
echo   4. BERT + SVM only
echo   5. BERT Fine-tuning
echo.

choice /C 12345 /M "Enter option"

if errorlevel 5 goto bert_ft
if errorlevel 4 goto bert
if errorlevel 3 goto w2v
if errorlevel 2 goto nb
if errorlevel 1 goto all

:all
echo.
echo Running all models...
python main.py
goto end

:nb
echo.
echo Running Naive Bayes...
python main.py --model nb
goto end

:w2v
echo.
echo Running Word2Vec + SVM...
python main.py --model w2v
goto end

:bert
echo.
echo Running BERT + SVM...
python main.py --model bert
goto end

:bert_ft
echo.
echo Running BERT Fine-tuning...
python main.py --model bert --bert-finetune
goto end

:end
echo.
echo ========================================
echo Completed
echo ========================================
echo.
echo Results saved in:
echo   - Models: models\
echo   - Metrics: results\
echo   - Plots: plots\
echo.
pause

