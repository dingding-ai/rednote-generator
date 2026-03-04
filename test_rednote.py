#!/usr/bin/env python3
import os
import sys

# 添加当前目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入小红书文案生成器模块
from rednote_agent import generate_rednote, format_rednote_for_markdown

if __name__ == "__main__":
    # 检查是否设置了DEEPSEEK_API_KEY环境变量
    if "DEEPSEEK_API_KEY" not in os.environ:
        print("错误：请设置DEEPSEEK_API_KEY环境变量")
        print("例如：export DEEPSEEK_API_KEY=your_api_key")
        sys.exit(1)
    
    # 测试案例 1: 深海蓝藻保湿面膜
    product_name_1 = "深海蓝藻保湿面膜"
    tone_style_1 = "活泼甜美"
    result_1 = generate_rednote(product_name_1, tone_style_1)
    
    print("\n--- 生成的文案 1 ---")
    print(result_1)
    
    # 格式化输出
    markdown_note = format_rednote_for_markdown(result_1)
    print("\n--- 格式化后的小红书文案 (Markdown) ---")
    print(markdown_note)
    
    # 测试案例 2: 美白精华
    product_name_2 = "美白精华"
    tone_style_2 = "知性温柔"
    result_2 = generate_rednote(product_name_2, tone_style_2)
    
    print("\n--- 生成的文案 2 ---")
    print(result_2)
    
    # 格式化输出
    markdown_note_2 = format_rednote_for_markdown(result_2)
    print("\n--- 格式化后的小红书文案 2 (Markdown) ---")
    print(markdown_note_2)
