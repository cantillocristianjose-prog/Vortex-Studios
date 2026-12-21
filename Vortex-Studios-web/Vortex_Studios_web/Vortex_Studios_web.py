import reflex as rx
import styles.styles as styles
from pages.index import index


app = rx.App(
    style=styles.BASE_STYLE,
    stylesheets=styles.STLYLESHEET
)
app.add_page(index)
