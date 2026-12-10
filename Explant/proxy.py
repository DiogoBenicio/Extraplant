#!/usr/bin/env python3
"""
Proxy simples para contornar problemas de CORS
"""
import http.server
import socketserver
import urllib.request
import urllib.parse
import json
import socket
from urllib.error import HTTPError, URLError

class CORSProxyHandler(http.server.SimpleHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def do_POST(self):
        if self.path == '/api-proxy':
            self.handle_api_proxy()
        else:
            super().do_POST()
    
    def handle_api_proxy(self):
        try:
            # Ler o corpo da requisição
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            
            # Fazer a requisição para a API real
            api_url = "https://wmjhsuoycqmjacablbpjyyzxwq0uohnz.lambda-url.us-east-1.on.aws/"
            
            req = urllib.request.Request(
                api_url,
                data=post_data,
                headers={'Content-Type': 'application/json'}
            )
            
            try:
                with urllib.request.urlopen(req, timeout=300) as response:
                    status = response.status
                    data = response.read()
                    content_type = response.headers.get('Content-Type', 'application/json')
            except HTTPError as e:
                # A Lambda respondeu com erro: repassa status e corpo originais
                status = e.code
                data = e.read()
                content_type = e.headers.get('Content-Type', 'application/json') if e.headers else 'application/json'

            self.send_response(status)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST, GET, OPTIONS')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length', str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        except (URLError, TimeoutError, socket.timeout) as e:
            self.send_response(502)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            error_response = json.dumps({"error": f"Falha ao contatar a API: {str(e)}"})
            self.wfile.write(error_response.encode())
        except Exception as e:
            self.send_response(500)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            error_response = json.dumps({"error": f"Erro interno: {str(e)}"})
            self.wfile.write(error_response.encode())

if __name__ == "__main__":
    PORT = 8001
    with socketserver.TCPServer(("", PORT), CORSProxyHandler) as httpd:
        print(f"Proxy CORS rodando na porta {PORT}")
        print(f"Acesse: http://localhost:{PORT}")
        httpd.serve_forever()
