"""Teste do adaptador local. Nenhuma chamada de rede."""
import tempfile,json,unittest,hashlib
from pathlib import Path
from voice import main
from project import BASE,load
C=BASE/'assets/cases'
def checksum(p):return hashlib.sha256(p.read_bytes()).hexdigest()
class VoiceTests(unittest.TestCase):
 def setUp(self):
  self.d=tempfile.TemporaryDirectory()
  self.p=Path(self.d.name)
  self.c=load(C/'Oficina-cues.json')
  for clip in self.c['clips']:clip['file']=str(C/clip['file'])
 def tearDown(self):self.d.cleanup()
 def go(self):
  p=self.p/'input.json'
  p.write_text(json.dumps(self.c))
  main(str(p),str(self.p/'out'))
  return load(self.p/'out.json')
 def test_original(self):
  q=self.go()
  self.assertEqual(len(q['mouth']['Oficina']),240)
  self.assertIn('De novo?',(self.p/'out.srt').read_text(encoding='utf8'))
  self.assertEqual(q['corrections'][0][1],'trim_end_s')
 def test_manual(self):
  self.c['controls']={'Oficina':[dict(first=14,last=15,open=.872,round=.321)]}
  q=self.go()
  self.assertEqual(q['mouth']['Oficina'][13:15],[[.872,.321]]*2)
 def test_two_speakers(self):
  self.c['clips'][1]['actor']='B'
  q=self.go()
  self.assertTrue(any(v[0] for v in q['mouth']['B'][190:]))
  self.assertFalse(any(v[0] for v in q['mouth']['Oficina'][190:]))
 def test_overflow(self):
  self.c['clips'][0]['at']=7.95
  with self.assertRaisesRegex(ValueError,'duration'):self.go()
 def test_bad_control(self):
  self.c['controls']={'Oficina':[dict(first=0,last=1,open=0)]}
  with self.assertRaisesRegex(ValueError,'viseme'):self.go()
if __name__=='__main__':unittest.main(verbosity=2)
