#!/usr/bin/env python3
"""Offline release checks: hashes, identifiers, links, ZIP-safe paths."""
import pathlib,sys,json,hashlib,urllib.parse
from html.parser import HTMLParser
ROOT=pathlib.Path(__file__).resolve().parent.parent
class LinkParser(HTMLParser):
 def __init__(self):super().__init__();self.links=[]
 def handle_starttag(self,tag,attrs):
  attrs=dict(attrs)
  for field in ('href','src'):
   if field in attrs:self.links.append(attrs[field])
def main():
 errors=[]
 m=json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))
 resources=m['items']
 if len(resources)!=56:errors.append('Unexpected resource count')
 ids=[x['id'] for x in resources]
 if len(set(ids))!=len(ids):errors.append('Duplicate resource ID')
 for i in resources:
  f=(ROOT/i['path']).resolve()
  if not f.is_relative_to(ROOT.resolve()):errors.append('Unsafe path '+i['path']);continue
  if not f.is_file():errors.append('Missing '+i['path']);continue
  if hashlib.sha256(f.read_bytes()).hexdigest()!=i['sha256']:errors.append('Wrong hash '+i['id'])
  t=i.get('transcript')
  if t and not (ROOT/t).is_file():errors.append('Missing transcript '+t)
 p=LinkParser();p.feed((ROOT/'START_HERE.html').read_text(encoding='utf-8'))
 checked=0
 for ref in p.links:
  if ref.startswith(('#','mailto:','http:','https:','data:')):continue
  path=urllib.parse.unquote(urllib.parse.urlsplit(ref).path)
  if not path:continue
  checked+=1
  if not (ROOT/path).is_file():errors.append('Broken local link: '+ref)
 for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
  sha,path=line.split('  ',1);target=ROOT/path
  if not target.is_file() or hashlib.sha256(target.read_bytes()).hexdigest()!=sha:errors.append('Checksum list mismatch '+path)
 big=[i['path'] for i in resources if (ROOT/i['path']).stat().st_size>=100_000_000]
 if big:errors.append('Over GitHub 100 MB limit: '+str(big))
 print('PREFLIGHT',('FAIL' if errors else 'PASS'),':',len(resources),'assets,',checked,'local links,',len(errors),'errors')
 for e in errors:print('ERROR:',e)
 return int(bool(errors))
if __name__=='__main__':sys.exit(main())
