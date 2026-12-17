import re
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from contribution_city import render

class ProfileTests(unittest.TestCase):
    def test_readme_local_images(self):
        readme=(ROOT/"README.md").read_text()
        sources=re.findall(r'src="(assets/[^"]+)"',readme)
        self.assertEqual(len(sources),6)
        for src in sources:
            path=ROOT/src
            self.assertTrue(path.is_file(),src)
            tree=ET.parse(path)
            self.assertEqual(tree.getroot().tag,"{http://www.w3.org/2000/svg}svg")
            raw=path.read_text()
            self.assertNotRegex(raw,r"<(?:script|foreignObject)\b")
            self.assertNotIn("onload=",raw)
            self.assertIn("<title",raw)
            self.assertIn("<desc",raw)
            self.assertRegex(raw,r"<animate(?:Motion|Transform)?\b")
    def test_city_placeholder(self):
        svg=render(None,"R7X-adrsya")
        ET.fromstring(svg)
        self.assertIn("AWAITING SYNC",svg)
        self.assertNotIn("0 CONTRIBUTIONS",svg)
    def test_city_real_shape(self):
        fixture={"totalContributions":8,"weeks":[{"contributionDays":[
            {"date":"2026-12-13","weekday":0,"contributionCount":0},
            {"date":"2026-12-14","weekday":1,"contributionCount":3},
            {"date":"2026-12-15","weekday":2,"contributionCount":5}]}]}
        svg=render(fixture,"R7X-adrsya")
        root=ET.fromstring(svg)
        self.assertIn("8 CONTRIBUTIONS",svg)
        self.assertIn("2026-12-14: 3 contributions",svg)
        self.assertEqual(len(root.findall(".//{http://www.w3.org/2000/svg}polygon")),9)
    def test_city_escape(self):
        ET.fromstring(render(None,"<fake&user>"))

if __name__=="__main__":
    unittest.main()
