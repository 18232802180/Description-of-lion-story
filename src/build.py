# -*- coding: utf-8 -*-
"""把小狮子奇妙屋介绍页的截图内联进模板，生成单文件 HTML。

用法（在任意目录执行均可）:
    python src/build.py

输入:  src/intro_template.html  (含 {{IMG:name}} 占位符)
素材:  assets/<name>.jpg
输出:  项目根目录 / 小狮子奇妙屋-产品介绍.html
"""
import base64
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMPLATE = os.path.join(ROOT, "src", "intro_template.html")
ASSETS = os.path.join(ROOT, "assets")
OUTPUT = os.path.join(ROOT, "小狮子奇妙屋-产品介绍.html")


def inline_image(match):
    name = match.group(1)
    path = os.path.join(ASSETS, name + ".jpg")
    with open(path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode("ascii")
    return "data:image/jpeg;base64," + encoded


def main():
    with open(TEMPLATE, encoding="utf-8") as f:
        html = f.read()
    html = re.sub(r"\{\{IMG:(\w+)\}\}", inline_image, html)
    with open(OUTPUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("built:", OUTPUT)
    print("size: %.0f KB" % (os.path.getsize(OUTPUT) / 1024))


if __name__ == "__main__":
    main()
