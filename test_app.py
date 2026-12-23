import unittest, app
class Tests(unittest.TestCase):
    def test_schema(self):
        schema={"linear":float,"angular":float}
        self.assertEqual(app.validate({"linear":1.0,"angular":0.2},schema),{"unknown":[],"missing":[],"wrong_type":[]})
        self.assertEqual(app.validate({"linear":1,"extra":True},schema),{"unknown":["extra"],"missing":["angular"],"wrong_type":["linear"]})
if __name__=="__main__": unittest.main()
