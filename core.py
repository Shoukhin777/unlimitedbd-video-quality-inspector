# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def project(app):
    pm=app.GetProjectManager();p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no active project")
    return p
import subprocess
def scalar(v,lo,hi):
    if type(v) not in (int,float) or not math.isfinite(v) or not lo<=v<=hi:raise ValueError("invalid numeric value")
    return float(v)
def run(d):
    w=integer(d["width"],1,7680);h=integer(d["height"],1,4320);duration=scalar(d["expected_seconds"],0.1,120);tol=scalar(d["tolerance_seconds"],0,5);required=d["require_audio"]
    if type(required) is not bool:raise ValueError("audio requirement")
    x=d["observed"];ow=integer(x["width"],1,7680);oh=integer(x["height"],1,4320);t=scalar(x["seconds"],0.01,120);audio=x["has_audio"]
    if type(audio) is not bool:raise ValueError("audio flag")
    f=integer(x["freeze_events"],0,10000);s=integer(x["silence_events"],0,10000);issues=[]
    if (w,h)!=(ow,oh):issues.append("dimension_mismatch")
    if abs(duration-t)>tol:issues.append("duration_mismatch")
    if required and not audio:issues.append("audio_missing")
    return {"format_pass":not issues,"issues":issues,"freeze_events":f,"silence_events":s,"manual_review":bool(issues or f or s),"aesthetic_verified":False}
def exe(path,n):
    p=Path(path).resolve(strict=True)
    if not p.is_file() or p.name.lower() not in (n,n+".exe"):raise ValueError("trusted executable required")
    return str(p)
def analyze(d,media,ffprobe,ffmpeg):
    p=Path(media).resolve(strict=True);probe=exe(ffprobe,"ffprobe");ff=exe(ffmpeg,"ffmpeg")
    if not p.is_file() or p.suffix.lower() not in (".mp4",".mov") or not 1<=p.stat().st_size<=512*1024**2:raise ValueError("bounded local video required")
    z=subprocess.run([probe,"-v","error","-show_entries","format=duration:stream=codec_type,width,height","-of","json",str(p)],capture_output=True,check=True,timeout=15)
    if len(z.stdout)>262144:raise ValueError("probe output limit")
    info=json.loads(z.stdout);videos=[x for x in info["streams"] if x["codec_type"]=="video"]
    if len(videos)!=1:raise ValueError("one video stream required")
    v=videos[0];duration=scalar(float(info["format"]["duration"]),0.01,120);audio=any(x["codec_type"]=="audio" for x in info["streams"])
    def measure(args,pattern):
        r=subprocess.run([ff,"-nostdin","-hide_banner","-loglevel","info","-threads","2","-i",str(p),"-t",str(duration),*args,"-f","null","-"],capture_output=True,check=True,timeout=120)
        if len(r.stderr)>4*1024**2:raise ValueError("analysis output limit")
        return len(re.findall(pattern,r.stderr.decode("utf-8",errors="replace")))
    f=measure(["-an","-vf","scale=640:-2,freezedetect=n=0.003:d=0.5"],r"freeze_start:")
    s=measure(["-vn","-af","silencedetect=n=-50dB:d=0.5"],r"silence_start:") if audio else 0
    return run(dict(d,observed={"width":v["width"],"height":v["height"],"seconds":duration,"has_audio":audio,"freeze_events":f,"silence_events":s}))
