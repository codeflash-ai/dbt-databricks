import posixpath
from typing import Optional

from dbt.adapters.catalogs import CATALOG_INTEGRATION_MODEL_CONFIG_NAME
from dbt.adapters.contracts.relation import RelationConfig
from dbt.adapters.databricks import constants


def catalog_name(model: RelationConfig) -> Optional[str]:
    """
    The user has not set the catalog, which is common as it's the legacy behavior.
    We need to infer a catalog based on the model config since macros now expect it.
    Luckily, all catalog attribution in the legacy behavior is on the model.
    This means we can take a default catalog and rely on the model overrides to supply the rest.
    """
    # Inline the check and get to reduce function call overhead
    model_config = getattr(model, 'config', None)
    if not model_config or not hasattr(model_config, 'get'):
        return constants.DEFAULT_CATALOG.name

    value = model_config.get(CATALOG_INTEGRATION_MODEL_CONFIG_NAME)
    # case_sensitive defaults to False, so we apply .casefold() if value is not None
    if value:
        return value.casefold()
    return constants.DEFAULT_CATALOG.name


def file_format(model: RelationConfig) -> Optional[str]:
    return _get(model, "file_format")


def location_path(model: RelationConfig) -> Optional[str]:
    if not model.config:
        return None

    if model.config.get("include_full_name_in_path"):
        return posixpath.join(model.database, model.schema, model.identifier)
    return model.identifier


def location_root(model: RelationConfig) -> Optional[str]:
    return _get(model, "location_root", case_sensitive=True)


def table_format(model: RelationConfig) -> Optional[str]:
    return _get(model, "table_format")


def _get(
    model: RelationConfig, setting: str, case_sensitive: Optional[bool] = False
) -> Optional[str]:
    # dbt-core can sometimes pass in non-model configs that don't have "get" defined
    if not model.config or not hasattr(model.config, "get"):
        return None

    if value := model.config.get(setting):
        return value if case_sensitive else value.casefold()

    return None
