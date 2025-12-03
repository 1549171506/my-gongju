import shutil
import subprocess
import os

def convert_to_wav(input_path, output_path):
    # 确保 ffmpeg 存在
    if not shutil.which("ffmpeg"):
        raise RuntimeError("未找到 ffmpeg，请确保已安装并加入系统 PATH")

    # 创建输出目录
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    # 调 ffmpeg
    cmd = ["ffmpeg", "-y", "-i", input_path, output_path]
    subprocess.run(cmd, check=True)

    print("转换成功:", output_path)


# 使用示例
convert_to_wav(r"C:\DDDDDDDDDD\tts\mz0.m4a", r"C:\DDDDDDDDDD\tts\mz0.wav")
