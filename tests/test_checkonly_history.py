# -*- coding: utf-8 -*-
import unittest

from pairingdutch import pairing_dutch
from tests.fixtures import make_competitor, make_game, make_individual_tournament


class TestCheckOnlyHistory(unittest.TestCase):
    def _tournament(self):
        return make_individual_tournament(
            num_rounds=3,
            competitors=[make_competitor(i) for i in range(1, 5)],
            games=[
                make_game(1, 1, 2, "W"),
                make_game(1, 3, 4, "D"),
                make_game(2, 1, 3, "W"),
                make_game(2, 2, 4, "W"),
            ],
        )

    def test_checkonly_round1_does_not_raise(self):
        tm = self._tournament()
        tm["pairingSystem"] = ["dutch"]
        engine = pairing_dutch(tm, 1, {"experimental": [], "verbose": 0, "top_color": "w", "rank": False})
        pairs = engine.compute_pairing(checkonly=True, reportlevel=0)
        self.assertIsInstance(pairs, list)
        boarded = []
        for bracket in pairs:
            for p in bracket.get("pairs", []):
                boarded.append((p.get("w"), p.get("b")))
        self.assertEqual(sorted(boarded), [(1, 2), (3, 4)])

    def test_checkonly_round2_recovers_file_pairs(self):
        tm = self._tournament()
        tm["pairingSystem"] = ["dutch"]
        engine = pairing_dutch(tm, 2, {"experimental": [], "verbose": 0, "top_color": "w", "rank": False})
        pairs = engine.compute_pairing(checkonly=True, reportlevel=0)
        boarded = []
        for bracket in pairs:
            for p in bracket.get("pairs", []):
                boarded.append((p.get("w"), p.get("b")))
        self.assertEqual(sorted(boarded), [(1, 3), (2, 4)])

    def test_history_opponent_rejects_non_pairing_tokens(self):
        from crosstabledutch import crosstable_dutch

        ct = crosstable_dutch([], True, 0)
        ct.rnd = 2
        self.assertIsNone(ct.history_opponent_cid({"hst": {"val": "Y"}}))
        self.assertIsNone(ct.history_opponent_cid({"hst": {"val": "H"}}))
        self.assertIsNone(ct.history_opponent_cid({"hst": {"val": "pab"}}))
        self.assertEqual(ct.history_opponent_cid({"hst": {2: "19w", "val": "Y"}}), 19)
        self.assertEqual(ct.history_opponent_cid({"hst": {"val": "0w"}}), 0)


if __name__ == "__main__":
    unittest.main()
