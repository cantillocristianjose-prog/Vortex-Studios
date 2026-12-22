import reflex as rx

def lang() -> rx.Component:
    return rx.script("document.documentElement.lang='es'")

preview = "https://www.infobae.com/america/perrosygatos/2022/01/03/8-datos-curiosos-que-desconocemos-de-los-gatos/"

_meta = [
    {"name": "og:type", "content": "website"},
    {"name": "og:image", "content": preview}
]

#Index

index_title = "VORTEX STUDIOS | Productora Audiovisual en Colombia"
index_descripcion = "Informacion general"

index_meta = [
    {"name": "og:title", "content": index_title},
    {"name": "og:description", "content": index_descripcion}
]

index_meta.extend(_meta)

#Proyectos
proyecto_title = "VORTEX STUDIOS | Proyectos"
proyecto_descripcion = "Informacion de los proyectos"

proyecto_meta = [
    {"name": "og:title", "content": proyecto_title},
    {"name": "og:description", "content": proyecto_descripcion}
]

proyecto_meta.extend(_meta)

#Participa
participa_title = "VORTEX STUDIOS | Paticipa"
participa_descripcion = "Informacion de personal que nesecitamos"

participa_meta = [
    {"name": "og:title", "content": participa_title},
    {"name": "og:description", "content": participa_descripcion}
]

participa_meta.extend(_meta)

#Contacto
contacto_title = "VORTEX STUDIOS | Contacto"
contacto_descripcion = "Informacion de los contactos"

contacto_meta = [
    {"name": "og:title", "content": contacto_title},
    {"name": "og:description", "content": contacto_descripcion}
]

contacto_meta.extend(_meta)
