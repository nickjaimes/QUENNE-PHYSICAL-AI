"""QUENNE runtime."""

from __future__ import annotations

import logging

from quenne.config import load_config

log = logging.getLogger("quenne.runtime")


class Runtime:
    def __init__(self) -> None:
        self.config = load_config()

    def start(self) -> None:
        logging.basicConfig(level=self.config.runtime.log_level)
        log.info("QUENNE runtime started (model=%s)", self.config.model.name)
