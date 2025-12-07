@echo off
echo ========================================
echo  PROJET: Comparaison Algorithmes de Tri
echo ========================================
echo.

echo [1/3] Execution des tests...
python run_tests.py
if %errorlevel% neq 0 (
    echo.
    echo ERREUR: Les tests ont echoue
    pause
    exit /b 1
)

echo.
echo [2/3] Generation des graphiques...
python plot_results.py
if %errorlevel% neq 0 (
    echo.
    echo ERREUR: Generation des graphiques a echoue
    pause
    exit /b 1
)

echo.
echo [3/3] Ouverture du dossier de resultats...
start plots

echo.
echo ========================================
echo  TERMINE! Consultez le dossier 'plots'
echo ========================================
pause
