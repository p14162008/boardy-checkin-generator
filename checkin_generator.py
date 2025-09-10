#!/usr/bin/env python3
"""
Daily Check-in Generator
A crisp 120-word update generator for PM-style daily standups.
"""

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from typing import Dict, List, Optional, Tuple


class CheckinGenerator:
    def __init__(self):
        self.template = """Yesterday: {yesterday_summary}
Today: {today_plan}
Blockers: {blockers}
Metrics: {metrics}
Risk: {risk}"""

    def extract_commits_from_diff(self, diff_text: str) -> List[str]:
        """Extract meaningful commit summaries from git diff output."""
        if not diff_text.strip():
            return ["No changes detected"]
        
        # Split by file changes and extract meaningful patterns
        files_changed = re.findall(r'diff --git a/([^\s]+)', diff_text)
        lines_changed = len(re.findall(r'^[+-]', diff_text, re.MULTILINE))
        
        if not files_changed:
            return ["No file changes detected"]
        
        # Group by file type for better summarization
        frontend_files = [f for f in files_changed if any(ext in f for ext in ['.js', '.ts', '.jsx', '.tsx', '.css', '.html'])]
        backend_files = [f for f in files_changed if any(ext in f for ext in ['.py', '.java', '.go', '.rb', '.php'])]
        config_files = [f for f in files_changed if any(ext in f for ext in ['.json', '.yaml', '.yml', '.toml', '.env'])]
        
        summaries = []
        if frontend_files:
            summaries.append(f"Updated {len(frontend_files)} frontend files")
        if backend_files:
            summaries.append(f"Modified {len(backend_files)} backend components")
        if config_files:
            summaries.append(f"Adjusted {len(config_files)} config files")
        
        if lines_changed > 0:
            summaries.append(f"{lines_changed} lines changed")
        
        return summaries[:3]  # Keep it concise

    def generate_metrics(self, commits: List[str], tests_passing: int = 95, latency_ms: Optional[int] = None) -> str:
        """Generate metrics string with commit count and other relevant data."""
        commit_count = len([c for c in commits if c != "No changes detected"])
        metrics = [f"{commit_count} commits", f"{tests_passing}% tests passing"]
        
        if latency_ms is not None:
            metrics.append(f"{latency_ms}ms avg latency")
        
        return ", ".join(metrics)

    def generate_risk_mitigation(self, blockers: str) -> Tuple[str, str]:
        """Generate a risk and mitigation based on blockers and context."""
        risk_templates = [
            ("API integration complexity", "Implement fallback endpoints and comprehensive error handling"),
            ("Performance bottleneck", "Add caching layer and optimize database queries"),
            ("Third-party dependency", "Create abstraction layer and maintain local alternatives"),
            ("Data migration risk", "Implement rollback strategy and staged deployment"),
            ("Security vulnerability", "Apply security patches and conduct penetration testing"),
            ("Scalability concerns", "Implement horizontal scaling and load balancing")
        ]
        
        # Simple risk selection based on content analysis
        if any(word in blockers.lower() for word in ['api', 'integration', 'endpoint']):
            return risk_templates[0]
        elif any(word in blockers.lower() for word in ['slow', 'performance', 'timeout']):
            return risk_templates[1]
        elif any(word in blockers.lower() for word in ['dependency', 'library', 'package']):
            return risk_templates[2]
        else:
            return risk_templates[0]  # Default risk

    def generate_checkin(self, 
                        yesterday_commits: List[str], 
                        today_plan: str, 
                        blockers: str,
                        tests_passing: int = 95,
                        latency_ms: Optional[int] = None,
                        use_diff: bool = False) -> str:
        """Generate the main check-in content."""
        
        # Process yesterday's work
        if use_diff and yesterday_commits:
            yesterday_summary = ". ".join(self.extract_commits_from_diff(yesterday_commits[0]))
        else:
            yesterday_summary = ". ".join(yesterday_commits) if yesterday_commits else "No commits"
        
        # Ensure today_plan has a default
        if not today_plan.strip():
            today_plan = "Continue development work"
        
        # Generate metrics
        metrics = self.generate_metrics(yesterday_commits, tests_passing, latency_ms)
        
        # Generate risk and mitigation
        risk, mitigation = self.generate_risk_mitigation(blockers)
        
        # Build the check-in
        checkin = self.template.format(
            yesterday_summary=yesterday_summary,
            today_plan=today_plan,
            blockers=blockers if blockers else "None",
            metrics=metrics,
            risk=f"{risk} - {mitigation}"
        )
        
        # Ensure it's around 120 words
        word_count = len(checkin.split())
        if word_count > 130:
            # Trim if too long
            sentences = checkin.split('. ')
            while len(' '.join(sentences).split()) > 120 and len(sentences) > 1:
                sentences.pop()
            checkin = '. '.join(sentences)
        elif word_count < 80:
            # Expand if too short - add more detail
            if "No commits" in yesterday_summary:
                yesterday_summary = "Completed code review and documentation updates. No new commits pushed"
            if today_plan == "Continue development work":
                today_plan = "Continue development work on current sprint tasks and prepare for next iteration"
            if not blockers or blockers == "None":
                blockers = "No current blockers, proceeding as planned"
            
            checkin = self.template.format(
                yesterday_summary=yesterday_summary,
                today_plan=today_plan,
                blockers=blockers,
                metrics=metrics,
                risk=f"{risk} - {mitigation}"
            )
        
        return checkin.strip()

    def run_git_diff(self, repo_path: str = ".") -> str:
        """Run git diff to get recent changes."""
        try:
            result = subprocess.run(
                ["git", "diff", "HEAD~1", "HEAD"],
                cwd=repo_path,
                capture_output=True,
                text=True,
                timeout=10
            )
            return result.stdout
        except (subprocess.TimeoutExpired, FileNotFoundError, subprocess.CalledProcessError):
            return ""

    def interactive_mode(self):
        """Run in interactive mode for user input."""
        print("🚀 Daily Check-in Generator")
        print("=" * 40)
        
        # Get yesterday's commits
        print("\n📝 Yesterday's commits (or press Enter to auto-detect from git diff):")
        yesterday_input = input().strip()
        
        if not yesterday_input:
            print("🔍 Auto-detecting changes from git diff...")
            diff_output = self.run_git_diff()
            if diff_output:
                yesterday_commits = [diff_output]
                print("✅ Found git diff, using diff-aware mode")
            else:
                yesterday_commits = ["No recent changes detected"]
                print("⚠️  No git diff found, using default")
        else:
            yesterday_commits = [yesterday_input]
        
        # Get today's plan
        print("\n🎯 Today's plan:")
        today_plan = input().strip() or "Continue development work"
        
        # Get blockers
        print("\n🚧 Blockers:")
        blockers = input().strip() or "None"
        
        # Get optional metrics
        print("\n📊 Tests passing % (default: 95):")
        tests_input = input().strip()
        tests_passing = int(tests_input) if tests_input.isdigit() else 95
        
        print("\n⚡ Average latency in ms (optional, press Enter to skip):")
        latency_input = input().strip()
        latency_ms = int(latency_input) if latency_input.isdigit() else None
        
        # Generate check-in
        use_diff = bool(yesterday_input == "" and self.run_git_diff())
        checkin = self.generate_checkin(
            yesterday_commits, today_plan, blockers, tests_passing, latency_ms, use_diff
        )
        
        print("\n" + "=" * 50)
        print("📋 YOUR DAILY CHECK-IN")
        print("=" * 50)
        print(checkin)
        print("=" * 50)
        print(f"Word count: {len(checkin.split())}")
        
        return checkin


