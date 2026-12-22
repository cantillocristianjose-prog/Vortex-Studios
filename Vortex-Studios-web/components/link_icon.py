import reflex as rx
from styles.styles import Size as Size

def link_icon(image: str, url:str,alt: str,pading:str = None) -> rx.Component:
    return rx.link(
        rx.image(
            src=image,
            width=Size.MEDIUM_BIG.value,
            alt=alt,
            padding_y=pading
        ),
        href=url,
        is_external=True,
    )