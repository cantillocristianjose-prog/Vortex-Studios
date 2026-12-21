import reflex as rx
import styles.styles as styles
from styles.colors import Color,TextColor

def link_button(body: str, url: str, External=True,border_radius: str ="none",avarca: str="100%",alinia: str="center" ) -> rx.Component:
    return rx.link(
        rx.button(
            rx.text(body),
            radius=border_radius,
            width=avarca,
            aling=alinia
        ),
        href=url,
        is_external=External
    )
