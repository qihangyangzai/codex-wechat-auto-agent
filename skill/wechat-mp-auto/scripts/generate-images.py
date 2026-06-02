#!/usr/bin/env python3
"""
公众号贴图生成 — EvoLink gpt-image-2

从 JSON 幻灯片定义生成图片。每次 POST 扣费，不重试。

用法:
  python3 generate-images.py --slides slides.json --output ./配图/
  python3 generate-images.py --slides slides.json --output ./配图/ --dry-run

环境变量:
  EVOLINK_API_KEY  (从运行环境读取，不要写入代码仓库)
  EVOLINK_BASE_URL (默认: https://api.evolink.ai)
"""

import argparse, json, os, sys, time
import requests

API_KEY = os.environ.get("EVOLINK_API_KEY", "")
BASE_URL = os.environ.get("EVOLINK_BASE_URL", "https://api.evolink.ai")

if not API_KEY:
    print("错误: 未设置 EVOLINK_API_KEY 环境变量", file=sys.stderr)
    sys.exit(1)

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json",
}


def load_slides(path: str) -> list[dict]:
    with open(path) as f:
        data = json.load(f)
    if not isinstance(data, list):
        print("错误: slides.json 必须是数组", file=sys.stderr)
        sys.exit(1)
    return data


def generate_one(slide: dict, output_dir: str, index: int, total: int) -> bool:
    name = slide.get("name", f"slide_{index:02d}")
    prompt = slide.get("prompt", "")
    size = slide.get("size", "3:4")
    resolution = slide.get("resolution", "2K")
    quality = slide.get("quality", "medium")

    print(f"[{index}/{total}] {name}")

    # 提交任务（扣费！）
    r = requests.post(
        f"{BASE_URL}/v1/images/generations",
        json={
            "model": "gpt-image-2",
            "prompt": prompt,
            "size": size,
            "resolution": resolution,
            "quality": quality,
            "n": 1,
        },
        headers=HEADERS,
        timeout=30,
    )

    if r.status_code != 200:
        print(f"  ✗ HTTP {r.status_code}: {r.text[:200]}")
        return False

    task = r.json()
    tid = task["id"]
    eta = task.get("task_info", {}).get("estimated_time", "?")
    print(f"  任务: {tid[-12:]} | 预计: {eta}s")

    # 轮询（免费）
    start = time.time()
    while time.time() - start < 180:
        r = requests.get(f"{BASE_URL}/v1/tasks/{tid}", headers=HEADERS, timeout=15)
        if r.status_code != 200:
            time.sleep(3)
            continue

        d = r.json()
        status = d.get("status", "")

        if status == "completed":
            url = None
            if d.get("result_data"):
                url = d["result_data"][0].get("url")
            if not url and d.get("results"):
                url = d["results"][0]
            if not url:
                print("  ✗ 无图片URL")
                return False

            img_r = requests.get(url, timeout=30)
            if img_r.status_code != 200:
                print(f"  ✗ 下载失败 HTTP {img_r.status_code}")
                return False

            path = os.path.join(output_dir, f"{name}.png")
            with open(path, "wb") as f:
                f.write(img_r.content)
            cr = d.get("usage", {}).get("credits_used", "?")
            print(f"  ✓ {len(img_r.content)/1024:.0f}KB | {cr}cr")
            return True

        elif status == "failed":
            err = d.get("error", {}).get("message", "?")
            print(f"  ✗ 失败: {err}")
            return False

        progress = d.get("progress", 0)
        elapsed = int(time.time() - start)
        print(f"  [{elapsed}s] 进度 {progress}%")
        time.sleep(5)

    print("  ✗ 超时")
    return False


def main():
    parser = argparse.ArgumentParser(description="公众号贴图生成")
    parser.add_argument("--slides", required=True, help="幻灯片 JSON 文件")
    parser.add_argument("--output", required=True, help="输出目录")
    parser.add_argument("--dry-run", action="store_true", help="仅校验不生成")
    args = parser.parse_args()

    slides = load_slides(args.slides)
    total = len(slides)
    os.makedirs(args.output, exist_ok=True)

    print("=" * 50)
    print(f"公众号贴图生成 | 共 {total} 张 | gpt-image-2")
    print(f"输出: {args.output}")
    if args.dry_run:
        print(">>> DRY RUN 模式 <<<")
    print("=" * 50)
    print()

    if args.dry_run:
        for i, s in enumerate(slides, 1):
            print(f"[{i}/{total}] {s.get('name', f'slide_{i:02d}')}")
        print(f"\n共 {total} 张，正式运行将扣除约 {total * 2.3} credits")
        return

    ok = 0
    for i, slide in enumerate(slides, 1):
        if generate_one(slide, args.output, i, total):
            ok += 1
        if i < total:
            time.sleep(2)
        print()

    print("=" * 50)
    print(f"完成: {ok}/{total} 张 → {args.output}")
    print(f"总花费: ~{ok * 2.3} credits")
    print("=" * 50)

    if ok < total:
        sys.exit(1)


if __name__ == "__main__":
    main()
