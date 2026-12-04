@echo off
chcp 65001 > nul
set PYTHONIOENCODING=utf-8
set PYTHONUTF8=1

rem Find the DSH runtime python, fall back to system python
set "PY=%~dp0..\..\..\dsh-runtimes\dsh-next-primary-runtime\dependencies\python\python.exe"
if not exist "%PY%" (
  for /d %%D in ("%USERPROFILE%\.dsh\dsh-runtimes\*") do (
    if exist "%%D\dependencies\python\python.exe" set "PY=%%D\dependencies\python\python.exe"
  )
)
if not exist "%PY%" set "PY=python"

echo Using python: %PY%
"%PY%" "%~dp0install.py" %*
if errorlevel 1 (
  echo.
  echo Install FAILED. See messages above.
  exit /b 1
)
echo.
echo Done. Restart DSH or open a new session to pick up the skill.
