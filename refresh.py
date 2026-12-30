import json,time,urllib.request as req,xml.etree.ElementTree as ET,concurrent.futures,email.utils,threading,subprocess
feeds=[["\u5fb7\u56fd\u4e4b\u58f0","https://rss.dw.com/xml/rss-chi-all"],["BBC \u4e2d\u6587","https://feeds.bbci.co.uk/zhongwen/simp/rss.xml"],["\u4e2d\u65b0\u7f51","https://www.chinanews.com.cn/rss/world.xml"],["\u9999\u6e2f\u7535\u53f0","https://www.rthk.hk/rthk/news/rss/c_expressnews_cinternational.xml"]]
keys='\u53e4\u5df4 \u4e4c\u514b\u5170 \u4f0a\u6717 \u4ee5\u8272\u5217 \u52a0\u6c99 \u5df4\u52d2\u65af\u5766 \u9ece\u5df4\u5ae9 \u82cf\u4e39 \u53d9\u5229\u4e9a \u963f\u5bcc\u6c57 \u4e5f\u95e8 \u571f\u8033\u5176 \u6c99\u7279 \u57c3\u53ca \u4f0a\u62c9\u514b \u7ea2\u6d77 \u671d\u9c9c \u97e9\u56fd \u65e5\u672c \u53f0\u6e7e \u9999\u6e2f \u8499\u53e4 \u6cf0\u56fd \u5370\u5ea6\u5c3c\u897f\u4e9a \u8d8a\u5357 \u5370\u5ea6 \u5df4\u57fa\u65af\u5766 \u83f2\u5f8b\u5bbe \u9a6c\u6765\u897f\u4e9a \u65b0\u52a0\u5761 \u67ec\u57d4\u5be8 \u7f05\u7538 \u6fb3\u5927\u5229\u4e9a \u65b0\u897f\u5170 \u6cd5\u56fd \u82ac\u5170 \u745e\u5178 \u745e\u58eb \u632a\u5a01 \u897f\u73ed\u7259 \u610f\u5927\u5229 \u5e0c\u814a \u6ce2\u5170 \u5fb7\u56fd \u82f1\u56fd \u52a0\u62ff\u5927 \u58a8\u897f\u54e5 \u963f\u6839\u5ef7 \u667a\u5229 \u79d8\u9c81 \u54e5\u4f26\u6bd4\u4e9a \u59d4\u5185\u745e\u62c9 \u5df4\u897f \u5357\u975e \u5c3c\u65e5\u5229\u4e9a \u80af\u5c3c\u4e9a \u5317\u6781 \u6b27\u76df \u5317\u7ea6 \u8054\u5408\u56fd \u4fc4\u7f57\u65af \u7f8e\u56fd \u4e2d\u56fd \u6b27\u6d32 \u975e\u6d32 \u4e2d\u4e1c \u4eba\u5de5\u667a\u80fd \u6c14\u5019 \u80fd\u6e90 \u5973\u6027 \u79fb\u6c11 \u6559\u80b2 \u7ecf\u6d4e \u822a\u5929'.split()
def pull(pair):
 out=[]
 try:
  with req.urlopen(pair[1],timeout=8) as r:root=ET.fromstring(r.read(3000000))
  for item in root.findall('.//item'):
   title=item.findtext('title') or ''
   url=(item.findtext('link') or '').replace('http:','https:')
   at=email.utils.parsedate_to_datetime(item.findtext('pubDate')).timestamp()
   text=title.replace('\u70cf\u514b\u862d','\u4e4c\u514b\u5170').replace('\u7f8e\u570b','\u7f8e\u56fd').replace('\u4e2d\u570b','\u4e2d\u56fd').replace('\u81fa\u7063','\u53f0\u6e7e').replace('\u666e\u4eac','\u4fc4\u7f57\u65af').replace('\u7279\u6717\u666e','\u7f8e\u56fd')
   k=next((k for k in keys if k in text),None)
   if k and url.startswith('https://') and 0<=time.time()-at<259200:out.append(dict(key=k,words=[k],at=int(at*1000),title=title,kind=int('\u8de8\u5e74' in title),sources=[[pair[0],url,title]]))
 except Exception:pass
 return out
cache=None
lock=threading.Lock()
def news():
 global cache
 with lock:
  if cache and cache['updated']//86400000==int(time.time()/86400):return
  with concurrent.futures.ThreadPoolExecutor(4) as t: rows=sorted(sum(t.map(pull,feeds),[]),key=lambda r:-r['at'])
  out={}
  for row in rows:
   k=row['key']
   if k not in out:out[k]=row
   elif out[k]['sources'][0][0]!=row['sources'][0][0] and len(out[k]['sources'])==1:out[k]['sources']+=row['sources']
  if len(out)>=5 or not cache:cache=dict(items=list(out.values())[:6],updated=int(time.time()*1000))

if __name__ == '__main__':
 from pathlib import Path
 news()
 if len(cache['items']) < 5:
  raise SystemExit('Insufficient news, retaining previous edition')
 Path('news.json').write_text(json.dumps(cache,ensure_ascii=False,indent=2))
 print(len(cache['items']), 'topics')
