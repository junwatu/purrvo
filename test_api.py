import requests
import json
import time
from pathlib import Path

# API base URL
BASE_URL = "http://localhost:8000"

def test_health_check():
    """Test the health check endpoint"""
    print("🔍 Testing health check endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/health")
        if response.status_code == 200:
            print("✅ Health check passed!")
            print(f"   Response: {response.json()}")
        else:
            print(f"❌ Health check failed with status {response.status_code}")
            print(f"   Response: {response.text}")
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to server. Make sure the API is running!")
        return False
    except Exception as e:
        print(f"❌ Health check error: {e}")
        return False
    return True

def test_voices_endpoint():
    """Test the voices listing endpoint"""
    print("\n🎤 Testing voices endpoint...")
    try:
        response = requests.get(f"{BASE_URL}/voices")
        if response.status_code == 200:
            data = response.json()
            print("✅ Voices endpoint working!")
            print(f"   Available voices ({data['total_count']}): {data['available_voices']}")
        else:
            print(f"❌ Voices endpoint failed with status {response.status_code}")
    except Exception as e:
        print(f"❌ Voices endpoint error: {e}")

def test_generate_post():
    """Test the POST /generate endpoint"""
    print("\n🎵 Testing POST /generate endpoint...")

    # Test data
    test_data = {
        "text": "Hello, this is a test of the KittenTTS API using POST request!",
        "voice": "expr-voice-2-f"
    }

    try:
        print(f"   Generating TTS for: '{test_data['text']}'")
        print(f"   Using voice: {test_data['voice']}")

        start_time = time.time()
        response = requests.post(
            f"{BASE_URL}/generate",
            json=test_data,
            headers={"Content-Type": "application/json"}
        )
        end_time = time.time()

        if response.status_code == 200:
            # Save the audio file
            output_file = "test_output_post.wav"
            with open(output_file, "wb") as f:
                f.write(response.content)

            print("✅ POST request successful!")
            print(f"   Generation time: {end_time - start_time:.2f} seconds")
            print(f"   Audio saved to: {output_file}")
            print(f"   File size: {len(response.content)} bytes")

            # Print response headers
            if 'X-Voice-Used' in response.headers:
                print(f"   Voice used: {response.headers['X-Voice-Used']}")
            if 'X-Text-Length' in response.headers:
                print(f"   Text length: {response.headers['X-Text-Length']}")

        else:
            print(f"❌ POST request failed with status {response.status_code}")
            print(f"   Response: {response.text}")

    except Exception as e:
        print(f"❌ POST request error: {e}")

def test_generate_get():
    """Test the GET /generate endpoint"""
    print("\n🎵 Testing GET /generate endpoint...")

    # Test parameters
    text = "Hello, this is a test using GET request!"
    voice = "expr-voice-3-m"

    try:
        print(f"   Generating TTS for: '{text}'")
        print(f"   Using voice: {voice}")

        start_time = time.time()
        response = requests.get(
            f"{BASE_URL}/generate",
            params={"text": text, "voice": voice}
        )
        end_time = time.time()

        if response.status_code == 200:
            # Save the audio file
            output_file = "test_output_get.wav"
            with open(output_file, "wb") as f:
                f.write(response.content)

            print("✅ GET request successful!")
            print(f"   Generation time: {end_time - start_time:.2f} seconds")
            print(f"   Audio saved to: {output_file}")
            print(f"   File size: {len(response.content)} bytes")

        else:
            print(f"❌ GET request failed with status {response.status_code}")
            print(f"   Response: {response.text}")

    except Exception as e:
        print(f"❌ GET request error: {e}")

def test_different_voices():
    """Test generation with different voices"""
    print("\n🎭 Testing different voices...")

    voices_to_test = ["expr-voice-2-f", "expr-voice-2-m", "expr-voice-4-f"]
    text = "Testing different voice options."

    for voice in voices_to_test:
        try:
            print(f"   Testing voice: {voice}")
            response = requests.post(
                f"{BASE_URL}/generate",
                json={"text": text, "voice": voice}
            )

            if response.status_code == 200:
                output_file = f"test_voice_{voice.replace('-', '_')}.wav"
                with open(output_file, "wb") as f:
                    f.write(response.content)
                print(f"   ✅ {voice} - saved to {output_file}")
            else:
                print(f"   ❌ {voice} - failed with status {response.status_code}")

        except Exception as e:
            print(f"   ❌ {voice} - error: {e}")

def test_error_conditions():
    """Test various error conditions"""
    print("\n⚠️  Testing error conditions...")

    # Test empty text
    print("   Testing empty text...")
    response = requests.post(f"{BASE_URL}/generate", json={"text": "", "voice": "expr-voice-2-f"})
    if response.status_code == 400:
        print("   ✅ Empty text properly rejected")
    else:
        print(f"   ❌ Expected 400, got {response.status_code}")

    # Test invalid voice
    print("   Testing invalid voice...")
    response = requests.post(f"{BASE_URL}/generate", json={"text": "Test", "voice": "invalid-voice"})
    if response.status_code == 400:
        print("   ✅ Invalid voice properly rejected")
    else:
        print(f"   ❌ Expected 400, got {response.status_code}")

    # Test very long text
    print("   Testing very long text...")
    long_text = "This is a very long text. " * 100  # Over 1000 characters
    response = requests.post(f"{BASE_URL}/generate", json={"text": long_text, "voice": "expr-voice-2-f"})
    if response.status_code == 400:
        print("   ✅ Long text properly rejected")
    else:
        print(f"   ❌ Expected 400, got {response.status_code}")

def main():
    """Run all tests"""
    print("🚀 Starting KittenTTS API Tests")
    print("=" * 50)

    # First check if server is running
    if not test_health_check():
        print("\n❌ Server is not running or not accessible!")
        print("Please start the server with: python run_api.py --reload")
        return

    # Run all tests
    test_voices_endpoint()
    test_generate_post()
    test_generate_get()
    test_different_voices()
    test_error_conditions()

    print("\n" + "=" * 50)
    print("🎯 Test Summary:")
    print("Check the generated .wav files to verify audio quality!")
    print("Generated files:")

    # List generated files
    wav_files = list(Path(".").glob("test_*.wav"))
    for wav_file in wav_files:
        file_size = wav_file.stat().st_size
        print(f"   - {wav_file.name} ({file_size} bytes)")

if __name__ == "__main__":
    main()
