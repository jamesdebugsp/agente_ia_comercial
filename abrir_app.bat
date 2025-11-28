@echo off
REM Vai para a pasta do projeto
cd /d "%~dp0"

REM Ativa o ambiente virtual
call venv\Scripts\activate

REM Roda o Streamlit
python -m streamlit run app.py

REM Mantém o CMD aberto após fechar
pause
