import unittest

from app.m3u import parse_m3u

SAMPLE = """#EXTM3U
#EXTINF:-1 tvg-id="AOne.mm" group-title="Myanmar",Channel A
https://example.com/a.m3u8
#EXTINF:-1 group-title="Sports",Channel B
#EXTVLCOPT:http-user-agent=UA/2.0
#EXTVLCOPT:http-referrer=https://example.com/
https://example.com/b
"""


class TestParseM3u(unittest.TestCase):
    def test_two_channels(self):
        raws = parse_m3u(SAMPLE)
        self.assertEqual(len(raws), 2)
        self.assertEqual(raws[0].name, "Channel A")
        self.assertEqual(raws[0].tvg_id, "AOne.mm")
        self.assertEqual(raws[1].headers["http-user-agent"], "UA/2.0")
        self.assertEqual(raws[1].headers["http-referrer"], "https://example.com/")
        self.assertEqual(raws[1].url, "https://example.com/b")


if __name__ == "__main__":
    unittest.main()
