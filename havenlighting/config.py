"""Configuration constants for Haven Lighting API."""

from typing import Final

# API Configuration
API_TIMEOUT: Final[int] = 30

# Light States
LIGHT_STATE: Final[dict] = {
    "OFF": 1,
    "ON": 2,
    # Seen live (2026-12-03): ~2s after /Commands/On, once the controller
    # confirms, lightingStatusId moves from 2 to 3 (API `status` still "ON").
    "ON_CONFIRMED": 3,
}

# Every lightingStatusId that means the light is on.
LIGHT_ON_STATES: Final[frozenset] = frozenset({LIGHT_STATE["ON"], LIGHT_STATE["ON_CONFIRMED"]})

# Default Light Parameters (brightness is 0-10 on Haven's scale)
LIGHT_PARAMS: Final[dict] = {
    "BRIGHTNESS": 10,
    "COLOR": 63,
    "PATTERN_SPEED": 63
}

# API Configuration
API_BASE: Final[str] = "https://stg-api.havenlighting.com/api"
APP_SOURCE: Final[str] = "REACT_NATIVE"
APP_VERSION: Final[str] = "1.6" 