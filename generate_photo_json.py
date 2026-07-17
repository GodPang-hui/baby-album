import os
import re
import json
from datetime import datetime


# 图片目录
PHOTO_DIR = "./photos"

# 输出文件
OUTPUT_FILE = "photos.json"


# 支持的图片格式
IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp"
}


def parse_photo_name(filename):
    """
    解析图片名称

    示例:
    6月10日第一次见面.jpg

    返回:
    {
        title:
        desc:
        date:
    }
    """

    name, ext = os.path.splitext(filename)


    # 匹配 月 日
    match = re.match(r"(\d+)月(\d+)日(.*)", name)


    if not match:
        return None


    month = int(match.group(1))
    day = int(match.group(2))

    desc = match.group(3).strip()


    # 如果没有描述
    if not desc:
        desc = "照片"


    # 当前年份
    year = datetime.now().year


    date = f"{year}-{month:02d}-{day:02d}"


    title = f"{month}月{day}日 · {desc}"


    return {
        "title": title,
        "desc": desc,
        "date": date
    }



def generate_json():

    photos = []


    for filename in os.listdir(PHOTO_DIR):

        ext = os.path.splitext(filename)[1].lower()

        if ext not in IMAGE_EXTENSIONS:
            continue


        result = parse_photo_name(filename)


        if not result:
            print(f"跳过无法解析文件: {filename}")
            continue


        item = {
            "src": f"./photos/{filename}",
            "title": result["title"],
            "desc": result["desc"],
            "date": result["date"],
            "tag": "日常",
            "category": "daily"
        }


        photos.append(item)



    # 按日期排序
    photos.sort(
        key=lambda x: x["date"]
    )


    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            photos,
            f,
            ensure_ascii=False,
            indent=4
        )


    print(
        f"生成成功: {OUTPUT_FILE}"
    )
    print(
        f"共生成 {len(photos)} 条照片记录"
    )



if __name__ == "__main__":
    generate_json()