"""Публичный API core-пакета для навыков S.T."""
from .core import (  # noqa: F401
    EXIT_CONTRACT,
    EXIT_DATA,
    EXIT_OK,
    EXIT_RUNTIME,
    NetworkBlocked,
    SkillError,
    SkillRunner,
    block_network,
    emit,
    envelope,
    load_manifest,
    main,
    unblock_network,
    validate,
)

__version__ = "1.0.0"
__all__ = [
    "EXIT_OK", "EXIT_DATA", "EXIT_RUNTIME", "EXIT_CONTRACT",
    "SkillError", "NetworkBlocked", "SkillRunner",
    "envelope", "emit", "validate", "load_manifest",
    "block_network", "unblock_network", "main",
]
