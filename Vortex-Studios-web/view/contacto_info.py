import reflex as rx
import styles.styles as styles
import view.constants as constants
from styles.styles import Size,Spacing
from styles.colors import TextColor, Color
from state.PageState import PageState
from components.crards import cards
from components.link_icon import link_icon
from components.loading_overlay import loading_overlay
from components.boxred import boxred

def contacto_info() -> rx.Component:
    return rx.grid(
        loading_overlay(
            rx.text("04 / Contacto",style=styles.text_red_style),
            rx.text("Hagamos algo que valga la pena.", style=styles.title_style,padding_y="10px"),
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
            loading=PageState.loading,
            width="100%"
        ),
            
        loading_overlay(
        rx.center(
                rx.flex(
                    boxred("/videos/casting_vortex.mp4",
                           title="El APOCALIPSIS: PROTOCOLO ZERO TE ESTA BUSCANDO",
                           image="/icons/tiktok.svg",url=constants.TIKTOK_URL,alt="imagen de tik tok"
                           ),
                    #"/icons/instagram.svg",constants.INSTAGRAM_URL, "imagen de instagram"
                    boxred("https://www.instagram.com/vortex_studios_latam/reel/DhE-Z7eNFPd/",
                           "CASTING ABIERTO BARRANQUILLA",
                           image="/icons/instagram.svg",url=constants.INSTAGRAM_URL,alt="imagen de instagram",
                           is_video=False),
                    
                    link_icon("/icons/youtube.svg",constants.YOUTUBE_URL,"imagen de youtube","5px"),
                    spacing=Spacing.VERY_BIG.value,
                ),
            ),
            loading=PageState.loading,
            width="100%"
        ),
        columns="1",
        spacing=Spacing.SMALL.value,
        width="100%",
    )