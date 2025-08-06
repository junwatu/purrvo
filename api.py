from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import Optional
import io
import soundfile as sf
from kittentts import KittenTTS
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(
    title="KittenTTS API",
    description="A high-quality text-to-speech API using KittenTTS",
    version="1.0.0"
)

# Initialize TTS model globally
try:
    tts_model = KittenTTS("KittenML/kitten-tts-nano-0.1")
    logger.info("KittenTTS model loaded successfully")
except Exception as e:
    logger.error(f"Failed to load KittenTTS model: {e}")
    tts_model = None

# Available voices
AVAILABLE_VOICES = [
    'expr-voice-2-m', 'expr-voice-2-f',
    'expr-voice-3-m', 'expr-voice-3-f',
    'expr-voice-4-m', 'expr-voice-4-f',
    'expr-voice-5-m', 'expr-voice-5-f'
]

class TTSRequest(BaseModel):
    text: str
    voice: Optional[str] = 'expr-voice-2-f'

class TTSResponse(BaseModel):
    message: str
    voice_used: str
    text_length: int

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "KittenTTS API",
        "version": "1.0.0",
        "endpoints": {
            "/generate": "POST - Generate TTS audio",
            "/voices": "GET - List available voices",
            "/health": "GET - Health check"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    if tts_model is None:
        raise HTTPException(status_code=503, detail="TTS model not available")
    return {"status": "healthy", "model": "KittenML/kitten-tts-nano-0.1"}

@app.get("/voices")
async def get_voices():
    """Get list of available voices"""
    return {
        "available_voices": AVAILABLE_VOICES,
        "total_count": len(AVAILABLE_VOICES)
    }

@app.post("/generate")
async def generate_tts(request: TTSRequest):
    """Generate TTS audio from text"""
    if tts_model is None:
        raise HTTPException(status_code=503, detail="TTS model not available")

    # Validate input
    if not request.text.strip():
        raise HTTPException(status_code=400, detail="Text cannot be empty")

    if len(request.text) > 1000:
        raise HTTPException(status_code=400, detail="Text too long (max 1000 characters)")

    if request.voice not in AVAILABLE_VOICES:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid voice. Available voices: {AVAILABLE_VOICES}"
        )

    try:
        logger.info(f"Generating TTS for text: '{request.text[:50]}...' with voice: {request.voice}")

        # Generate audio
        audio = tts_model.generate(request.text, voice=request.voice)

        # Convert audio to bytes
        buffer = io.BytesIO()
        sf.write(buffer, audio, 24000, format='WAV')
        buffer.seek(0)

        logger.info("TTS generation completed successfully")

        # Return audio file
        return StreamingResponse(
            io.BytesIO(buffer.read()),
            media_type="audio/wav",
            headers={
                "Content-Disposition": "attachment; filename=tts_output.wav",
                "X-Voice-Used": request.voice,
                "X-Text-Length": str(len(request.text))
            }
        )

    except Exception as e:
        logger.error(f"TTS generation failed: {e}")
        raise HTTPException(status_code=500, detail=f"TTS generation failed: {str(e)}")

@app.get("/generate")
async def generate_tts_get(
    text: str = Query(..., description="Text to convert to speech"),
    voice: str = Query('expr-voice-2-f', description="Voice to use for TTS")
):
    """Generate TTS audio from text using GET request"""
    request = TTSRequest(text=text, voice=voice)
    return await generate_tts(request)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
