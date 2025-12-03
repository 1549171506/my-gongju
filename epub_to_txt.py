import zipfile
import os
from bs4 import BeautifulSoup
import re

def epub_to_txt(epub_path, txt_path):
    # 解压 epub
    with zipfile.ZipFile(epub_path, 'r') as z:
        file_list = z.namelist()

        # 找到 container.xml
        container_path = "META-INF/container.xml"
        container_xml = z.read(container_path).decode("utf-8")
        soup = BeautifulSoup(container_xml, "xml")
        rootfile = soup.find("rootfile")["full-path"]

        # 读取 content.opf
        opf_xml = z.read(rootfile).decode("utf-8")
        opf_dir = os.path.dirname(rootfile)
        soup = BeautifulSoup(opf_xml, "xml")

        # 获取 spine 序列
        spine_ids = [item["idref"] for item in soup.find("spine").find_all("itemref")]

        # 获取 manifest（id → href）
        manifest = {item["id"]: item["href"] for item in soup.find_all("item")}

        all_text = []

        for idref in spine_ids:
            if idref not in manifest:
                continue

            href = manifest[idref]
            chapter_path = os.path.join(opf_dir, href).replace("\\", "/")

            # 只读 html / xhtml
            if not (chapter_path.endswith(".html") or chapter_path.endswith(".xhtml")):
                continue

            try:
                data = z.read(chapter_path).decode("utf-8", errors="ignore")
            except:
                continue

            chapter_soup = BeautifulSoup(data, "html.parser")
            # 获取文本并清理多余空行
            text = chapter_soup.get_text("\n")
            text = re.sub(r"\n\s*\n", "\n\n", text).strip()
            all_text.append(text)

        # 保存 txt
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write("\n\n".join(all_text))

    print(f"转换完成！已保存到：{txt_path}")


# 示例使用
if __name__ == "__main__":
    epub_file = "C:\DDDDDDDDDD\电子书\《百年孤独》加西亚·马尔克斯(哥伦比亚).epub"
    txt_file = "C:\DDDDDDDDDD\电子书\百年孤独.txt"
    epub_to_txt(epub_file, txt_file)