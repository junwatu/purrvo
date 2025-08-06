import requests

# Simple test script for KittenTTS API - similar to tts.py but for server testing

# API endpoint
API_URL = "http://localhost:8000"

# Test text and voice (same as in tts.py)
text = "This high quality TTS model works without a GPU"
voice = "expr-voice-2-f"

print(f"Testing KittenTTS API...")
print(f"Text: {text}")
print(f"Voice: {voice}")

# Make POST request to /generate endpoint
try:
    response = requests.post(
        f"{API_URL}/generate",
        json={
            "text": text,
            "voice": voice
        }
    )

    if response.status_code == 200:
        # Save the audio (same as in tts.py)
        with open('api_output.wav', 'wb') as f:
            f.write(response.content)

        print("✅ Success! Audio saved to 'api_output.wav'")
        print(f"File size: {len(response.content)} bytes")

        # Print available voices from comment in tts.py
        print("\nAvailable voices:")
        voices = ['expr-voice-2-m', 'expr-voice-2-f', 'expr-voice-3-m', 'expr-voice-3-f', 'expr-voice-4-m', 'expr-voice-4-f', 'expr-voice-5-m', 'expr-voice-5-f']
        for v in voices:
            print(f"  - {v}")

    else:
        print(f"❌ Error: {response.status_code}")
        print(f"Response: {response.text}")

except requests.exceptions.ConnectionError:
    print("❌ Could not connect to API server!")
    print("Make sure the server is running with: python run_api.py")
except Exception as e:
    print(f"❌ Error: {e}")
