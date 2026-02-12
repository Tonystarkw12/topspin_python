@echo off
REM Test script using TopSpin's built-in Python environment
REM This bypasses network issues by using the Python installation that comes with TopSpin

echo ========================================
echo Testing TopSpin API Wrapper
echo ========================================
echo.

echo [Test 1] Using TopSpin's built-in Python...
echo Python location: D:\topspin\python\python.exe
echo.

echo [Test 2] Testing TopSpin API import...
D:\topspin\python\python.exe -c "from bruker.api.topspin import Topspin; print('  OK - TopSpin API imported successfully')"

echo.
echo [Test 3] Testing TopSpin initialization...
D:\topspin\python\python.exe -c "from bruker.api.topspin import Topspin; t = Topspin(); print(f'  OK - Version: {t.getVersion()}')"

echo.
echo [Test 4] Testing topspin_api.py module...
D:\topspin\python\python.exe topspin_api.py

echo.
echo ========================================
echo Testing Complete!
echo ========================================
