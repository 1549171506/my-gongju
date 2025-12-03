def split_txt(input_file, chunk_size=10000):
    # 读取整个文本
    with open(input_file, "r", encoding="utf-8") as f:
        text = f.read()

    total_len = len(text)
    part = 1
    start = 0

    while start < total_len:
        end = start + chunk_size
        chunk = text[start:end]

        output_file = f"{input_file}_part_{part}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(chunk)

        print(f"生成：{output_file}")
        part += 1
        start = end

    print("分割完成！")


# 示例用法
if __name__ == "__main__":
    split_txt("C:\DDDDDDDDDD\电子书\百年孤独.txt", chunk_size=1000)
