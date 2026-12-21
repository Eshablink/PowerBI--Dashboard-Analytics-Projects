import csv,json,sys
from pathlib import Path
source=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'reviews.csv'
with source.open(encoding='utf-8',newline='') as f:
    rows=[{'id':x['review_id'],'date':x['date'],'text':x['review_text'],'rating':int(x['rating']),'sentiment':x['sentiment'],'country':x['country'],'version':x['app_version'],'spam':x['spam_mentioned']=='Yes'} for x in csv.DictReader(f)]
assert len(rows)==1000 and len({x['id'] for x in rows})==1000
(Path(__file__).parent/'data.json').write_text(json.dumps(rows,separators=(',',':'),ensure_ascii=False),encoding='utf-8')
