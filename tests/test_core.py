import unittest
from robot_episode_channel_coverage import run
fixture = {'required': ['depth', 'rgb'], 'episodes': [{'id': 'a', 'counts': {'rgb': 0, 'pose': 5}}]}
class DomainTests(unittest.TestCase):
    def test_domain_result(self):
        self.assertEqual(run(fixture), {'episodes': [{'id': 'a', 'missing': ['depth'], 'explicit_empty': ['rgb'], 'extra': ['pose']}]})
    
    def test_empty_requirements_remain_an_explicit_policy(self):
        self.assertEqual(run({"required":[],"episodes":[{"id":"a","counts":{"x":2}}]})["episodes"][0]["extra"],["x"])
