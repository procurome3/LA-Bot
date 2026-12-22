import json
import tempfile
import unittest
from pathlib import Path

from draft_engine import load_profile


class DraftProfileSkillPriorityTests(unittest.TestCase):
    def test_res_profile_skill_order_and_joan_a4_exclusion(self):
        profile_path = Path(__file__).parent / "draft_profiles" / "res.json"
        profile = load_profile(
            "res",
            profiles_dir=str(profile_path.parent),
            fallback_pick=(),
            fallback_ban=(),
            fallback_leader=(),
        )
        self.assertTrue(profile.profile_valid)
        self.assertEqual(
            profile.pick_priority,
            [
                "tekteon",
                "pelops",
                "vestele",
                "nekhret",
                "joan",
                "predator",
                "komidus",
            ],
        )
        self.assertEqual(
            profile.ban_priority,
            ["solonar", "orynyx", "predator", "shu_zhen"],
        )
        self.assertEqual(
            profile.leader_priority,
            ["joan", "nekhret", "vestele", "predator", "tekteon"],
        )
        self.assertEqual(
            profile.skill_priority_by_family["joan_f1"],
            ["A2", "A3", "A1"],
        )
        self.assertNotIn("A4", profile.skill_priority_by_family["joan_f1"])
        self.assertNotIn("A4", profile.skill_priority_by_family["joan_f2"])
        self.assertEqual(
            profile.skill_priority_by_family["predator"],
            ["A2", "A3", "A1"],
        )
        self.assertEqual(
            profile.skill_priority_by_family["komidus_f1"],
            ["A4", "A1"],
        )

    def test_invalid_skill_entries_reject_profile(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            Path(temp_dir, "test.json").write_text(
                json.dumps({
                    "skill_priority_by_family": {
                        "Joan F1": ["a2", "invalid", "A3", "a2"],
                    },
                }),
                encoding="utf-8",
            )
            profile = load_profile(
                "test",
                profiles_dir=temp_dir,
                fallback_pick=(),
                fallback_ban=(),
                fallback_leader=(),
            )

        self.assertFalse(profile.profile_valid)
        self.assertIn("invalid skill id", profile.load_error)


if __name__ == "__main__":
    unittest.main()
