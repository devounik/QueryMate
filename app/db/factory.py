from app.db.base import DatabaseAdapter

_ADAPTERS: dict[str, type[DatabaseAdapter]] = {}


def register(name: str):
    def wrap(cls: type[DatabaseAdapter]):
        _ADAPTERS[name] = cls
        return cls

    return wrap


def create_database(kind: str, params: dict) -> DatabaseAdapter:
    if kind not in _ADAPTERS:
        raise ValueError(f"Unsupported database: {kind}")
    cls = _ADAPTERS[kind]
    return cls(cls.config_model.model_validate(params))