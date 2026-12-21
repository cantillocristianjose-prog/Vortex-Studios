import reflex as rx
import styles.styles as styles
from pages.index import index


app = rx.App(
    style=styles.BASE_STYLE
)
app.add_page(index)
