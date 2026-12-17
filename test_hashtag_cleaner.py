import unittest
from hashtag_cleaner import clean_hashtags
class T(unittest.TestCase):
    def test_dedupe(self): self.assertEqual(clean_hashtags("#Python #python #Data"),["#python","#data"])
    def test_sort_limit(self): self.assertEqual(clean_hashtags("#b #a #c",True,2),["#a","#b"])
if __name__=="__main__": unittest.main()
