"""Read the public game catalog from the same checkout as the guides."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(sys.argv[1]) / "apps/server/src"))
from streamarr.integrations.launchers.catalog import LAUNCHERS
from streamarr.modules.gaming.services.game_platforms import (
    STANDALONE_PROFILES,
    SUPPORTED_PLATFORMS,
    platform_label,
)

print(
    json.dumps(
        {
            "launchers": {entry.key: entry.title for entry in LAUNCHERS},
            "platforms": {
                key: {
                    "name": platform_label(key),
                    "standalone": key in STANDALONE_PROFILES,
                }
                for key in sorted(SUPPORTED_PLATFORMS)
            },
        }
    )
)
