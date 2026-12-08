#!/usr/bin/env python3
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit
import threading, webbrowser
ROOT=Path(__file__).resolve().parent
HOST, PORT='127.0.0.1',8765
ORIGIN=f'http://{HOST}:{PORT}'
APP='/meu-treino-homologacao/'
CONTROL='/controle-homologacao/'
FILES={'index.html':'text/html; charset=utf-8','service-worker.js':'application/javascript; charset=utf-8','sw.js':'application/javascript; charset=utf-8','manifest.json':'application/manifest+json','manifest.webmanifest':'application/manifest+json','icons/icon-192-v2.png':'image/png','icons/icon-512.svg':'image/svg+xml'}
LOCK=threading.Lock()
version='oficial-1.1.52'
class Handler(BaseHTTPRequestHandler):
    def reply(self, body, mime):
        self.send_response(200)
        self.send_header('Content-Type',mime)
        self.send_header('Content-Length',str(len(body)))
        self.send_header('Cache-Control','no-store')
        self.send_header('X-Content-Type-Options','nosniff')
        self.end_headers()
        self.wfile.write(body)
    def safe_host(self):
        return self.headers.get('Host')==f'{HOST}:{PORT}'
    def do_GET(self):
        if not self.safe_host(): self.send_error(403); return
        path=urlsplit(self.path).path
        if path==CONTROL:
            with LOCK: current=version
            html=f'''<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Homologação local</title><style>body{{font:17px system-ui;max-width:660px;margin:40px auto;padding:16px;line-height:1.5}}button{{padding:12px}}</style><h1>Meu Treino — homologação local</h1><p>Versão servida: <strong>{current}</strong></p><p>Use apenas dados fictícios. O armazenamento é separado do site oficial.</p><p><a href="{APP}">Abrir aplicativo de homologação</a></p><form method="post" action="{CONTROL}ativar"><button type="submit">Disponibilizar candidata 1.1.53/v64</button></form><p>Após disponibilizar, volte ao aplicativo e confirme a atualização pela interface normal. Não limpe os dados do navegador.</p></html>'''
            self.reply(html.encode('utf-8'),'text/html; charset=utf-8'); return
        if not path.startswith(APP): self.send_error(404); return
        name=path[len(APP):] or 'index.html'
        if name not in FILES: self.send_error(404); return
        with LOCK: directory=version
        try: body=(ROOT/directory/name).read_bytes()
        except OSError: self.send_error(404); return
        self.reply(body,FILES[name])
    def do_POST(self):
        global version
        if not self.safe_host() or self.path!=CONTROL+'ativar' or self.headers.get('Origin')!=ORIGIN:
            self.send_error(403); return
        with LOCK: version='candidata-1.1.53'
        self.send_response(303)
        self.send_header('Location',CONTROL)
        self.send_header('Content-Length','0')
        self.end_headers()
if __name__=='__main__':
    server=ThreadingHTTPServer((HOST,PORT),Handler)
    link=ORIGIN+CONTROL
    print('Homologação local: '+link+' | Ctrl+C encerra.')
    webbrowser.open(link)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
