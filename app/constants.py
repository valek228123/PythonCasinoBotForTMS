from .callbacks.game import darts_callback, football_callback, bowling_callback, basket_callback, dice_callback, \
    slot_machine_callback
import enum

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

