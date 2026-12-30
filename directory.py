"""Build a public episode directory. Only store show IDs, episode IDs and titles."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from urllib.request import Request, urlopen
from html import unescape
import json, re, time

def read_show(pid):
    if not re.fullmatch('[a-f0-9]{24}', pid):
        return {}
    time.sleep(0.6)
    try:
        url = 'https://www.xiaoyuzhoufm.com/podcast/' + pid
        with urlopen(Request(url,headers={'User-Agent':'WhatPodcastDirectory/1.0 (+https://github.com/Magnolia-0909/what)'}),timeout=8) as res:
            page = res.read(4000000).decode()
        result = {}
        state = re.search(r'<script[^>]*id="__NEXT_DATA__"[^>]*>(.*?)</script>',page,re.S)
        def collect(obj):
            if isinstance(obj,list):
                for item in obj:
                    collect(item)
            elif isinstance(obj,dict):
                if obj.get('pid') == pid and re.fullmatch('[a-f0-9]{24}',str(obj.get('eid'))) and isinstance(obj.get('title'),str):
                    result[obj['eid']] = obj['title'][:240]
                for item in obj.values():
                    collect(item)
        if state:
            collect(json.loads(state[1]))
        if not result:
            for eid,body in re.findall(r'<a[^>]*href="/episode/([0-9a-f]{24})"[^>]*>(.*?)</a>',page,re.S):
                h = re.search(r'<h[1-6][^>]*>(.*?)</h[1-6]>',body,re.S)
                if h:
                    result[eid] = unescape(re.sub('<[^>]*>','',h[1])).strip()[:240]
        return result
    except Exception as exc:
        print(pid,type(exc).__name__,str(exc)[:80])
        return {}

if __name__ == '__main__':
    ids = json.loads(Path('index.html').read_text().split('const xyzShows=')[1].splitlines()[0])
    with ThreadPoolExecutor(3) as workers:
        directory = dict(zip(ids.values(),workers.map(read_show,ids.values())))
    print('Indexed',sum(map(len,directory.values())),'episodes across',sum(bool(x) for x in directory.values()),'shows')
    Path('episodes.json').write_text(json.dumps(directory,ensure_ascii=False))
