import reflex as rx
import styles.styles as styles
from pages.index import index
from pages.proyectos import proyectos
from pages.participa import participa
from pages.contacto import contacto


app = rx.App(
    style=styles.BASE_STYLE,
    stylesheets=styles.STLYLESHEET
)