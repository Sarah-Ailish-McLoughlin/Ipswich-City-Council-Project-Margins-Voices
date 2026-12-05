#!/usr/bin/env python3
"""Offline resource catalogue CLI (Python standard library)."""
import argparse,hashlib,json,sys,pathlib,csv
ROOT=pathlib.Path(__file__).resolve().parent.parent

def load():return json.loads((ROOT/'manifest.json').read_text(encoding='utf-8'))['items']

def find(items,needle):
 for x in items:
  if needle in (x['id'],x.get('previous_id')):return x
 return None

def verify(items):
 errors=[];seen=set();paths=set()
 for i in items:
  key=i['id'];path=i['path']
  if key in seen:errors.append('Duplicate ID '+key)
  seen.add(key)
  if path in paths:errors.append('Duplicate asset path '+path)
  paths.add(path)
  f=ROOT/path
  if not f.is_file():errors.append('Missing asset '+path)
  elif hashlib.sha256(f.read_bytes()).hexdigest()!=i['sha256']:errors.append('Checksum mismatch '+path)
  for t in (i.get('transcript'),):
   if t and not (ROOT/t).is_file():errors.append('Missing transcript '+t)
 for file in ['START_HERE.html','README.md','RIGHTS.md','metadata/identity-registry.json','metadata/resources.jsonl']:
  if not (ROOT/file).is_file():errors.append('Missing '+file)
 if len(items)!=56:errors.append('Expected 56 resources, observed '+str(len(items)))
 print('PASS' if not errors else 'FAIL',len(items),'resources;',len(errors),'errors')
 for e in errors:print(' -',e)
 return not errors

def main():
 p=argparse.ArgumentParser(description='Offline Margins & Voices resource inventory')
 sub=p.add_subparsers(dest='command',required=True)
 sub.add_parser('list'); sub.add_parser('verify')
 show=sub.add_parser('show');show.add_argument('id')
 search=sub.add_parser('search');search.add_argument('query')
 exp=sub.add_parser('export');exp.add_argument('--format',choices=['json','jsonl','csv'],default='jsonl')
 a=p.parse_args();items=load()
 if a.command=='verify':return 0 if verify(items) else 1
 if a.command=='list':
  for i in items:print(i['id'],'|',i['title'],'|',i['path'])
 if a.command=='show':
  i=find(items,a.id)
  if not i:print('Resource not found',file=sys.stderr);return 2
  print(json.dumps(i,ensure_ascii=False,indent=2))
 if a.command=='search':
  q=a.query.casefold();matches=[]
  for i in items:
   fields=' '.join(str(i.get(k,'')) for k in ['id','previous_id','title','description','concept','objective_mapping','original_filename'])
   t=i.get('transcript')
   if t and (ROOT/t).is_file():fields+=' '+(ROOT/t).read_text(encoding='utf-8',errors='replace')
   if q in fields.casefold():matches.append(i)
  for i in matches:print(i['id'],'|',i['title'],'|',i['path'])
  print(str(len(matches))+' matches',file=sys.stderr)
 if a.command=='export':
  if a.format=='json':print(json.dumps(items,ensure_ascii=False,indent=2))
  elif a.format=='jsonl':
   for i in items:print(json.dumps(i,ensure_ascii=False))
  else:
   keys=['id','resource_type','title','path','original_filename','sha256','licence'];w=csv.DictWriter(sys.stdout,fieldnames=keys,extrasaction='ignore');w.writeheader();w.writerows(items)
 return 0
if __name__=='__main__':raise SystemExit(main())
