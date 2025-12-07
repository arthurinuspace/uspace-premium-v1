#!/usr/bin/env python3
"""
USPACE Premium 素材轉換工具

功能：
1. 將 PNG 圖標轉換為 SVG（向量化）
2. 將大型 PNG 背景圖壓縮為 WebP 格式
"""

import os
import sys
from pathlib import Path
from PIL import Image
import cv2
import numpy as np
import svgwrite

# 設定路徑
SOURCE_DIR = Path("Website_Assets")
OUTPUT_SVG_DIR = Path("converted_assets/svg")
OUTPUT_WEBP_DIR = Path("converted_assets/webp")

# 需要轉換為 SVG 的圖標（較小的檔案）
ICONS_TO_SVG = [
    "Invitation.png",
    "Date.png",
    "Location.png",
    "RSVP.png",
    "二.png",
    "BU_UDRIVE.png",
    "BU_USPACE.png",
    "BU_UGO.png",
    "BU_UCARE.png",
    "BU_UCHARGING.png",
    "BU_UWASH.png",
]

# 需要轉換為 WebP 的大圖（背景、照片）
IMAGES_TO_WEBP = [
    "BG.png",
    "Premium_Keyvisual.png",
    "USPACE LOGO.png",
    "Premium Badge.png",
    "Allen_Signature.png",
]


def create_output_dirs():
    """建立輸出資料夾"""
    OUTPUT_SVG_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_WEBP_DIR.mkdir(parents=True, exist_ok=True)
    print(f"✓ 建立輸出資料夾：")
    print(f"  - {OUTPUT_SVG_DIR}")
    print(f"  - {OUTPUT_WEBP_DIR}")


def png_to_svg_traced(png_path, svg_path, simplify=True):
    """
    將 PNG 轉換為 SVG（使用輪廓追蹤）

    Args:
        png_path: PNG 輸入路徑
        svg_path: SVG 輸出路徑
        simplify: 是否簡化輪廓
    """
    # 讀取圖片
    img = cv2.imread(str(png_path), cv2.IMREAD_UNCHANGED)

    if img is None:
        print(f"✗ 無法讀取圖片：{png_path}")
        return False

    # 處理透明度
    if img.shape[2] == 4:  # RGBA
        alpha = img[:, :, 3]
        # 將透明區域設為白色
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        img_rgb[alpha == 0] = [255, 255, 255]
    else:
        img_rgb = img

    # 轉為灰階
    gray = cv2.cvtColor(img_rgb, cv2.COLOR_BGR2GRAY)

    # 二值化（Otsu's method）
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # 尋找輪廓
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    if not contours:
        print(f"✗ 未找到輪廓：{png_path}")
        return False

    # 建立 SVG
    height, width = img.shape[:2]
    dwg = svgwrite.Drawing(str(svg_path), size=(width, height))

    # 繪製輪廓
    for contour in contours:
        if simplify:
            # 簡化輪廓（減少點數）
            epsilon = 0.01 * cv2.arcLength(contour, True)
            contour = cv2.approxPolyDP(contour, epsilon, True)

        # 轉換為 SVG path 格式
        points = contour.squeeze().tolist()

        if len(points) < 3:  # 跳過太小的輪廓
            continue

        # 確保 points 是二維列表
        if isinstance(points[0], int):
            points = [points]

        # 建立 path
        path_data = f"M {points[0][0]},{points[0][1]} "
        for point in points[1:]:
            path_data += f"L {point[0]},{point[1]} "
        path_data += "Z"

        dwg.add(dwg.path(
            d=path_data,
            fill='black',
            stroke='none'
        ))

    dwg.save()
    return True


def png_to_svg_simple(png_path, svg_path):
    """
    簡單的 PNG 轉 SVG（將 PNG 嵌入 SVG）
    適用於複雜的漸層圖標

    Args:
        png_path: PNG 輸入路徑
        svg_path: SVG 輸出路徑
    """
    img = Image.open(png_path)
    width, height = img.size

    # 建立 SVG 並嵌入 PNG（作為 base64）
    import base64
    from io import BytesIO

    buffered = BytesIO()
    img.save(buffered, format="PNG")
    img_base64 = base64.b64encode(buffered.getvalue()).decode()

    dwg = svgwrite.Drawing(str(svg_path), size=(width, height))
    dwg.add(dwg.image(
        href=f"data:image/png;base64,{img_base64}",
        insert=(0, 0),
        size=(width, height)
    ))
    dwg.save()
    return True


def png_to_webp(png_path, webp_path, quality=85):
    """
    將 PNG 轉換為 WebP（壓縮格式）

    Args:
        png_path: PNG 輸入路徑
        webp_path: WebP 輸出路徑
        quality: 壓縮品質 (0-100)，85 為高品質壓縮
    """
    try:
        img = Image.open(png_path)

        # 保留透明度
        if img.mode in ('RGBA', 'LA'):
            img.save(webp_path, 'WEBP', quality=quality, method=6)
        else:
            img.save(webp_path, 'WEBP', quality=quality, method=6)

        # 計算壓縮率
        original_size = os.path.getsize(png_path)
        compressed_size = os.path.getsize(webp_path)
        ratio = (1 - compressed_size / original_size) * 100

        return True, ratio
    except Exception as e:
        print(f"✗ 轉換失敗：{e}")
        return False, 0


