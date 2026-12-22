@echo off
setlocal
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0install_res_command.ps1"
if errorlevel 1 (
    echo Nie udalo sie zaktualizowac PATH.
    pause
    exit /b 1
)
echo Zamknij wszystkie okna terminala i otworz nowe, aby wpisywac: res
pause
