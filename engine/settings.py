from __future__ import annotations

import os
from pathlib import Path


APP_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INSTANCE_ID = "mindx_agent_workspace"
INSTANCE_ENV_VAR = "GUIDEBOOK_INSTANCE"


def selected_instance_id() -> str:
    return os.getenv(INSTANCE_ENV_VAR, DEFAULT_INSTANCE_ID)
