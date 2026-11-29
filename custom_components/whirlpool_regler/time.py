"""Night buffer window of the Whirlpool-Regler."""

from __future__ import annotations

from datetime import time

from homeassistant.components.time import TimeEntity
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddConfigEntryEntitiesCallback

from . import WhirlpoolConfigEntry
from .entity import RegelEntity


async def async_setup_entry(
    hass: HomeAssistant,
    entry: WhirlpoolConfigEntry,
    async_add_entities: AddConfigEntryEntitiesCallback,
) -> None:
    runtime = entry.runtime_data
    async_add_entities(
        [
            WindowTime(runtime, "nachtpuffer_beginn", "night_start"),
            WindowTime(runtime, "nachtpuffer_ende", "night_end"),
        ]
    )


class WindowTime(RegelEntity, TimeEntity):
    """Start or end of the night buffer window (local time)."""

    def __init__(self, runtime, key: str, setting: str) -> None:
        super().__init__(runtime, key)
        self._setting = setting

    @property
    def native_value(self) -> time:
        minutes = int(getattr(self.runtime.regler.settings, self._setting)) % 1440
        return time(minutes // 60, minutes % 60)

    async def async_set_value(self, value: time) -> None:
        await self.runtime.async_set_setting(
            self._setting, value.hour * 60 + value.minute
        )
