from pathlib import Path
import sys
import unittest
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from causalai.data_service import load_demo_dataset, profile_dataset, dataframe_sha256
from causalai.anomaly import run_isolation_forest
from causalai.reporting import build_report

class CausalAITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.frame=load_demo_dataset(ROOT)
    def test_demo_dataset_loads(self):
        self.assertGreater(len(self.frame),100)
        self.assertIn('machine_temp_c',self.frame.columns)
    def test_profile(self):
        p=profile_dataset(self.frame)
        self.assertEqual(p['rows'],len(self.frame))
        self.assertGreater(p['columns'],1)
    def test_hash_is_deterministic(self):
        self.assertEqual(dataframe_sha256(self.frame),dataframe_sha256(self.frame.copy()))
    def test_anomaly_pipeline(self):
        result,config=run_isolation_forest(self.frame,0.04,42)
        self.assertIn('anomaly_flag',result)
        self.assertIn('anomaly_score',result)
        self.assertGreater(result.anomaly_flag.sum(),0)
        self.assertEqual(config['seed'],42)
    def test_report_contains_limitations(self):
        report=build_report(self.frame,'demo.csv',dataframe_sha256(self.frame),{'algorithm':'test'})
        self.assertTrue(report['limitations'])
        self.assertIn('dataset',report)

if __name__=='__main__': unittest.main()
