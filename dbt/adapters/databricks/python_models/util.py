from importlib.metadata import version

_cached_result: bool | None = None


def is_pydantic_v1() -> bool:
    """Check if the installed version of pydantic is v1."""
    global _cached_result
    if _cached_result is not None:
        return _cached_result
    try:
        pydantic_version = version("pydantic")
        major = int(pydantic_version.split(".")[0])
        _cached_result = major < 2
        return _cached_result
    except Exception:
        # If we can't determine the version, assume v1 for compatibility
        # See: https://github.com/databricks/dbt-databricks/pull/976#issuecomment-2748680090
        _cached_result = True
        return _cached_result


PYDANTIC_IS_V1 = is_pydantic_v1()
