import reflex as rx
import styles.styles as styles
from styles.styles import Size,Spacing
from styles.colors import TextColor, Color
from components.crards import cards

def participa_info() -> rx.Component:
    return rx.grid(
        rx.text("03 / Forma parte",style=styles.text_red_style),
        rx.text("Tu talento puede ser parte de esto.", style=styles.title_style),
        rx.grid(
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
            rx.box(
                rx.text(
                    rx.text.strong("Transparencia: "),
                    """
                    la participación en esta etapa se plantea como voluntaria y 
                    no remunerada. Las condiciones, 
                    funciones, tiempos y necesidades se informarán claramente antes 
                    de cualquier participación. Los menores de edad requieren las 
                    autorizaciones y condiciones legales aplicables.
                    """),
                width="100%",
                background="#F26F4E",
                margin="20px",
                padding="17px 19px",
            ),
            columns={"initial": "1", "md": "3"},   # móvil: 1 columna, PC: 3
            spacing=Spacing.SMALL.value,
            width="100%",
        ),
        rows={"initial": "1", "md": "2"},
        align="center",
        justify="between",
        spacing=Spacing.SMALL.value,
        width="100%",     
    )