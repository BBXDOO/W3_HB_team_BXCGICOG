"""Read-only Git snapshot browser for Testcity."""
import argparse, json, subprocess
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, parse_qs

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
def git(*args):
    return subprocess.check_output(["git","-C",str(ROOT),*args],timeout=20)
def snapshot(ref):
    sha=git("rev-parse","--verify","--end-of-options",ref+"^{commit}").decode().strip()
    entries={}
    for row in git("ls-tree","-r","-t","-l","-z",sha).split(b"\0"):
        if not row: continue
        meta,path=row.split(b"\t",1)
        mode,kind,oid,size=meta.decode().split()
        name=path.decode("utf-8","replace")
        entries[name]={"path":name,"kind":kind,"oid":oid,"mode":mode,"size":int(size) if size!="-" else None}
    return sha,entries
def read_blob(entries,path):
    e=entries.get(path)
    if not e or e["kind"]!="blob" or e["mode"] not in ("100644","100755"): raise ValueError("Not a regular tracked file")
    if e["size"]>524288: raise ValueError("File exceeds 512 KiB")
    data=git("cat-file","blob",e["oid"])
    if b"\0" in data: raise ValueError("Binary file")
    return data.decode("utf-8")
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--ref",default="HEAD")
    p.add_argument("--port",type=int,default=8790)
    a=p.parse_args()
    sha,entries=snapshot(a.ref)
    class Handler(BaseHTTPRequestHandler):
        def send(self,data,mime,status=200):
            self.send_response(status); self.send_header("Content-Type",mime); self.send_header("Content-Length",str(len(data))); self.send_header("Cache-Control","no-store"); self.send_header("X-Content-Type-Options","nosniff"); self.end_headers(); self.wfile.write(data)
        def js(self,obj,status=200):
            self.send(json.dumps(obj,ensure_ascii=False).encode(),"application/json; charset=utf-8",status)
        def do_GET(self):
            u=urlsplit(self.path); q=parse_qs(u.query)
            if u.path in ("/","/index.html","/repository.html"):
                f=HERE/("repository.html" if u.path=="/repository.html" else "index.html")
                return self.send(f.read_bytes(),"text/html; charset=utf-8")
            if u.path=="/api/tree":
                return self.js({"revision":sha,"entries":list(entries.values())})
            if u.path=="/api/file":
                try: return self.js({"text":read_blob(entries,q.get("path",[""])[0])})
                except (ValueError,UnicodeError,subprocess.SubprocessError) as e: return self.js({"error":str(e)},400)
            self.js({"error":"Not found"},404)
    print("Testcity:",sha, "entries:",len(entries),flush=True)
    ThreadingHTTPServer(("127.0.0.1",a.port),Handler).serve_forever()
if __name__=="__main__": main()
