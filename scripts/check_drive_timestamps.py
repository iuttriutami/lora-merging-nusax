"""Cross-check repository files against Google Drive server records (S8).
Usage (shell): python check_drive_timestamps.py --csv drive_server_timestamps.csv --root <dir> [--root <dir2> ...]
Zip files under --root are also opened (members matched by name+MD5). Exit 1 on any hash mismatch."""
import argparse, csv, hashlib, io, os, sys, zipfile
from datetime import datetime
ap=argparse.ArgumentParser()
ap.add_argument("--csv",default=None)
ap.add_argument("--root",action="append")
a,_=ap.parse_known_args()   # tolerant: works in a notebook cell and from the shell
if not a.root: a.root=["/kaggle/working","/kaggle/input"]
if not a.csv:  # auto-find the CSV (also finds uploads with a hash prefix, e.g. abc123-drive_server_timestamps.csv)
    import glob
    c=[p for r in a.root+["."] for p in glob.glob(os.path.join(r,"**","*drive_server_timestamps*.csv"),recursive=True)]
    if not c: sys.exit("drive_server_timestamps.csv not found under: "+", ".join(a.root)+" -- upload it or pass --csv PATH")
    a.csv=c[0]; print("using CSV:",a.csv)
def md5(b): return hashlib.md5(b).hexdigest()
have={}  # name -> set(md5)
for root in a.root:
    for dp,_,fs in os.walk(root):
        for f in fs:
            p=os.path.join(dp,f); b=open(p,"rb").read()
            have.setdefault(f,set()).add(md5(b))
            if f.endswith(".zip"):
                try:
                    with zipfile.ZipFile(io.BytesIO(b)) as z:
                        for m in z.namelist():
                            if not m.endswith("/"): have.setdefault(os.path.basename(m),set()).add(md5(z.read(m)))
                except zipfile.BadZipFile: pass
rows=list(csv.DictReader(open(a.csv)))
bad=0; found=0; missing=[]
for r in rows:
    h=have.get(r["name"])
    if h is None: missing.append(r["name"]); continue
    ok=r["md5Checksum"] in h; found+=ok; bad+=(not ok)
    if not ok: print("MD5 MISMATCH:",r["name"])
print(f"{found} of {len(rows)} Drive records matched by name and MD5; {bad} mismatches; {len(missing)} not present under --root")
for m in missing: print("  not present:",m)
t=lambda s:datetime.strptime(s,"%Y-%m-%dT%H:%M:%S.%fZ")
def first(n): return min(t(r["createdTime"]) for r in rows if r["name"]==n)
am,pre,res=first("amendment_A1.json"),first("preregistration_v4.json"),first("E14_nt_long.csv")
print("server created: prereg",pre,"| amendment",am,"| first corrected results",res)
print("amendment -> first corrected results:",res-am)
ck=[t(r["createdTime"]) for r in rows if "_joint_core__" in r["name"]]
if ck: print("joint-core checkpoints uploaded",min(ck),"to",max(ck),"| before results:",max(ck)<res)
print("ORDER OK (amendment before corrected results):",am<res)
if "ipykernel" not in sys.modules: sys.exit(1 if bad else 0)
