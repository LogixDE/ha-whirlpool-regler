"""Switches of the Whirlpool-Regler."""

from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.const import EntityCategory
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
            HysteresisSwitch(runtime),
            HeaterPvReleaseSwitch(runtime),
            NightBufferSwitch(runtime),
        ]
    )


class HysteresisSwitch(RegelEntity, SwitchEntity):
    _attr_entity_category = EntityCategory.CONFIG

    def __init__(self, runtime) -> None:
        super().__init__(runtime, "hysterese_aktiv")

    @property
    def is_on(self) -> bool:
        return self.runtime.regler.settings.hysteresis_enabled

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.runtime.async_set_setting("hysteresis_enabled", True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.runtime.async_set_setting("hysteresis_enabled", False)


class HeaterPvReleaseSwitch(RegelEntity, SwitchEntity):
    """Allows the heater in every profile while on.

    Meant for a PV automation that switches it on as long as the energy
    balance stays positive. Not persisted across restarts on purpose: after a
    restart the automation decides again.
    """

    def __init__(self, runtime) -> None:
        super().__init__(runtime, "heizstab_pv_freigabe")

    @property
    def is_on(self) -> bool:
        return self.runtime.regler.settings.heater_pv_release

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.runtime.async_set_setting("heater_pv_release", True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.runtime.async_set_setting("heater_pv_release", False)


class NightBufferSwitch(RegelEntity, SwitchEntity):
    """Raises the eco target inside the cheap night window (persisted)."""

    def __init__(self, runtime) -> None:
        super().__init__(runtime, "nachtpuffer")

    @property
    def is_on(self) -> bool:
        return self.runtime.regler.settings.night_buffer_enabled

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.runtime.async_set_setting("night_buffer_enabled", True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.runtime.async_set_setting("night_buffer_enabled", False)
