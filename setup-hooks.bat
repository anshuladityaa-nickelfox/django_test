@echo off
REM Setup git hooks for this project
REM Run this after cloning the repository

echo Setting up git hooks...
git config core.hooksPath .githooks

if %ERRORLEVEL% EQU 0 (
    echo ✅ Git hooks configured successfully!
    echo Hooks are now active in .githooks/
) else (
    echo ❌ Failed to configure git hooks
    exit /b 1
)
