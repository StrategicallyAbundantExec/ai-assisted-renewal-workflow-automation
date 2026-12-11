import unittest, datetime
from renewal_workflow import classify
class Tests(unittest.TestCase):
 def test_boundaries(self):
  today=datetime.date(2026,12,10)
  for days,expected in [(-1,'Expired'),(0,'0–30 days'),(30,'0–30 days'),(31,'31–60 days'),(60,'31–60 days'),(61,'61–90 days'),(90,'61–90 days'),(91,'90+ days')]:
   row={'status':'Open','expiry':(today+datetime.timedelta(days=days)).isoformat(),'migration':'No','etf_review':'No'}
   self.assertEqual(classify(row,today)[0],expected)
  row['expiry']=''; self.assertEqual(classify(row,today)[0],'Exception')
  row['status']='Renewed'; self.assertEqual(classify(row,today)[0],'Closed')
if __name__=='__main__': unittest.main()
