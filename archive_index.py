import argparse,json,sys,zipfile
from pathlib import Path
def main(argv=None):
 p=argparse.ArgumentParser(prog='archive-index');p.add_argument('archive');p.add_argument('--format',choices=('text','json'),default='text');a=p.parse_args(argv)
 try:
  with zipfile.ZipFile(a.archive) as z: items=sorted([{'name':x.filename,'size':x.file_size} for x in z.infolist()],key=lambda x:x['name'])
 except (OSError,zipfile.BadZipFile) as e:print(f'error: {e}',file=sys.stderr);return 2
 out={'members':items,'count':len(items),'total_size':sum(x['size'] for x in items)}
 print(json.dumps(out,sort_keys=True) if a.format=='json' else '\n'.join(f"{x['size']} {x['name']}" for x in items));return 0
if __name__=='__main__':raise SystemExit(main())
