@echo off
title Sistema de Limpeza de Dados
color 0A

cd /d %~dp0

echo ==========================================
echo        SISTEMA DE LIMPEZA DE DADOS
echo ==========================================
echo.

set /p arquivo=Digite o nome do arquivo (ex: audiencia.csv): 

if "%arquivo%"=="" (
    echo ERRO: Nenhum arquivo digitado!
    pause
    exit
)

if not exist dados\%arquivo% (
    echo ERRO: Arquivo nao encontrado!
    pause
    exit
)

echo.
echo Executando pipeline...
echo.

python scripts\pipeline.py %arquivo%

echo.
echo Verificando arquivos na pasta dados...
dir dados

echo.

echo.
echo ================================
echo   PROCESSO FINALIZADO
echo ================================

pause