import os
import subprocess
from pathlib import Path

import modal

MODEL_IDS = {
    "qwen": "Qwen/Qwen2.5-7B-Instruct",
    "llama": "unsloth/Llama-3.1-8B-Instruct",
    "gemma": "unsloth/gemma-3-4b-it",
    "mistral": "mistralai/Mistral-7B-Instruct-v0.3",
}
MODEL = os.environ.get("MODAL_MODEL", "qwen")
if MODEL not in MODEL_IDS:
    raise ValueError(f"Set MODAL_MODEL to one of: {', '.join(MODEL_IDS)}.")

PORT = 8000
CACHE = "/cache/huggingface"
image = (
    modal.Image.debian_slim(python_version="3.12")
    .pip_install("vllm==0.10.2", "transformers==4.56.2", "openai==1.109.1")
    .env({"HF_HOME": CACHE, "MODAL_MODEL": MODEL, "PYTHONPATH": "/opt/vllm-auth"})
    .add_local_file(
        Path(__file__).with_name("vllm_auth.py"), "/opt/vllm-auth/vllm_auth.py"
    )
)
cache = modal.Volume.from_name("frontier-vllm-weights", create_if_missing=True)
api_key = modal.Secret.from_name("frontier-vllm-api-key", required_keys=["VLLM_API_KEY"])

app = modal.App(f"frontier-vllm-{MODEL}")


@app.function(
    image=image,
    gpu="A10G",
    volumes={CACHE: cache},
    secrets=[api_key],
    scaledown_window=120,
)
@modal.web_server(PORT, startup_timeout=1200)
def serve():
    if not os.environ.get("VLLM_API_KEY"):
        raise RuntimeError("Set VLLM_API_KEY in the frontier-vllm-api-key Modal secret.")
    command = [
        "vllm", "serve", MODEL_IDS[MODEL],
        "--host", "0.0.0.0",
        "--port", str(PORT),
        "--max-model-len", "4096",
        "--max-num-seqs", "4",
        "--enforce-eager",
        "--middleware", "vllm_auth.RequireBearerToken",
    ]
    if MODEL == "mistral":
        command += ["--ignore-patterns", "consolidated.safetensors"]
    subprocess.Popen(command)
