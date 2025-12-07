@echo off
setlocal
cd /d %~dp0
python run_tests_np.py
if %errorlevel% neq 0 goto :eof
python plot_results_np.py
endlocal
