# AGENTS.md

This guide helps agentic coding assistants work effectively with this codebase.

## Project Overview

TradingAgents-CN is a multi-agent stock analysis platform with a hybrid architecture:
- **Backend (Open Source)**: Python 3.10+ with FastAPI, MongoDB, Redis, LangGraph
- **Frontend (Proprietary)**: Vue 3 + TypeScript + Vite + Element Plus
- **Core Library (Open Source)**: `tradingagents/` - multi-agent analysis engine
- **License**: Apache 2.0 for core, requires commercial license for `app/` and `frontend/`

## Build, Test, and Lint Commands

### Backend (Python)
```bash
python -m app              # Run backend server
pytest                      # Run all tests
pytest tests/path/test.py::test_func  # Run single test
pytest -k "test_pattern"   # Run tests matching pattern
pytest -m integration       # Run integration tests (skipped by default)
pytest -v -s               # Verbose output
pip install -e .            # Install dependencies
```

### Frontend (TypeScript/Vue)
```bash
cd frontend
npm run dev                # Development server
npm run build              # Production build
npm run preview            # Preview build
npm run lint               # Lint and fix
npm run format             # Format with Prettier
npm run type-check         # TypeScript type check
```

## Python Code Style

**Naming**: `snake_case` for functions/variables, `PascalCase` for classes, `UPPER_SNAKE_CASE` for constants

**Imports**: Standard library → Third-party → Local (blank lines between groups)
```python
import os
from datetime import datetime
from fastapi import APIRouter
from app.services.service import get_service
```

**Type Hints**: Always use type hints in function signatures
```python
def get_stock_data(symbol: str, start: str, end: str) -> Optional[pd.DataFrame]:
    """Get stock data for given symbol and date range."""
```

**Docstrings**: Google-style with Chinese/English
```python
def _get_company_name(ticker: str, market_info: dict) -> str:
    """
    根据股票代码获取公司名称

    Args:
        ticker: 股票代码
        market_info: 市场信息字典

    Returns:
        str: 公司名称
    """
```

**Logging**: Use unified logging with emoji markers
```python
from tradingagents.utils.logging_init import get_logger
logger = get_logger('module_name')

logger.debug(f"📊 [模块] 调试信息: {data}")
logger.info(f"✅ [模块] 成功信息: {result}")
logger.warning(f"⚠️ [模块] 警告信息: {warning}")
logger.error(f"❌ [模块] 错误信息: {error}")
```

**Error Handling**: Try-except with specific exceptions and logging

## TypeScript/Vue Code Style

**Naming**: `camelCase` for variables/functions, `PascalCase` for classes/interfaces/components, `UPPER_SNAKE_CASE` for constants

**Imports**: External → Vue libraries → Local
```typescript
import axios from 'axios'
import { ref } from 'vue'
import { useAuthStore } from '@/stores/auth'
import { authApi } from '@/api/auth'
```

**Vue Component**: Composition API with script setup
```vue
<template>...</template>
<script setup lang="ts">
import { ref, onMounted } from 'vue'
const data = ref<Type | null>(null)
onMounted(() => { /* init */ })
</script>
<style scoped lang="scss">/* styles */</style>
```

**Path Aliases**: `@/`→src, `@components/`, `@views/`, `@stores/`, `@utils/`, `@types/`, `@api/`

**Formatting**: Single quotes, no semicolons, 2 spaces indent, 100 char line width

## Testing

**Python Tests**: Files in `tests/**/*.py`, naming `test_<functionality>_expected_behavior`
- Use `unittest.mock` for mocking
- Integration tests marked `@pytest.mark.integration` (skipped by default)
- Run: `pytest tests/path/to/test.py::test_function_name`

## Important Notes

1. **Mixed License**: `tradingagents/` is Apache 2.0, `app/` and `frontend/` require commercial license
2. **Chinese Localization**: Comments and logs use Chinese extensively
3. **No Python Linter**: Black/Ruff/Mypy not configured - follow existing patterns
4. **Async/Await**: Backend uses async/await with FastAPI
5. **Multi-Market**: Supports A-shares, Hong Kong stocks, US stocks