def convert_icons_to_svg():
    """轉換圖標為 SVG"""
    print("\n" + "="*60)
    print("開始轉換圖標為 SVG")
    print("="*60)

    success_count = 0
    failed_count = 0

    for icon_name in ICONS_TO_SVG:
        png_path = SOURCE_DIR / icon_name
        svg_name = icon_name.replace('.png', '.svg').replace(' ', '_')
        svg_path = OUTPUT_SVG_DIR / svg_name

        if not png_path.exists():
            print(f"⚠ 檔案不存在：{icon_name}")
            failed_count += 1
            continue

        print(f"\n處理：{icon_name}")

        # 先嘗試輪廓追蹤法（適合簡單圖標）
        try:
            if png_to_svg_traced(png_path, svg_path, simplify=True):
                print(f"✓ 成功（輪廓追蹤）：{svg_name}")
                success_count += 1
            else:
                # 失敗則使用嵌入法
                print(f"  → 改用嵌入法...")
                if png_to_svg_simple(png_path, svg_path):
                    print(f"✓ 成功（PNG 嵌入）：{svg_name}")
                    success_count += 1
                else:
                    print(f"✗ 轉換失敗：{icon_name}")
                    failed_count += 1
        except Exception as e:
            print(f"✗ 發生錯誤：{e}")
            # 嘗試嵌入法作為後備
            try:
                if png_to_svg_simple(png_path, svg_path):
                    print(f"✓ 成功（PNG 嵌入）：{svg_name}")
                    success_count += 1
                else:
                    failed_count += 1
            except:
                failed_count += 1

    print("\n" + "-"*60)
    print(f"SVG 轉換完成：成功 {success_count} 個，失敗 {failed_count} 個")
    print("-"*60)


def convert_images_to_webp():
    """轉換大圖為 WebP"""
    print("\n" + "="*60)
    print("開始轉換圖片為 WebP")
    print("="*60)

    success_count = 0
    failed_count = 0
    total_original_size = 0
    total_compressed_size = 0

    for image_name in IMAGES_TO_WEBP:
        png_path = SOURCE_DIR / image_name
        webp_name = image_name.replace('.png', '.webp').replace(' ', '_')
        webp_path = OUTPUT_WEBP_DIR / webp_name

        if not png_path.exists():
            print(f"⚠ 檔案不存在：{image_name}")
            failed_count += 1
            continue

        print(f"\n處理：{image_name}")

        # 根據檔案大小選擇品質
        file_size_mb = os.path.getsize(png_path) / (1024 * 1024)
        if file_size_mb > 1:
            quality = 80  # 大檔案用較低品質
            print(f"  檔案大小：{file_size_mb:.2f} MB（使用品質 80）")
        else:
            quality = 90  # 小檔案用較高品質
            print(f"  檔案大小：{file_size_mb:.2f} MB（使用品質 90）")

        success, ratio = png_to_webp(png_path, webp_path, quality=quality)

        if success:
            original_size = os.path.getsize(png_path)
            compressed_size = os.path.getsize(webp_path)
            total_original_size += original_size
            total_compressed_size += compressed_size

            print(f"✓ 成功：{webp_name}")
            print(f"  原始大小：{original_size / 1024:.2f} KB")
            print(f"  壓縮後：{compressed_size / 1024:.2f} KB")
            print(f"  壓縮率：{ratio:.1f}%")
            success_count += 1
        else:
            print(f"✗ 轉換失敗：{image_name}")
            failed_count += 1

    print("\n" + "-"*60)
    print(f"WebP 轉換完成：成功 {success_count} 個，失敗 {failed_count} 個")
    if total_original_size > 0:
        total_ratio = (1 - total_compressed_size / total_original_size) * 100
        print(f"總壓縮率：{total_ratio:.1f}%")
        print(f"節省空間：{(total_original_size - total_compressed_size) / (1024*1024):.2f} MB")
    print("-"*60)


def main():
    """主程式"""
    print("\n" + "="*60)
    print("USPACE Premium 素材轉換工具")
    print("="*60)

    # 檢查來源資料夾
    if not SOURCE_DIR.exists():
        print(f"✗ 錯誤：找不到來源資料夾 {SOURCE_DIR}")
        sys.exit(1)

    # 建立輸出資料夾
    create_output_dirs()

    # 執行轉換
    convert_icons_to_svg()
    convert_images_to_webp()

    # 完成
    print("\n" + "="*60)
    print("✓ 所有轉換已完成！")
    print("="*60)
    print(f"\n輸出位置：")
    print(f"  SVG 檔案：{OUTPUT_SVG_DIR.absolute()}")
    print(f"  WebP 檔案：{OUTPUT_WEBP_DIR.absolute()}")
    print("\n建議：")
    print("  1. 檢查 SVG 圖標是否正確（特別是複雜圖標）")
    print("  2. 複雜圖標可能需要用專業工具（如 Adobe Illustrator）手動處理")
    print("  3. WebP 圖片可在瀏覽器中測試顯示效果")
    print("  4. Logo 和複雜圖形建議由設計師提供原始 SVG 檔案\n")


if __name__ == "__main__":
    main()
