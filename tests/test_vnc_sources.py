import unittest
from agents import vnc_sources as S

SLUGS = ["raindrops-on-the-window-amlapwfzyf", "a-retro-car-in-the-rain-nfstov1qtq", "majestic-bald-eagle-watching-fireworks-over-the-grand-canyon", "foggy-forest-0abc1def2g", "mountain-top-trail"]


class Sources(unittest.TestCase):
    def test_only_mixkit_and_wikimedia_even_with_keys(self):   # Pexels/Pixabay/Coverr descartados pelo dono (21/11)
        self.assertEqual(S.enabled({}), ["mixkit", "wikimedia", "nasa"])
        self.assertEqual(S.enabled({"PEXELS_API_KEY": "k", "PIXABAY_API_KEY": "k", "COVERR_API_KEY": "k"}), ["mixkit", "wikimedia", "nasa"])

    def test_nasa_entries_e_pick(self):
        j = {"collection": {"items": [
            {"href": "https://images-assets.nasa.gov/video/A b/collection.json", "data": [{"nasa_id": "A b", "title": "Earth Views from the International Space Station", "description": "camera externa"}], "links": []},
            {"href": "https://x/collection.json", "data": [{"nasa_id": "C", "title": "Earth animation of the mission", "description": ""}], "links": []},
            {"href": "https://y/collection.json", "data": [{"nasa_id": "D", "title": "Astronaut interview", "description": ""}], "links": []}]}}
        es = S.nasa_entries(j)
        self.assertEqual([e["id"] for e in es], ["A b"])
        prev, hd = S.nasa_pick(["a~thumb.jpg", "a~orig.mp4", "a~medium.mp4", "a~large.mp4", "a.srt"])
        self.assertTrue(hd.endswith("~orig.mp4") and prev.endswith("~medium.mp4"))
        self.assertEqual(S.nasa_pick(["a.srt"]), (None, None))
        self.assertEqual(S.discover("nasa", "foggy mountains", {"get": None, "cache": {}}), [])

    def test_slug_words_strips_hash_only_when_hash(self):
        self.assertEqual(S.slug_words("raindrops-on-the-window-amlapwfzyf", True), ["raindrops", "window"])
        self.assertEqual(S.slug_words("a-girl-at-the-fair-000yq2o7r9", True), ["girl", "fair"])
        self.assertEqual(S.slug_words("mountain-top-trail"), ["mountain", "top", "trail"])

    def test_coverr_title_search(self):
        got = [s for s, _ in S.coverr_match(SLUGS, "rain")]
        self.assertEqual(set(got), {"raindrops-on-the-window-amlapwfzyf", "a-retro-car-in-the-rain-nfstov1qtq"})
        self.assertEqual(S.coverr_match(SLUGS, "foggy-forest")[0][0], "foggy-forest-0abc1def2g")

    def test_coverr_resolve_own_id_not_related(self):
        html = 'x cdn.coverr.co/videos/coverr-a-retro-car-in-the-rain-8968/thumbnail y cdn.coverr.co/videos/coverr-raindrops-on-the-window-7102/1080p.mp4 z'
        self.assertEqual(S.coverr_resolve(html, "raindrops-on-the-window-amlapwfzyf"), "coverr-raindrops-on-the-window-7102")
        self.assertIsNone(S.coverr_resolve(html, "foggy-forest-0abc1def2g"))
        self.assertIsNone(S.coverr_resolve("cdn.coverr.co/videos/zz9f3k2/1080p.mp4", "raindrops-on-the-window-amlapwfzyf"))  # id sem formato legado (IA/novo) = recusado

    def test_commons_only_cc0_or_pd_and_hd(self):
        def pg(i, t, w, lic):
            return {"pageid": i, "title": t, "imageinfo": [{"url": "u" + str(i), "width": w, "size": 5, "extmetadata": {"LicenseShortName": {"value": lic}}}]}
        j = {"query": {"pages": {"1": pg(1, "File:Rain in Sonoma.webm", 1920, "CC0"), "2": pg(2, "File:Rain 001.webm", 1920, "CC BY-SA 4.0"), "3": pg(3, "File:Rain (1932).webm", 360, "Public domain"), "4": pg(4, "File:Mist.webm", 3840, "Public domain")}}}
        got = S.commons_entries(j)
        self.assertEqual([e["id"] for e in got], ["commons-1", "commons-4"]); self.assertEqual(got[0]["title"], "rain in sonoma")

    def test_pexels_landscape_only_and_pixabay_excludes_animation(self):
        v = {"videos": [{"id": 7, "width": 1920, "height": 1080, "url": "https://www.pexels.com/video/foggy-lake-7/", "video_files": [{"file_type": "video/mp4", "width": 640, "link": "sd"}, {"file_type": "video/mp4", "width": 1920, "link": "hd"}]},
                        {"id": 8, "width": 1080, "height": 1920, "url": "x-8", "video_files": []}]}
        e = S.pexels_entries(v); self.assertEqual([(x["id"], x["preview"], x["hd"], x["title"]) for x in e], [("7", "sd", "hd", "foggy lake")])
        h = {"hits": [{"id": 1, "type": "film", "tags": "rain, window", "pageURL": "p", "videos": {"tiny": {"url": "t"}, "large": {"url": "l"}}}, {"id": 2, "type": "animation", "videos": {"tiny": {"url": "t"}, "large": {"url": "l"}}}]}
        self.assertEqual([x["id"] for x in S.pixabay_entries(h)], ["1"])


