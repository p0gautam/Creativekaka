"""Local preview with clean routes and fresh assets on each reload."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
from urllib.parse import urlsplit

ROOT = Path(__file__).parent / 'senepol-media'
class PreviewHandler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,directory=str(ROOT),**kwargs)

    def end_headers(self):
        self.send_header('Cache-Control','no-store, max-age=0')
        super().end_headers()

    def do_HEAD(self):
        self.route(head=True)

    def do_GET(self):
        self.route(head=False)

    def route(self,head):
        url=urlsplit(self.path)
        aliases={'/privacy-policy.html':'/privacy-policy','/privacy-policy/':'/privacy-policy','/cookie-policy.html':'/cookie-policy','/cookie-policy/':'/cookie-policy','/terms-of-use.html':'/terms-of-use','/terms-of-use/':'/terms-of-use','/disclaimer.html':'/disclaimer','/disclaimer/':'/disclaimer','/cancellation-refund-policy.html':'/cancellation-refund-policy','/cancellation-refund-policy/':'/cancellation-refund-policy','/contact.html':'/contact','/contact/':'/contact','/about.html':'/about','/about/':'/about','/media-production.html':'/media-production','/media-production/':'/media-production','/index.html':'/','/travel.html':'/travel','/real-estate.html':'/real-estate','/travel/':'/travel','/real-estate/':'/real-estate'}
        if url.path in aliases:
            self.send_response(301)
            self.send_header('Location',aliases[url.path]+('?' + url.query if url.query else ''))
            self.send_header('Content-Length','0')
            self.end_headers()
            return
        routes={'/privacy-policy':'/privacy-policy.html','/cookie-policy':'/cookie-policy.html','/terms-of-use':'/terms-of-use.html','/disclaimer':'/disclaimer.html','/cancellation-refund-policy':'/cancellation-refund-policy.html','/contact':'/contact.html','/about':'/about.html','/media-production':'/media-production.html','/':'/index.html','/travel':'/travel.html','/real-estate':'/real-estate.html'}
        self.path=routes.get(url.path,url.path)+('?' + url.query if url.query else '')
        if head: super().do_HEAD()
        else: super().do_GET()

if __name__=='__main__':
    port=int(os.environ.get('CREATIVE_KAKA_PORT','3001'))
    print(f'Creative Kaka preview: http://127.0.0.1:{port}/',flush=True)
    ThreadingHTTPServer(('127.0.0.1',port),PreviewHandler).serve_forever()
