#!/usr/bin/env python3
"""
Tests for the Daily Check-in Generator
"""

import unittest
from checkin_generator import CheckinGenerator


class TestCheckinGenerator(unittest.TestCase):
    def setUp(self):
        self.generator = CheckinGenerator()
    
    def test_basic_checkin_generation(self):
        """Test basic check-in generation with standard inputs."""
        yesterday_commits = ["Fixed user authentication bug", "Added new API endpoint"]
        today_plan = "Implement user dashboard and fix remaining bugs"
        blockers = "Waiting for design approval on dashboard layout"
        
        checkin = self.generator.generate_checkin(yesterday_commits, today_plan, blockers)
        
        # Should contain all required sections
        self.assertIn("Yesterday:", checkin)
        self.assertIn("Today:", checkin)
        self.assertIn("Blockers:", checkin)
        self.assertIn("Metrics:", checkin)
        self.assertIn("Risk:", checkin)
        
        # Should be reasonable length (not too short, not too long)
        word_count = len(checkin.split())
        self.assertGreaterEqual(word_count, 40)
        self.assertLessEqual(word_count, 140)
    
    def test_metrics_generation(self):
        """Test metrics generation with different inputs."""
        commits = ["Commit 1", "Commit 2", "Commit 3"]
        metrics = self.generator.generate_metrics(commits, 98, 150)
        
        self.assertIn("3 commits", metrics)
        self.assertIn("98% tests passing", metrics)
        self.assertIn("150ms avg latency", metrics)
    
    def test_diff_extraction(self):
        """Test git diff extraction and summarization."""
        sample_diff = """
diff --git a/src/app.js b/src/app.js
index 1234567..abcdefg 100644
--- a/src/app.js
+++ b/src/app.js
@@ -1,5 +1,6 @@
 const express = require('express');
 const app = express();
+const cors = require('cors');
 
 app.listen(3000);
"""
        
        summaries = self.generator.extract_commits_from_diff(sample_diff)
        self.assertGreater(len(summaries), 0)
        self.assertIn("frontend", summaries[0].lower() or "backend" in summaries[0].lower())
    
    def test_risk_mitigation_generation(self):
        """Test risk and mitigation generation."""
        risk, mitigation = self.generator.generate_risk_mitigation("API integration issues")
        
        self.assertIsInstance(risk, str)
        self.assertIsInstance(mitigation, str)
        self.assertGreater(len(risk), 0)
        self.assertGreater(len(mitigation), 0)
    
    def test_empty_inputs(self):
        """Test handling of empty inputs."""
        checkin = self.generator.generate_checkin([], "", "")
        
        self.assertIn("Completed code review", checkin)
        self.assertIn("Continue development work", checkin)
        # Check for either "None" or "No current blockers" since both are valid
        self.assertTrue("None" in checkin or "No current blockers" in checkin)
    
    def test_deterministic_output(self):
        """Test that same inputs produce same outputs."""
        yesterday_commits = ["Fixed bug in user service"]
        today_plan = "Add new feature"
        blockers = "None"
        
        checkin1 = self.generator.generate_checkin(yesterday_commits, today_plan, blockers)
        checkin2 = self.generator.generate_checkin(yesterday_commits, today_plan, blockers)
        
        # Should be identical (deterministic)
        self.assertEqual(checkin1, checkin2)
    
    def test_word_count_limiting(self):
        """Test that output is limited to reasonable word count."""
        # Create a very long input to test trimming
        long_commits = ["Very long commit message that goes on and on and describes many changes"] * 10
        long_plan = "Very long plan that describes many tasks and features to implement" * 5
        long_blockers = "Very long blocker description that explains many issues" * 5
        
        checkin = self.generator.generate_checkin(long_commits, long_plan, long_blockers)
        word_count = len(checkin.split())
        
        # Should be trimmed to reasonable length
        self.assertLessEqual(word_count, 140)


if __name__ == "__main__":
    unittest.main()