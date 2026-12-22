import reflex as rx
import styles.styles as styles
import view.constants as constants
from styles.styles import Size,Spacing
from styles.colors import TextColor, Color
from components.crards import cards
from components.link_icon import link_icon

def contacto_info() -> rx.Component:
    return rx.grid(
        rx.text("04 / Contacto",style=styles.text_red_style),
        rx.text("Hagamos algo que valga la pena.", style=styles.title_style),
        rx.grid(
            cards("Correo electrónico",
                  "vortexstudioslatam@gmail.com",
                  "Consultas, propuestas y colaboraciones.",
                  True),
            cards("WhatsApp",
                  "+57 300 377 0262",
                  "Convocatorias e información del proyecto.",
                  True),
            columns={"initial": "1", "md": "2"},
            spacing=Spacing.SMALL.value,
            width="100%",
        ),
        rx.center(
                rx.hstack(
                    link_icon("/icons/tiktok.svg",constants.TIKTOK_URL,"imagen de tik tok"),
            
                    link_icon("/icons/instagram.svg",constants.INSTAGRAM_URL, "imagen de instagram"),
                    
                    link_icon("/icons/youtube.svg",constants.YOUTUBE_URL,"imagen de youtube","5px"),
                    spacing=Spacing.VERY_BIG.value
                )
        ),
        columns="1",          # una sola columna que ocupa todo el ancho
        spacing=Spacing.SMALL.value,
        width="100%",
    )