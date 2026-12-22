import reflex as rx
import styles.styles as styles
from styles.styles import Spacing,Size

def cards(text_red:str = None, title:str=None, body:str=None) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(text_red,style=styles.text_red_style),
            rx.text(title,
                    style=styles.subtitle_style,
                    margin="20px 0px 8px"),
            rx.text(body,style=styles.text_body_style)
        ),
        background="#19191e",
        height="100%", 
        padding="28px",
    )