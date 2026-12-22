import reflex as rx
import styles.styles as styles
from styles.styles import Size,Spacing
from styles.colors import TextColor, Color
from components.crards import cards

def participa_info() -> rx.Component:
    return rx.grid(
        rx.text("03 / Forma parte",style=styles.text_red_style),
        rx.text("Tu talento puede ser parte de esto.", style=styles.title_style),
        rx.hstack(
            cards("01 / ELENCO", 
                "Actores y extras",
                """
                Personas interesadas en interpretar personajes, figuración y participar 
                frente a cámara.
                """),
            cards("02 / PRODUCCIÓN",
                "Equipo técnico",
                "Apoyo en cámara, sonido, iluminación, producción, arte, maquillaje y detrás de cámaras."
            ),
            cards("03 / DIGITAL",
                  "Artistas 3D y edición",
                  "Personas con interés en Blender, efectos visuales, montaje, diseño y creación de ambientes."
            ),

        ),
        rows={"initial": "1", "sm": "2"},
        align="center",
        justify="between",
        spacing=Spacing.SMALL.value,
        width="100%",     
    )