import reflex as rx
from enum import Enum
from styles.styles import Size as Size

class LinkIconObject:
    image: str
    url: str
    alt: str
    padding: str | None = None

def link_icon(image: str, url:str,alt: str,pading:str | None = None) -> rx.Component:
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