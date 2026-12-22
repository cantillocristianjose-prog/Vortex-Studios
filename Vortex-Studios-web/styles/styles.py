import reflex as rx
from styles.colors import Color
from styles.colors import TextColor
from enum import Enum
from styles.fonts import Font

#Constantes
MAX_WIDTH = "600px"

#Spacings
class Size(Enum):
    ZERO = "0px !important"
    SMALL = "0.5em"
    MEDIUM = "0.8em"
    DEFAULT = "1em"
    LARGE = "1.5em"
    BIG = "2em"
    MEDIUM_BIG = "3em"
    VERY_BIG = "4em"

class Spacing(Enum):
    ZERO = "0"
    VERY_SMALL = "1"
    MEDIUM_SMALL = "2"
    SMALL = "3"
    DEFAULT = "4"
    LARGE = "5"
    BIG = "6"
    MEDIUM_BIG = "7"
    VERY_BIG = "9"


STLYLESHEET = {
    "https://fonts.googleapis.com/css2?family=Outfit:wght@400&display=swap",
    "https://fonts.googleapis.com/css2?family=Inter:wght@400&display=swap"
}

BASE_STYLE = {
        "font_family": Font.DEFAULT.value,
        "background_color": Color.BACKGROUND.value,
        rx.button: {
        "padding": Size.LARGE.value,
        "border_radius": Size.DEFAULT.value,
        "color":TextColor.HEADER.value,
        "background_color":Color.PRIMARY.value,
        "white_space": "normal",
        "text_align":"start",
        "_hover": {
            "background_color":Color.SECONDARY.value
        }
    },
    rx.link: {
        "text_decoration": "none",
        "_hover": {}
    }
}

text_meduin_style = dict(
     color=TextColor.HEADER.value,
    font_size=Size.LARGE.value,
    font_family=Font.TITLE.value,
    line_height="1.1",
)

text_buttom = dict(
    font_family=Font.DEFAULT.value,
)

text_red_style = dict(
    color=Color.PRIMARY.value,
    font_weight= "bold"
)

text_body_style = dict(
    color=TextColor.BODY.value
)

title_style = dict(
    color=TextColor.HEADER.value,
    font_size=Size.VERY_BIG.value,
    font_family=Font.TITLE.value,
    line_height="1.1",
)

subtitle_style = dict(
    color=TextColor.HEADER.value,
    font_size=Size.MEDIUM_BIG.value,
    font_family=Font.TITLE.value,
    line_height="1.1",
)