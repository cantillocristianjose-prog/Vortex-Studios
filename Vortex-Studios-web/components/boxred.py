from dataclasses import asdict
import reflex as rx
import styles.styles as styles
from components.link_icon import LinkIconObject, link_icon
from styles.colors import Color
from styles.styles import Size,Spacing


def boxred(
    image_1: str,
    title:str,
    box_color:str = Color.BOX.value,
    border_radius_color: str = Color.PRIMARY.value,
    border_radius_box: str = "12px",
    is_video: bool = True,
    **icon_values: LinkIconObject
) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.cond(is_video,
                    rx.video(src=image_1),
                    rx.image(src=image_1)
            ),
            rx.separator(), 
            rx.hstack(
                link_icon(**icon_values),
                rx.text(title,align="center",
                        width="100%",
                        heigth="100%",
                        padding_y="7px",
                        style=styles.text_meduin_style),
                spacing=Spacing.MEDIUM_SMALL.value,
                width="100%",
                heigth="100%"
            ),
        ),
        width="100%",
        heigth="100%",
        background_color=box_color,
        border_color=border_radius_color,
        border_radius=border_radius_box,
        padding= "20px"
    )