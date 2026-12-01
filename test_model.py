import unittest
import numpy as np
from run import simulate
class ModelTests(unittest.TestCase):
 def test_baseline(self): self.assertEqual(simulate("neu_JON_CE",0)[0],0)
 def test_ablation(self): self.assertEqual(simulate("neu_JON_CE",220,ablate=True)[0],0)
 def test_replay(self):
  a=simulate("neu_JON_CE",100);b=simulate("neu_JON_CE",100);self.assertEqual(a[0],b[0]);np.testing.assert_array_equal(a[1],b[1]);self.assertTrue(np.isfinite(a[1]).all())
 def test_invalid(self):
  with self.assertRaises(ValueError):simulate("neu_JON_CE",float("nan"))
if __name__=="__main__":unittest.main()
