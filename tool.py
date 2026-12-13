# Created and owned by Shoukhin.
import argparse,json
from pathlib import Path
from core import run,analyze
def main():
    p=argparse.ArgumentParser();p.add_argument("input");p.add_argument("--media");p.add_argument("--ffprobe");p.add_argument("--ffmpeg");a=p.parse_args()
    try:
        with Path(a.input).open("rb") as f:b=f.read(2097153)
        if len(b)>2097152:raise ValueError("input limit")
        d=json.loads(b.decode("utf-8"));print(json.dumps(analyze(d,a.media,a.ffprobe,a.ffmpeg) if a.media and a.ffprobe and a.ffmpeg else run(d),indent=2,allow_nan=False))
    except Exception:p.error("request refused or incomplete; inspect local application state")
if __name__=="__main__":main()
