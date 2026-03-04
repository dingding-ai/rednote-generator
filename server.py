#!/usr/bin/env python3
import os
import json
import http.server
import socketserver
from urllib.parse import parse_qs

# 添加当前目录到Python路径
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 导入小红书文案生成器模块
from rednote_agent import generate_rednote, format_rednote_for_markdown

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        if self.path == '/generate':
            # 解析请求体
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            post_data = post_data.decode('utf-8')
            params = parse_qs(post_data)
            
            # 获取参数
            product_name = params.get('product_name', [''])[0]
            tone_style = params.get('tone_style', ['活泼甜美'])[0]
            api_key = params.get('api_key', [''])[0]
            
            # 设置API密钥
            os.environ['DEEPSEEK_API_KEY'] = api_key
            
            try:
                # 生成文案
                result = generate_rednote(product_name, tone_style)
                
                # 格式化文案
                markdown = format_rednote_for_markdown(result)
                
                # 返回结果
                self.send_response(200)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = {
                    'success': True,
                    'content': markdown
                }
                self.wfile.write(json.dumps(response).encode('utf-8'))
                
            except Exception as e:
                # 返回错误
                self.send_response(500)
                self.send_header('Content-type', 'application/json')
                self.send_header('Access-Control-Allow-Origin', '*')
                self.end_headers()
                
                response = {
                    'success': False,
                    'error': str(e)
                }
                self.wfile.write(json.dumps(response).encode('utf-8'))
        else:
            # 处理其他请求
            super().do_GET()

def main():
    print(f"服务器启动在 http://localhost:{PORT}")
    print("请在浏览器中访问 http://localhost:8000/index.html")
    
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()

if __name__ == "__main__":
    main()
