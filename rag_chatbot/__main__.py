import argparse
import os
import llama_index
from dotenv import load_dotenv
from .ui import LocalChatbotUI
from .logger import Logger
from .ollama import run_ollama_server, is_port_open

# Optional Gradio patches controlled via env var `GRADIO_PATCHES` (default: on)
if os.getenv("GRADIO_PATCHES", "1") != "0":
    # Workarounds for known Gradio issues in restricted environments.
    # 1) gradio_client JSON schema parsing fails on boolean schemas (True/False).
    #    We monkey patch parser helpers to support booleans.
    # 2) Gradio probes localhost using HTTP which can fail in sandboxed environments,
    #    causing a ValueError during launch. We bypass the probe.
    try:
        from gradio_client import utils as _gc_utils  # type: ignore

        _orig_get_type = getattr(_gc_utils, "get_type", None)
        _orig_json_to_py = getattr(_gc_utils, "_json_schema_to_python_type", None)

        if callable(_orig_get_type):
            def _safe_get_type(schema):  # type: ignore
                # Handle boolean schemas per JSON Schema spec
                # True  -> any schema (allow any)
                # False -> empty schema (match nothing)
                if isinstance(schema, bool):
                    return "any" if schema else "never"
                return _orig_get_type(schema)

            _gc_utils.get_type = _safe_get_type  # type: ignore

        if callable(_orig_json_to_py):
            def _safe_json_schema_to_python_type(schema, defs):  # type: ignore
                if isinstance(schema, bool):
                    return "Any" if schema else "Never"
                return _orig_json_to_py(schema, defs)

            _gc_utils._json_schema_to_python_type = _safe_json_schema_to_python_type  # type: ignore
    except Exception:
        # Non-fatal: continue without patch if import/patch fails
        pass

    try:
        import gradio.networking as _gr_networking  # type: ignore

        def _url_ok_always(url: str) -> bool:  # type: ignore
            # In restricted environments, probing localhost via HTTP can be blocked.
            # Returning True bypasses the preflight check; the app can still serve.
            return True

        _gr_networking.url_ok = _url_ok_always  # type: ignore
    except Exception:
        pass

load_dotenv()

# CONSTANTS
LOG_FILE = "logging.log"
DATA_DIR = "data/data"
AVATAR_IMAGES = ["./assets/user.png", "./assets/bot.png"]

# PARSER
parser = argparse.ArgumentParser()
parser.add_argument(
    "--host", type=str, default="localhost",
    help="Set host to local or in docker container"
)
parser.add_argument(
    "--share", action='store_true',
    help="Share gradio app"
)
args = parser.parse_args()

# OLLAMA SERVER
if args.host != "host.docker.internal":
    port_number = 11434
    if not is_port_open(port_number):
        run_ollama_server()

# LOGGER

llama_index.core.set_global_handler("simple")
logger = Logger(LOG_FILE)
logger.reset_logs()

# PIPELINE (import after setting env to avoid unwanted cache migrations)
from .pipeline import LocalRAGPipeline  # noqa: E402
pipeline = LocalRAGPipeline(host=args.host)

# UI
ui = LocalChatbotUI(
    pipeline=pipeline,
    logger=logger,
    host=args.host,
    data_dir=DATA_DIR,
    avatar_images=AVATAR_IMAGES
)

ui.build().launch(
    share=args.share,
    server_name="0.0.0.0",
    debug=False,
    show_api=False
)
