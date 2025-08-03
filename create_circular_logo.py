#!/usr/bin/env python3
"""
FLUX-KREA 圆形Logo生成器
将方形logo转换为圆形，并生成多种尺寸的favicon
"""

import os
import sys
from PIL import Image, ImageDraw

def create_circular_logo(input_path, output_path, size):
    """
    创建圆形logo
    
    Args:
        input_path: 输入图片路径
        output_path: 输出图片路径  
        size: 输出尺寸 (width, height)
    """
    try:
        # 打开原始图片
        with Image.open(input_path) as img:
            # 转换为RGBA模式以支持透明度
            img = img.convert('RGBA')
            
            # 调整图片大小
            img = img.resize(size, Image.Resampling.LANCZOS)
            
            # 创建透明背景的新图片
            output = Image.new('RGBA', size, (0, 0, 0, 0))
            
            # 创建圆形蒙版
            mask = Image.new('L', size, 0)
            draw = ImageDraw.Draw(mask)
            draw.ellipse((0, 0, size[0], size[1]), fill=255)
            
            # 应用蒙版创建圆形图片
            output.paste(img, (0, 0))
            output.putalpha(mask)
            
            # 保存图片
            output.save(output_path, 'PNG')
            print(f"✅ 已生成: {output_path} ({size[0]}x{size[1]})")
            
    except Exception as e:
        print(f"❌ 生成 {output_path} 时出错: {e}")

def main():
    # 输入文件路径
    input_logo = 'favicon.png'
    
    # 检查输入文件是否存在
    if not os.path.exists(input_logo):
        print(f"❌ 错误: 找不到输入文件 {input_logo}")
        print("请确保 favicon.png 文件存在于当前目录")
        return
    
    print("🚀 开始生成FLUX-KREA圆形Logo...")
    print(f"📁 输入文件: {input_logo}")
    
    # 定义要生成的尺寸和文件名
    sizes_to_generate = [
        ((16, 16), 'favicon-16x16-circular.png'),
        ((32, 32), 'favicon-32x32-circular.png'), 
        ((64, 64), 'favicon-circular.png'),
        ((128, 128), 'logo-circular-128.png'),
        ((180, 180), 'apple-touch-icon-circular.png'),
        ((192, 192), 'android-chrome-192x192-circular.png'),
        ((512, 512), 'android-chrome-512x512-circular.png')
    ]
    
    # 生成所有尺寸的圆形logo
    for size, filename in sizes_to_generate:
        create_circular_logo(input_logo, filename, size)
    
    print("\n🎉 圆形Logo生成完成!")
    print("\n📋 生成的文件列表:")
    for size, filename in sizes_to_generate:
        if os.path.exists(filename):
            file_size = os.path.getsize(filename)
            print(f"   ✅ {filename} - {size[0]}x{size[1]} ({file_size} bytes)")
    
    print("\n💡 使用说明:")
    print("1. favicon-circular.png - 替换网站主favicon")
    print("2. favicon-16x16-circular.png - 16x16浏览器图标")
    print("3. favicon-32x32-circular.png - 32x32浏览器图标")
    print("4. apple-touch-icon-circular.png - iOS设备图标")
    print("5. android-chrome-*-circular.png - Android设备图标")

if __name__ == "__main__":
    main()