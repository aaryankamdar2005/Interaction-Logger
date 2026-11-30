import os
import sys
from pathlib import Path
import uvicorn

try:
    import spaces  # noqa: F401
except ImportError:
    spaces = None

import gradio as gr

PROJECT_ROOT = Path(__file__).resolve().parent
BACKEND_DIR = PROJECT_ROOT / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

(PROJECT_ROOT / "data").mkdir(parents=True, exist_ok=True)

from main import app as fastapi_app  # noqa: E402

with gr.Blocks(title="CogniTrack AI Service") as _gradio_status:
    gr.Markdown("# CogniTrack AI\nMain application is served at `/`.")

app = gr.mount_gradio_app(fastapi_app, _gradio_status, path="/gradio")

if __name__ == "__main__":
    if spaces is not None:
        _zero = getattr(spaces, "zero", None)
        if _zero and hasattr(_zero, "init"):
            try:
                _zero.init()
            except Exception:
                pass
    # ZeroGPU sets PORT=7861 for its internal proxy; HF external router expects 7860 (GRADIO_SERVER_PORT).
    port = int(os.getenv("GRADIO_SERVER_PORT", "7860"))
    print(f"Starting CogniTrack AI on 0.0.0.0:{port} (PORT env={os.getenv('PORT')})")
    uvicorn.run(app, host="0.0.0.0", port=port)
