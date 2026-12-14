from typing import Any

from dify_plugin import ToolProvider


class NoHumansProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # The plugin's tools are read-only and keyless; there is nothing to validate.
        return
