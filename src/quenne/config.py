"""Configuration loading for QUENNE."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field


class RuntimeCfg(BaseModel):
    log_level: str = "INFO"
    seed: int = 42
    device: str = "cpu"


class ModelCfg(BaseModel):
    name: str = "quenne-cortex-0"
    world_model: bool = True
    horizon: int = 16
    temperature: float = 0.1


class SafetyCfg(BaseModel):
    profile: str = "sim_default"
    override: bool = True
    max_force_n: float = Field(40.0, ge=0)
    max_speed_mps: float = Field(0.5, ge=0)
    human_proximity_m: float = Field(0.8, ge=0)


class Config(BaseModel):
    runtime: RuntimeCfg = RuntimeCfg()
    model: ModelCfg = ModelCfg()
    safety: SafetyCfg = SafetyCfg()


def load_config(path: str | Path | None = None) -> Config:
    """Load QUENNE config from YAML or return defaults."""
    if path is None:
        path = Path("configs/default.yaml")
    p = Path(path)
    if not p.exists():
        return Config()
    raw: dict[str, Any] = yaml.safe_load(p.read_text()) or {}
    return Config(**raw)
