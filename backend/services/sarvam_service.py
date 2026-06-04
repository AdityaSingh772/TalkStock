import os
from sarvamai import SarvamAI
from dotenv import load_dotenv
load_dotenv()

client = None

def get_client():
    global client
    if client is None:
        key = os.getenv('SARVAM_API_KEY')
        if not key:
            raise ValueError("SARVAM_API_KEY is not set in environment variables.")
        client = SarvamAI(api_subscription_key=key)
    return client

def transcribe_file(path: str, model: str = 'saarika:v2.5', language_code: str = 'en-IN'):
    cli = get_client()
    with open(path, 'rb') as f:
        resp = cli.speech_to_text.transcribe(file=f, model=model, language_code=language_code)
    try:
        if isinstance(resp, dict):
            return resp.get('text', '') or resp.get('transcript','') or ''
        return getattr(resp, 'text', '') or str(resp)
    except Exception:
        return str(resp)
