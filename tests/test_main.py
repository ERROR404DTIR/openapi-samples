import unittest
from main import operations
class Tests(unittest.TestCase):
 def test_post_example(self):
  s={"openapi":"3.1.0","servers":[{"url":"https://x.test"}],"paths":{"/users":{"post":{"operationId":"create","requestBody":{"content":{"application/json":{"schema":{"type":"object","properties":{"name":{"type":"string"}}}}}}}}}}
  r=operations(s);self.assertIn("curl -X POST",r[0]["curl"]);self.assertIn('"name":"example"',r[0]["curl"])
 def test_path_parameter(self):
  s={"openapi":"3.0.0","paths":{"/users/{id}":{"get":{"parameters":[{"name":"id","in":"path","schema":{"type":"integer","example":7}}]}}}}
  self.assertIn("/users/7",operations(s)[0]["curl"])
 def test_rejects_swagger2(self):
  with self.assertRaises(ValueError):operations({"swagger":"2.0"})
