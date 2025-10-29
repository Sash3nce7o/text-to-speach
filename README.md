# Text-to-Speech and Speech-to-Text Application

A comprehensive Python application that demonstrates both text-to-speech (TTS) and speech-to-text (STT) capabilities using offline and online recognition engines.

## Features

- **Text-to-Speech**: Convert written text into spoken audio
- **Speech-to-Text**: Convert spoken words into written text
- **Voice Assistant**: Interactive application combining both TTS and STT
- **Multiple Voices**: Support for different system voices
- **Adjustable Settings**: Control speech rate, volume, and recognition parameters
- **Offline Support**: Sphinx engine for offline speech recognition
- **Online Support**: Google Speech Recognition for higher accuracy

## Installation

### Prerequisites

- Python 3.7 or higher
- Microphone (for speech recognition)
- Speakers/headphones (for text-to-speech)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Platform-Specific Notes

#### Windows
PyAudio should install directly with pip.

#### macOS
```bash
brew install portaudio
pip install pyaudio
```

#### Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

For other Linux distributions, you may need to install PortAudio development headers.

## Usage

### 1. Text-to-Speech Application

Run the TTS application:
```bash
python tts_app.py
```

Features:
- Enter text to convert to speech
- Choose from available system voices
- Adjust speech rate and volume
- Save speech to audio files

### 2. Speech-to-Text Application

Run the STT application:
```bash
python stt_app.py
```

Features:
- Listen to microphone input
- Choose between Google (online) and Sphinx (offline) recognition
- Adjust for ambient noise
- Recognize speech from audio files
- Select different microphones

### 3. Combined Voice Assistant

Run the interactive voice assistant:
```bash
python combined_app.py
```

Features:
- **Chat Mode**: Have conversations with the assistant
- **Voice Command Mode**: Use specific voice commands
- **Settings Menu**: Customize voice and recognition settings

#### Voice Commands (in Voice Command Mode):
- "help" - List available commands
- "time" - Get current time
- "date" - Get current date
- "volume up/down" - Adjust volume
- "speak faster/slower" - Adjust speech rate
- "stop listening" - Exit the application

## File Structure

```
text-to-speech/
├── requirements.txt          # Python dependencies
├── tts_app.py               # Text-to-speech application
├── stt_app.py               # Speech-to-text application
├── combined_app.py          # Combined voice assistant
└── README.md                # This file
```

## Troubleshooting

### Common Issues

1. **PyAudio Installation Error**
   - Install PortAudio development headers first
   - Use platform-specific installation commands above

2. **Microphone Not Detected**
   - Check microphone permissions
   - Verify microphone is not being used by another application
   - Use the microphone selection option in STT app

3. **Speech Recognition Not Working**
   - Check internet connection for Google recognition
   - Ensure microphone is working
   - Try adjusting for ambient noise
   - For Sphinx, ensure you have a quiet environment

4. **Text-to-Speech Not Working**
   - Check system audio settings
   - Verify speakers/headphones are connected
   - Try different voice options

### Performance Tips

- Use Google recognition for better accuracy (requires internet)
- Use Sphinx for offline recognition (less accurate but works offline)
- Adjust for ambient noise in quiet environments for better recognition
- Use appropriate speech rates for better comprehension

## Dependencies

- `pyttsx3`: Offline text-to-speech conversion
- `SpeechRecognition`: Unified interface for various speech recognition APIs
- `pyaudio`: Audio I/O handling for microphone access

## License

This project is open source and available under the MIT License.
