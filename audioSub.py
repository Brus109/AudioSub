import whisper
import math
import ffmpeg


def transcribe(audio):
    model = whisper.load_model("small", download_root="./whisper_models")
    result = model.transcribe(audio, task="translate", language="ja")
    return result


def format_time(seconds):
    hours = math.floor(seconds / 3600)
    seconds %= 3600
    minutes = math.floor(seconds/60)
    seconds %= 60
    milliseconds = round((seconds - math.floor(seconds)) * 1000)
    seconds = math.floor(seconds)
    formatted_time = f"{hours:02d}:{minutes:02d}:{seconds:02d},{milliseconds:03d}"

    return formatted_time

def generate_subtitle_file(segments):

    subtitle_file = "english_subtitles.srt"
    text = ""
    for index, segment in enumerate (segments):
        segment_start = format_time(segment['start'])
        segment_end = format_time(segment['end'])
        text += f"{str(index+1)} \n"
        text += f"{segment_start} --> {segment_end} \n"
        text += f"{segment['text']} \n"
        text += "\n"

    f = open(subtitle_file, "w", encoding="utf-8")
    f.write(text)
    f.close()

    return subtitle_file

def add_subtitles(video_input_path, video_output_path, srt_path):
    try:
        (
            ffmpeg
            .input('color=c=black:s=1280x720:r=30', f='lavfi')
            .output(
                ffmpeg.input(video_input_path)['a'],
                video_output_path,
                vf=f"subtitles={srt_path}:force_style='FontName=Arial,FontSize=24'",
                **{'c:v': 'libx264', 'preset': 'veryfast', 'crf': '23', 'c:a': 'aac', 'b:a': '192k'},
                t=ffmpeg.probe(video_input_path)['format']['duration']
            )
            .overwrite_output()
            .run(quiet=False)
        )
        print(f"Video created successfully: {video_output_path}")
    except Exception as e:
        print(f"Error creating video: {e}")

def main(video_input_path, video_output_path):
    audioToText = transcribe(video_input_path)
    str_path = generate_subtitle_file(audioToText['segments'])
    add_subtitles(video_input_path, video_output_path, str_path)

if __name__ == "__main__":
    input_video = "RJ01358628.m4a"  
    output_video = "RJ01358628_with_subs.mp4"   
    main(input_video, output_video)
