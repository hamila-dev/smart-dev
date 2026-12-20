````markdown
```mermaid
erDiagram
    SETTING ||--|| VALUE
    VALUE {
        string key
        string value
        bool is_secret
    }
```
````

# Module: Pydantic Settings (`src/<package>/config.py`)

## Purpose

Reads all configuration from environment variables (`.env` in development) using `pydantic-settings`. Provides a single `get_settings()` function with `lru_cache` so the settings object is instantiated only once per process.

## Responsibilities

- **Environment configuration**: All settings are read from `.env` file (never hard-coded).
- **Typed settings**: Pydantic enforces types and defaults; warnings become errors via `ty`.
- **Secure secrets**: API keys and passwords are `SecretStr` type, never appear in logs by default.
- **Development vs production**: `.env.example` provides the template; `.env` is git-ignored and filled in by the developer.

## Key Files

| File | Role |
|---|---|
| `src/config.py` | Settings class + `get_settings()` cached singleton |

## Public API (signatures, not bodies)

```python
from src.config import get_settings

settings = get_settings()  # Returns Settings, cached via lru_cache

# Access individual settings:
settings.app_name       # str
settings.environment    # Literal["dev", "test", "prod"]
settings.log_level      # str (e.g. "INFO")
settings.log_json       # bool
settings.database_url   # str (when database=True)
settings.llm_base_url   # str (when llm_app=True)
settings.llm_api_key    # SecretStr (when llm_app=True)
settings.llm_model      # str (when llm_app=True)
settings.llm_timeout_s  # float (when llm_app=True)
```

## Configuration Files

| File | Description |
|---|---|
| `.env.example.jinja` | Template with all possible env vars (conditional on `database`, `llm_app`, `mcp_server`) |
| `.env` | Developer-filled file (git-ignored). Copy from `.env.example` and add real keys. |
| `.copier-answers.yml` | Copier's own answers (don't edit by hand); recorded at first copy. |

## How It Works Inside

1. **Class definition**: `Settings(BaseSettings)` from `pydantic_settings` with `model_config = SettingsConfigDict(env_file=".env", extra="ignore")`.
2. **`extra="ignore"`**: Any extra environment variables are silently ignored — safe to add new vars without breaking existing deployments.
3. **`get_settings()`**: decorated with `@lru_cache`, returns the same `Settings` instance for the entire process lifetime.
4. **Usage in other modules**: `main.py` calls `get_settings()` once at startup; `config.py` is otherwise a pure data class.

## Dependencies

- **Uses**: `pydantic-settings`, `pydantic` (for `SecretStr` when `llm_app=true`)
- **Used by**: `main.py`, `logging.py` (passes `level` and `json` from settings), every other module that needs configuration

## Gotchas

- **Never commit `.env`** — it contains real keys (API keys, DB passwords). It's git-ignored.
- **`get_settings()` is cached**: If you need to re-read `.env` (e.g., after updating it), restart the process or manually clear the cache: `get_settings.cache_clear()`.
- **`LLM_API_KEY` is `SecretStr`**: When `llm_app=true`, the settings class wraps the API key in `SecretStr` for security. It won't appear in JSON logs or trace data unless you explicitly log it.
- **`env_file=".env"`**: The `.env` file is read relative to the CWD. In production (Docker), the `.env` is mounted into the container.
```