def main():
    parser = argparse.ArgumentParser(description="Generate daily check-in updates")
    parser.add_argument("--yesterday", help="Yesterday's commits summary")
    parser.add_argument("--today", help="Today's plan")
    parser.add_argument("--blockers", help="Current blockers")
    parser.add_argument("--tests", type=int, default=95, help="Tests passing percentage")
    parser.add_argument("--latency", type=int, help="Average latency in milliseconds")
    parser.add_argument("--diff", action="store_true", help="Use git diff for yesterday's work")
    parser.add_argument("--output", help="Output file path")
    parser.add_argument("--interactive", "-i", action="store_true", help="Run in interactive mode")
    
    args = parser.parse_args()
    
    generator = CheckinGenerator()
    
    if args.interactive or not any([args.yesterday, args.today, args.blockers]):
        checkin = generator.interactive_mode()
    else:
        yesterday_commits = [args.yesterday] if args.yesterday else []
        if args.diff:
            diff_output = generator.run_git_diff()
            yesterday_commits = [diff_output] if diff_output else ["No changes detected"]
        
        checkin = generator.generate_checkin(
            yesterday_commits, 
            args.today or "Continue development work",
            args.blockers or "None",
            args.tests,
            args.latency,
            args.diff
        )
        
        print(checkin)
    
    if args.output:
        with open(args.output, 'w') as f:
            f.write(checkin)
        print(f"\n✅ Check-in saved to {args.output}")


if __name__ == "__main__":
    main()