# 🎧 AudioSub - Japanese Audio to English Subtitled Video

A Python tool that automatically transcribes Japanese audio files, translates them to English, and creates videos with burned-in subtitles using OpenAI's Whisper AI and FFmpeg.

## 🛠️ Prerequisites

- Python 3.7+
- FFmpeg installed and accessible from command line
- Internet connection (for initial Whisper model download)

## 📦 Installation

**Install required packages:**
   ```bash
   pip install openai-whisper ffmpeg-python
   ```

**Verify FFmpeg installation:**
   ```bash
   ffmpeg -version
   ```
   If FFmpeg is not installed, download it from [ffmpeg.org](https://ffmpeg.org/download.html)

## 🚀 Usage

### Basic Usage

1. **Place your Japanese audio file** in the project directory
2. **Edit the input filename** in `audioSub.py`:
   ```python
   input_video = "your_audio_file.m4a" 
   output_video = "your_audio_file_with_subs.mp4"  
   ```
3. **Run the script:**
   ```bash
   python audioSub.py
   ```

### Supported Input Formats
- M4A, MP3, WAV, FLAC, MP4, AVI, MOV
- Any format supported by FFmpeg

## Acknowledgments

- [OpenAI Whisper](https://github.com/openai/whisper) - AI transcription and translation
- [FFmpeg](https://ffmpeg.org/) - Video processing
- [ffmpeg-python](https://github.com/kkroening/ffmpeg-python) - Python FFmpeg wrapper