class Contratos(unittest.TestCase):
    def test_coverr_rejects_ai_temp_and_premium_player_ids(self):
        slug = "dramatic-mountain-peak-under-dark-storm-clouds-epic-sky"
        for cid in ("user-ai-generation-UYPbgQTIxKiA", "coverr-temp-mwdfcalifornia-wavesmp4-7991", "coverr-premium-stirring-coffee-1234"):
            self.assertIsNone(S.coverr_resolve(f"cdn.coverr.co/videos/{cid}/1080p.mp4", slug), cid)
        self.assertEqual(S.coverr_resolve("cdn.coverr.co/videos/coverr-raindrops-on-the-window-7102/1080p.mp4", "raindrops-on-the-window-amlapwfzyf"), "coverr-raindrops-on-the-window-7102")

    def test_coverr_license_terms_check(self):
        ok = S.coverr_license(lambda *a, **k: "<p>Everything Coverr publishes is free for commercial and personal projects. Premium Content ... Sponsored Content</p>")
        self.assertTrue(ok["ok"]); self.assertEqual(len(ok["sha"]), 64)
        self.assertFalse(S.coverr_license(lambda *a, **k: "<p>outra pagina</p>")["ok"])

    def test_api_schema_contract_per_official_docs(self):
        S.schema_check("pexels", {"videos": [{"id": 1, "width": 1, "height": 1, "url": "u", "video_files": []}], "page": 1, "per_page": 40})
        S.schema_check("pixabay", {"hits": [{"id": 1, "pageURL": "p", "tags": "t", "videos": {}}], "total": 1})
        with self.assertRaises(ValueError): S.schema_check("pexels", {"photos": []})
        with self.assertRaises(ValueError): S.schema_check("pixabay", {"hits": [{"id": 1}], "total": 1})

    def test_pixabay_large_empty_falls_back_to_medium(self):
        e = S.pixabay_entries({"hits": [{"id": 1, "type": "film", "tags": "a", "pageURL": "p", "videos": {"large": {"url": ""}, "medium": {"url": "m"}, "tiny": {"url": "t"}}}]})
        self.assertEqual((e[0]["preview"], e[0]["hd"]), ("t", "m"))


def test_commons_extmetadata_lista_vazia_nao_derruba_consulta():
    j = {"query": {"pages": {
        "1": {"pageid": 1, "title": "File:a.webm", "imageinfo": [{"url": "https://x/a.webm", "width": 1920, "extmetadata": []}]},
        "2": {"pageid": 2, "title": "File:b.webm", "imageinfo": [{"url": "https://x/b.webm", "width": 1920, "size": 5, "descriptionurl": "https://x/b",
              "extmetadata": {"LicenseShortName": {"value": "CC0"}}}]}}}}
    got = S.commons_entries(j)
    assert [e["id"] for e in got] == ["commons-2"]


class ExactCommons(unittest.TestCase):
    def resolve(self, clip_id="commons-773", *, mime="video/webm", size=10_000, lic="Public domain",
                width=1920, actual=773, url="https://upload.wikimedia.org/wikipedia/commons/7/79/sky.webm"):
        import json
        from urllib.parse import urlsplit, parse_qs
        seen = []
        def fake(u, binary):
            seen.append((urlsplit(u), binary))
            return json.dumps({"query":{"pages":{str(actual):{"ns":6,"pageid":actual,"title":"File:Night sky.webm","imageinfo":[
                {"mime":mime,"size":size,"width":width,"url":url,
                 "extmetadata":{"LicenseShortName":{"value":lic}}}]}}}})
        return S.commons_exact(clip_id, fake), seen
    def test_exact_proof_one_page(self):
        e, calls = self.resolve()
        self.assertEqual((e["id"],e["license_raw"]), ("commons-773","public domain"))
        self.assertEqual(len(calls), 1)
        from urllib.parse import parse_qs
        self.assertEqual((calls[0][0].hostname,parse_qs(calls[0][0].query)["pageids"],calls[0][1]),("commons.wikimedia.org",["773"],False))
    def test_exact_rejects_unapproved_or_wrong_file(self):
        for v in (dict(mime="image/jpeg"),dict(size=24_000_001),dict(size=0),dict(lic="CC BY 4.0"),dict(width=720),
                  dict(actual=774),dict(url="https://example.org/wikipedia/commons/7/79/sky.webm")):
            with self.subTest(v=v):
                self.assertIsNone(self.resolve(**v)[0])
    def test_bad_id_never_contacts_source(self):
        self.assertEqual(self.resolve("https://example.org/a"), (None, []))
