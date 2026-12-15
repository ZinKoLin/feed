import unittest

from app.m3u import RawChannel
from app.normalize import country_from_tvg_id, dedupe, feed_dict, to_channel


class TestNormalize(unittest.TestCase):
    def test_country_from_tvg_id(self):
        self.assertEqual(country_from_tvg_id("Foo.mm@SD"), "MM")
        self.assertEqual(country_from_tvg_id("Bar.us"), "US")
        self.assertEqual(country_from_tvg_id("NoCountry"), "")

    def test_dedupe_and_feed_shape(self):
        raw = RawChannel(name="X", url="https://e.com/x.m3u8", tvg_id="X.mm")
        ch = to_channel(raw, "test")
        self.assertEqual(ch.stream_type, "hls")
        self.assertEqual(ch.meta, "OWN FEED · test")
        self.assertEqual(len(dedupe([ch, ch])), 1)
        payload = feed_dict([ch])
        self.assertEqual(payload["countries"], [{"code": "MM", "name": "MM"}])
        self.assertEqual(payload["channels"][0]["url"], "https://e.com/x.m3u8")


if __name__ == "__main__":
    unittest.main()
