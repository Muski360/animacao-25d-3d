"""Regressão local, sem rede e sem Blender. Executar no Python do projeto."""
from project import BASE,load,validate,init
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
class Tests(unittest.TestCase):
 def setUp(self):
  self.x=load(BASE/'assets/project.json')
  self.s=self.x['shots'][0]
 def multiple(self,n):
  data=self.x
  data['frames']=240*n
  for i in range(1,n):
   s=deepcopy(self.s)
   s.update(id=f'S{i+1:03d}',first=i*240+1,last=(i+1)*240,beats=[dict(at=i*8+.1,action='observa')])
   s['in']=deepcopy(self.s['out'])
   data['shots'].append(s)
 def test_long(self):
  self.multiple(60)
  t=validate(self.x)
  self.assertEqual((t['seconds'],t['frames'],len(t['jobs'])),(480,14400,120))
  self.assertEqual(t['jobs'][0]['beats'][0]['frame'],14)
 def test_continuity(self):
  self.multiple(2)
  self.x['shots'][1]['in']['biscoito']='no chão'
  with self.assertRaisesRegex(ValueError,'continuity'):validate(self.x)
  self.x['shots'][1]['changes']={'biscoito':'Cai durante elipse'}
  validate(self.x)
 def test_gap(self):
  self.s['first']=2
  with self.assertRaisesRegex(ValueError,'gap'):validate(self.x)
 def test_duplicate(self):
  self.multiple(2)
  self.x['shots'][1]['id']=self.s['id']
  with self.assertRaisesRegex(ValueError,'duplicate'):validate(self.x)
 def test_format(self):
  self.s['cameras'].pop('H')
  with self.assertRaisesRegex(ValueError,'camera'):validate(self.x)
 def test_mark(self):
  self.s['beats'][0]['offset']=9
  with self.assertRaisesRegex(ValueError,'outside'):validate(self.x)
 def test_asset(self):
  self.s['assets'].append('desconhecido')
  with self.assertRaisesRegex(ValueError,'asset'):validate(self.x)
 def test_init(self):
  with TemporaryDirectory() as d:
   for mode in ('all','web','blender'):
    target=Path(d)/mode
    init(target,mode)
    self.assertEqual((target/'Web/src/Palco.tsx').exists(),mode!='blender')
    self.assertEqual((target/'cases/pupito3.py').exists(),mode!='web')
    with self.assertRaises(FileExistsError):init(target,mode)
if __name__=='__main__':unittest.main(verbosity=2)
