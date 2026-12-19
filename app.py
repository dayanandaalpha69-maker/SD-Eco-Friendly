from base64 import b64encode
from pathlib import Path

import streamlit as st


PROJECT_DIR = Path(__file__).resolve().parent
ASSETS = {
    "logo.jpg": "image/jpeg",
    "banner.jpg": "image/jpeg",
    "bowls.jpeg": "image/jpeg",
    "plates.jpeg": "image/jpeg",
}


def embed_local_images(page_html: str) -> str:
    for filename, mime_type in ASSETS.items():
        asset_path = PROJECT_DIR / filename
        if not asset_path.is_file():
            raise FileNotFoundError(f"Missing required image asset: {asset_path}")
        encoded = b64encode(asset_path.read_bytes()).decode("ascii")
        page_html = page_html.replace(
            f'src="{filename}"',
            f'src="data:{mime_type};base64,{encoded}"',
        )
    return page_html


st.set_page_config(
    page_title="SD Eco-Friendly Enterprise",
    page_icon="logo.jpg",
    layout="wide",
)

page_path = PROJECT_DIR / "index.html"
if not page_path.is_file():
    raise FileNotFoundError(f"Missing website file: {page_path}")

page_html = embed_local_images(page_path.read_text(encoding="utf-8"))
st.iframe(
    page_html,
    height=1900,
    alt="SD Eco-Friendly Enterprise wholesale quote website",
)
