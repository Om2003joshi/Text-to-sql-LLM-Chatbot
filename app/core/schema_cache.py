from typing import Dict, Optional

# -------------------------
# GLOBAL STATE (MVP CACHE)
# -------------------------
SCHEMA_CACHE: Dict[str, list] = {}
ACTIVE_TABLE: Optional[str] = None


# -------------------------
# ACTIVE TABLE
# -------------------------
def set_active_table(table_name: str):
    global ACTIVE_TABLE
    ACTIVE_TABLE = table_name


def get_active_table():
    return ACTIVE_TABLE


# -------------------------
# SCHEMA CACHE
# -------------------------
def set_schema(table_name: str, schema: list):
    """
    Store schema for a specific table
    """
    SCHEMA_CACHE[table_name] = schema


def get_schema(table_name: str):
    """
    Get schema for a specific table
    """
    return SCHEMA_CACHE.get(table_name)


def get_active_schema():
    """
    Get schema of active table
    """
    if not ACTIVE_TABLE:
        return None
    return SCHEMA_CACHE.get(ACTIVE_TABLE)


def clear_cache():
    """
    Clear everything (optional debug use)
    """
    SCHEMA_CACHE.clear()