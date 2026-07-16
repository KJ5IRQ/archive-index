import json,subprocess,sys,tempfile,unittest,zipfile
from pathlib import Path
class T(unittest.TestCase):
 def test_index(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'x.zip'
   with zipfile.ZipFile(p,'w') as z:z.writestr('b',b'xx');z.writestr('a',b'x')
   r=subprocess.run([sys.executable,'archive_index.py',str(p),'--format','json'],text=True,capture_output=True);self.assertEqual(r.returncode,0);self.assertEqual([x['name'] for x in json.loads(r.stdout)['members']],['a','b'])
if __name__=='__main__':unittest.main()
