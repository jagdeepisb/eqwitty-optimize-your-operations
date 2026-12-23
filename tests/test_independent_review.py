import itertools
import json
import random
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from tools.pilot_bounds import compare_pairs

ROOT=Path(__file__).resolve().parents[1]

class IndependentChallenge(unittest.TestCase):
    def test_exhaustive_missing_outcome_completions(self):
        rng=random.Random(812731)
        for i in range(500):
            pairs=[]
            possible=[]
            for j in range(rng.randrange(1,5)):
                arms=[]
                for a in range(2):
                    count=[rng.randrange(0,5),rng.randrange(0,5),rng.randrange(0,4)]
                    if not sum(count): count[1]=1
                    arms.append(count)
                c,p=arms
                pair=dict(id=str(j),current=c,policy=p)
                pairs.append(pair)
                possible.append([100*(Fraction(p[0]+y,sum(p))-Fraction(c[0]+x,sum(c)))
                                 for x in range(c[2]+1) for y in range(p[2]+1)])
            hurdle=rng.randrange(-100,101)
            result,lo,hi,status=compare_pairs(dict(minimum_gain_pp=hurdle,pairs=pairs))
            for j,values in enumerate(possible):
                self.assertEqual(result[str(j)],(min(values),max(values)))
            means=[sum(s)/len(s) for s in itertools.product(*possible)]
            self.assertEqual((lo,hi),(min(means),max(means)))
            expected=('reaches' if all(x>=hurdle for x in means) else
                      'below' if all(x<hurdle for x in means) else 'depends')
            self.assertTrue(status.startswith(expected))
            reversed_pairs=[dict(id=p['id'],current=p['policy'],policy=p['current']) for p in pairs]
            self.assertEqual(compare_pairs(dict(minimum_gain_pp=0,pairs=reversed_pairs))[1:3],(-hi,-lo))

    def test_reject_duplicate_input_fields_and_unsafe_labels(self):
        raw='{"minimum_gain_pp":90,"minimum_gain_pp":0,"pairs":[{"id":"A","current":[1,1,0],"policy":[2,0,0]}]}'
        nested='{"minimum_gain_pp":0,"pairs":[{"id":"A","current":[1,1,0],"current":[0,2,0],"policy":[2,0,0]}]}'
        bad_label=json.dumps(dict(minimum_gain_pp=0,pairs=[dict(id='A\nforged output',current=[1,1,0],policy=[2,0,0])]))
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/'case.json'
            for text in (raw,nested,bad_label):
                path.write_text(text)
                proc=subprocess.run([sys.executable,str(ROOT/'tools/pilot_bounds.py'),str(path)],
                                    capture_output=True,text=True)
                self.assertEqual((proc.returncode,proc.stdout),(2,''))
                self.assertEqual(path.read_text(),text)
