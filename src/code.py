import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.split import Split, SplitSide
from kmk.modules.layers import Layers
from kmk.extensions.media_keys import MediaKeys
from storage import getmount
from kmk.modules.holdtap import HoldTap

#####################################################################
# Determine which half this code is running on
side = SplitSide.RIGHT if str(getmount('/').label)[-1] == 'R' else SplitSide.LEFT

keyboard = KMKKeyboard()
layers = Layers()
holdtap = HoldTap()

keyboard.extensions.append(MediaKeys())

#####################################################################
# Pin Mapping (6 Columns x 5 Rows per side)

LEFT_COL_PINS = (board.GP6, board.GP7, board.GP8, board.GP9, board.GP2, board.GP1)
RIGHT_COL_PINS = (board.GP1, board.GP2, board.GP9, board.GP8, board.GP7, board.GP6)
ROW_PINS = (board.GP0, board.GP10, board.GP11, board.GP12, board.GP14)

# Split communication pins
DATA_PIN_1 = board.GP4
DATA_PIN_2 = board.GP5
DIODE_ORIENTATION = DiodeOrientation.COL2ROW 

if side == SplitSide.RIGHT:
    keyboard.col_pins = RIGHT_COL_PINS
    keyboard.row_pins = ROW_PINS
    keyboard.diode_orientation = DIODE_ORIENTATION
    split = Split(data_pin=DATA_PIN_1, data_pin2=DATA_PIN_2, use_pio=True)
else:
    keyboard.col_pins = LEFT_COL_PINS
    keyboard.row_pins = ROW_PINS
    keyboard.diode_orientation = DIODE_ORIENTATION
    split = Split(data_pin=DATA_PIN_1, data_pin2=DATA_PIN_2, use_pio=True, split_flip=False)    

#####################################################################

keyboard.modules = [layers, holdtap, split] 

#####################################################################
# Layer Switching Definitions

# 'lower' key (Thumb)
layer_sw_on = KC.HT(KC.TG(1), KC.MO(1)) 
layer_sw_off = KC.HT(KC.TG(0), KC.MO(0))

# Keymap: 5 Rows x 12 Columns (6 left + 6 right)
keyboard.keymap = [
    [  # Layer 0: QWERTY (default) 
        # R1 (Top Row)
        KC.ESC,    KC.N1,    KC.N2,    KC.N3,    KC.N4,        KC.N5,      KC.N6,      KC.N7,      KC.N8,      KC.N9,     KC.N0,     KC.EQL,     \
        # R2 (QWERTY Row)
        KC.CAPS,   KC.Q,     KC.W,     KC.E,     KC.R,         KC.T,       KC.Y,       KC.U,       KC.I,       KC.O,      KC.P,      KC.MINS,    \
        # R3 (ASDFG Row)
        KC.LCTL,   KC.A,     KC.S,     KC.D,     KC.F,         KC.G,       KC.H,       KC.J,       KC.K,       KC.L,      KC.SCLN,   KC.QUOT,    \
        # R4 (ZXCVB Row)
        KC.LSFT,   KC.Z,     KC.X,     KC.C,     KC.V,         KC.B,       KC.N,       KC.M,       KC.COMM,    KC.DOT,    KC.SLSH,   KC.RSFT,    \
        # R5 (Bottom Row / Thumb level change and ENTER)
        KC.NO,     KC.NO,    KC.NO,    KC.NO,    KC.LALT,      KC.LCMD,    KC.BSPC,    layer_sw_on,    KC.NO,      KC.NO,     KC.NO,     KC.NO,     \
        #R6  (Bottom Row / Thumb SPACE)
        KC.NO,     KC.NO,    KC.NO,    KC.NO,    KC.NO,        KC.SPC,     KC.ENT,     KC.NO,      KC.NO,      KC.NO,     KC.NO,     KC.NO,     \
    ],   
     [  # Layer 1: symbols and arrows (default) 
        # R1 (Top Row with media and brightness keys)
        KC.TRNS,  KC.MUTE,  KC.VOLD,   KC.VOLU,    KC.BRIGHTNESS_DOWN,    KC.BRIGHTNESS_UP,      KC.NO,       KC.NO,      KC.NO,      KC.NO,      KC.N0,      KC.NO,     \
        # R2 (TAB + Empty Row)
        KC.TAB,    KC.NO,    KC.NO,     KC.NO,     KC.NO,                 KC.NO,                 KC.NO,       KC.NO,      KC.NO,      KC.NO,      KC.NO,      KC.NO,    \
        # R3 (Up Arrow + brackets Row)
        KC.TRNS,  KC.NO,    KC.NO,     KC.NO,      KC.NO,                 KC.NO,                 KC.LBRC,     KC.RBRC,    KC.NO,      KC.UP,      KC.NO,      KC.NO,    \
        # R4 (Arrows Row)
        KC.TRNS,  KC.NO,    KC.NO,     KC.NO,      KC.NO,                 KC.NO,                 KC.NO,       KC.NO,      KC.LEFT,    KC.DOWN,    KC.RIGHT,   KC.NO,    \
        # R5 (Bottom Row stays same)
        KC.NO,     KC.NO,    KC.NO,     KC.NO,     KC.TRNS,               KC.TRNS,               KC.TRNS,     KC.TRNS,    KC.NO,      KC.NO,      KC.NO,      KC.NO,     \
        #R6  (Bottom Row stays same)
        KC.NO,     KC.NO,    KC.NO,     KC.NO,     KC.NO,                 KC.TRNS,               KC.TRNS,     KC.NO,      KC.NO,      KC.NO,      KC.NO,      KC.NO,     \
    ],
]

if __name__ == '__main__':
    keyboard.go()
