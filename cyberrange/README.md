# KBTU Cyber Range - backend (NB-01)

Python 3.12+ (по ADR-002 - 3.12).

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    python -m pytest
    uvicorn backend.api.main:app --reload

OpenAPI: http://127.0.0.1:8000/docs

Сохранить черновик контракта в файл:

    python -c "import json; from backend.api.main import app; json.dump(app.openapi(), open('docs/api/openapi.json','w'), indent=2)"

## Согласовать с командой
- HTTP-коды ошибок в backend/api/errors.py
- Типы id (сейчас int) - с Темирланом
- Вызовы оркестратора (раздел 14.2 ТЗ) - с Акедилом
