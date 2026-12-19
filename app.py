from base64 import b64encode
from json import loads
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import streamlit as st


PROJECT_DIR = Path(__file__).resolve().parent
ASSETS = {
    "logo.jpg": "image/jpeg",
    "banner.jpg": "image/jpeg",
    "bowls.jpeg": "image/jpeg",
    "plates.jpeg": "image/jpeg",
}
RECAPTCHA_VERIFY_URL = "https://www.google.com/recaptcha/api/siteverify"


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


def verify_recaptcha(token: str) -> bool:
    secret_key = st.secrets["recaptcha"]["secret_key"]
    request = Request(
        RECAPTCHA_VERIFY_URL,
        data=urlencode({"secret": secret_key, "response": token}).encode("utf-8"),
        method="POST",
    )
    with urlopen(request, timeout=10) as response:
        result = loads(response.read().decode("utf-8"))
    return bool(
        result.get("success")
        and result.get("action") == "website_entry"
        and result.get("score", 0) >= 0.5
    )


def captcha_gate() -> None:
    if st.session_state.get("captcha_verified"):
        return

    token = st.query_params.get("captcha_token")
    if token:
        try:
            verified = verify_recaptcha(token)
        except Exception as error:
            st.error(f"Unable to verify CAPTCHA: {error}")
            st.stop()
        if verified:
            st.session_state.captcha_verified = True
            st.query_params.clear()
            st.rerun()
        st.error("CAPTCHA verification failed. Please try again.")
        st.query_params.clear()

    site_key = st.secrets["recaptcha"]["site_key"]
    captcha_html = f"""
      <!doctype html>
      <html>
        <head>
          <meta charset="utf-8">
          <script src="https://www.google.com/recaptcha/api.js?render={site_key}" async defer></script>
          <style>
            body {{ margin: 0; display:flex; justify-content:center; padding:16px; background:white; font-family:sans-serif; }}
            button {{ padding:12px 24px; border:0; border-radius:999px; background:#00361A; color:white; font-size:16px; cursor:pointer; }}
          </style>
        </head>
        <body>
          <button id="verify" type="button">Verify you are human</button>
          <script>
            document.getElementById("verify").addEventListener("click", function() {{
              grecaptcha.ready(function() {{
                grecaptcha.execute("{site_key}", {{ action: "website_entry" }}).then(captchaComplete);
              }});
            }});
            function captchaComplete(token) {{
              const url = new URL(window.parent.location.href);
              url.searchParams.set("captcha_token", token);
              window.parent.location.assign(url.toString());
            }}
          </script>
        </body>
      </html>
    """
    st.iframe(captcha_html, height=120, alt="Human verification")
    st.stop()


st.set_page_config(
    page_title="SD Eco-Friendly Enterprise",
    page_icon="logo.jpg",
    layout="wide",
)

captcha_gate()

page_path = PROJECT_DIR / "index.html"
if not page_path.is_file():
    raise FileNotFoundError(f"Missing website file: {page_path}")

page_html = embed_local_images(page_path.read_text(encoding="utf-8"))
st.iframe(
    page_html,
    height=1900,
    alt="SD Eco-Friendly Enterprise wholesale quote website",
)
