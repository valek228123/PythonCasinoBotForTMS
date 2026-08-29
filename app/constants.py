import enum

from .callbacks.game import (
    basket_callback,
    bowling_callback,
    darts_callback,
    dice_callback,
    football_callback,
    slot_machine_callback,
)

EMOJI_MAP = {
    bowling_callback: "🎳",
    darts_callback: "🎯",
    football_callback: "⚽️",
    basket_callback: "🏀",
    slot_machine_callback: "🎰",
    dice_callback: "🎲"
}
class Slots(enum.Enum):
    SLOT_MACHINE = "slot_machine"
    CUBES = "cubes"
    DARTS = "darts"
    FOOTBALL_BALL = "football_ball"
    BASKETBALL_BALL = "basketball_ball"
    BOWLING = "bowling"
    STANDARD = "NONE"

EMOJI_MAP_MODEL = {
    bowling_callback: Slots.BOWLING,
    darts_callback: Slots.CUBES,
    football_callback: Slots.FOOTBALL_BALL,
    basket_callback: Slots.BASKETBALL_BALL,
    slot_machine_callback: Slots.SLOT_MACHINE,
    dice_callback: Slots.CUBES
}

