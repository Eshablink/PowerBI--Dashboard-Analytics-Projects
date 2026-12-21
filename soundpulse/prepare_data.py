"""Reproducible public catalog snapshot -> compact static dashboard data."""
import argparse, csv, hashlib, json, math, pathlib, random, urllib.request
from collections import defaultdict
import numpy as np
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

URL = "https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset/resolve/c4609440b24ac4075899f6e60b33775acbe00827/dataset.csv"
SHA = "b202fa49909b2d5cef71a04b1d21243cfeb36414535f2ca9272aa646721177bd"
FEATURES = ["danceability","energy","valence","acousticness","instrumentalness","speechiness","liveness","loudness","tempo","duration_min","explicit"]
def digest(text): return hashlib.sha256(text.encode()).hexdigest()
def finite(value):
    v=float(value)
    if not math.isfinite(v): raise ValueError("not finite")
    return v
def prepare(source, destination):
    if hashlib.sha256(source.read_bytes()).hexdigest()!=SHA: raise ValueError("Source checksum mismatch")
    groups=defaultdict(list); raw=0; valid=0
    with source.open(encoding="utf-8",newline="") as f:
        for row in csv.DictReader(f):
            raw+=1
            try:
                if not all(row[k].strip() for k in ("track_id","artists","track_name","track_genre")): continue
                item={"id":row["track_id"],"track":row["track_name"],"artist":row["artists"],"lead":row["artists"].split(";")[0].strip(),
                      "genre":row["track_genre"],"popularity":int(row["popularity"]),"duration_min":round(finite(row["duration_ms"])/60000,4),
                      "explicit":int(row["explicit"].lower()=="true")}
                for feature in FEATURES[:9]: item[feature]=round(finite(row[feature]),5)
                if not (0<=item["popularity"]<=100 and item["duration_min"]>0 and all(0<=item[k]<=1 for k in FEATURES[:7])): continue
                groups[item["genre"]].append(item); valid+=1
            except (ValueError, KeyError, TypeError): continue
    # Round-robin allocation, deterministic pseudo-random order per genre; global ID dedupe.
    for genre, rows in groups.items(): rows.sort(key=lambda x:digest("soundpulse-v1|"+genre+"|"+x["id"]))
    seen=set(); cursors=defaultdict(int); chosen=[]
    for _ in range(100):
        for genre in sorted(groups):
            rows=groups[genre]
            while cursors[genre]<len(rows):
                item=rows[cursors[genre]];cursors[genre]+=1
                if item["id"] in seen: continue
                seen.add(item["id"]); chosen.append(item);break
    train=[x for x in chosen if int(digest("holdout-v1|"+x["lead"].casefold())[:8],16)%5!=0]
    test=[x for x in chosen if int(digest("holdout-v1|"+x["lead"].casefold())[:8],16)%5==0]
    assert not ({x["lead"].casefold() for x in train}&{x["lead"].casefold() for x in test})
    def matrix(rows): return np.array([[r[k] for k in FEATURES] for r in rows],dtype=float), np.array([r["popularity"] for r in rows],dtype=float)
    X,y=matrix(train);Xt,yt=matrix(test)
    model=make_pipeline(StandardScaler(),Ridge(alpha=10.0));model.fit(X,y)
    prediction=np.clip(model.predict(Xt),0,100);baseline=np.full(len(yt),y.mean())
    def metrics(p):return {"mae":round(float(mean_absolute_error(yt,p)),3),"rmse":round(float(math.sqrt(mean_squared_error(yt,p))),3),"r2":round(float(r2_score(yt,p)),4)}
    keys=["id","track","artist","lead","genre","popularity",*FEATURES]
    info={"source_rows":raw,"valid_rows":valid,"sample_rows":len(chosen),"genre_count":len({x["genre"] for x in chosen}),
          "source_url":URL,"source_sha256":SHA,"sampling":"Up to 100 unique track IDs per genre, hash-ordered round-robin; duplicate IDs removed globally.",
          "model":{"name":"Standardized ridge regression (alpha=10)","train":len(train),"test":len(test),"train_groups":len({x["lead"].casefold() for x in train}),"test_groups":len({x["lead"].casefold() for x in test}),"features":FEATURES,"baseline":metrics(baseline),"ridge":metrics(prediction),"split":"Fixed hash-based holdout of primary artist; all rows for a primary artist stay in one split. Co-artists and alternate recording IDs can still overlap.","baseline_name":"Training mean popularity","target":"Snapshot popularity (0–100); not future popularity","clipping":"Ridge predictions clipped to 0–100 before scoring"}}
    destination.mkdir(parents=True,exist_ok=True)
    (destination/"data.json").write_text(json.dumps({"meta":info,"columns":keys,"rows":[[r[k] for k in keys] for r in chosen]},separators=(",",":"),ensure_ascii=False),encoding="utf-8")
    print(json.dumps(info,indent=2))
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--source",type=pathlib.Path,default=pathlib.Path("dataset.csv"));p.add_argument("--out",type=pathlib.Path,default=pathlib.Path("soundpulse"));a=p.parse_args()
    if not a.source.exists(): urllib.request.urlretrieve(URL,a.source)
    prepare(a.source,a.out)
