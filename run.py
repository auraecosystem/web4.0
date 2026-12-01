cd lmlm-runtime
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Example local OpenAI-compatible model server:
export LMLM_MODEL_BASE_URL=http://127.0.0.1:1234/v1
export LMLM_MODEL=your-local-model-id
uvicorn app:app --host 127.0.0.1 --port 8765
