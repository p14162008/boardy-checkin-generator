#!/usr/bin/env python3
"""
Demo script for the Daily Check-in Generator
Shows all features and capabilities
"""

import subprocess
import sys
from checkin_generator import CheckinGenerator

def run_demo():
    print("🚀 Daily Check-in Generator Demo")
    print("=" * 50)
    
    generator = CheckinGenerator()
    
    # Demo 1: Basic usage
    print("\n📋 Demo 1: Basic Check-in Generation")
    print("-" * 40)
    yesterday_commits = ["Fixed user authentication bug", "Added new API endpoint for user data"]
    today_plan = "Implement user dashboard with real-time data visualization"
    blockers = "Waiting for API documentation from backend team"
    
    checkin1 = generator.generate_checkin(yesterday_commits, today_plan, blockers, 96, 120)
    print(checkin1)
    print(f"Word count: {len(checkin1.split())}")
    
    # Demo 2: Git diff mode
    print("\n🔍 Demo 2: Git Diff Analysis")
    print("-" * 40)
    sample_diff = """
diff --git a/src/components/Dashboard.js b/src/components/Dashboard.js
index 1234567..abcdefg 100644
--- a/src/components/Dashboard.js
+++ b/src/components/Dashboard.js
@@ -1,5 +1,8 @@
 import React from 'react';
+import { Chart } from 'chart.js';
+import { useAuth } from '../hooks/useAuth';
 
 export default function Dashboard() {
+  const { user } = useAuth();
   return (
     <div className="dashboard">
+      <Chart data={user.data} />
     </div>
   );
 }
"""
    
    summaries = generator.extract_commits_from_diff(sample_diff)
    print("Git diff analysis results:")
    for summary in summaries:
        print(f"  • {summary}")
    
    # Demo 3: Risk assessment
    print("\n⚠️  Demo 3: Smart Risk Assessment")
    print("-" * 40)
    test_blockers = [
        "API integration complexity causing timeouts",
        "Performance bottleneck in database queries", 
        "Third-party dependency breaking changes"
    ]
    
    for blocker in test_blockers:
        risk, mitigation = generator.generate_risk_mitigation(blocker)
        print(f"Blocker: {blocker}")
        print(f"Risk: {risk}")
        print(f"Mitigation: {mitigation}")
        print()
    
    # Demo 4: Interactive mode simulation
    print("\n🎯 Demo 4: Interactive Mode Features")
    print("-" * 40)
    print("The interactive mode provides:")
    print("  • Auto-detection of git changes")
    print("  • Smart defaults for empty inputs")
    print("  • Guided input with helpful prompts")
    print("  • Real-time word count feedback")
    
    # Demo 5: Command line usage
    print("\n💻 Demo 5: Command Line Usage")
    print("-" * 40)
    print("Basic usage:")
    print("  python checkin_generator.py --interactive")
    print("\nWith arguments:")
    print("  python checkin_generator.py --yesterday 'Fixed bugs' --today 'Add features' --blockers 'None'")
    print("\nGit diff mode:")
    print("  python checkin_generator.py --diff --today 'Continue work' --blockers 'None'")
    
    print("\n" + "=" * 50)
    print("✅ Demo complete! The generator is ready to use.")
    print("Run 'python checkin_generator.py --interactive' to try it yourself!")

if __name__ == "__main__":
    run_demo()