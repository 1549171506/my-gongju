from pydub import AudioSegment
import os

def merge_wavs_in_folder(folder, output_path):
    wav_files = sorted(
        [os.path.join(folder, f) for f in os.listdir(folder) if f.lower().endswith(".wav")]
    )

    if not wav_files:
        raise RuntimeError("该文件夹没有 wav 文件！")

    merged = AudioSegment.empty()

    for wav in wav_files:
        merged += AudioSegment.from_wav(wav)

    merged.export(output_path, format="wav")
    print("合并完成:", output_path)


# 使用示例
merge_wavs_in_folder(
    r"C:\DDDDDDDDDD\tts\wav_folder",
    r"C:\DDDDDDDDDD\tts\merged.wav"
)
