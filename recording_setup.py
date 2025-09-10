#!/usr/bin/env python3
"""
Setup script to prepare for screen recording demo
Ensures everything is working and ready to go
"""

import subprocess
import sys

def main():
    print("🎬 Preparing for Screen Recording Demo...")
    print("=" * 50)
    
    # Test the main demo command
    print("🧪 Testing main demo command...")
    try:
        result = subprocess.run([
            sys.executable, 'checkin_generator.py',
            '--yesterday', 'Fixed authentication bug, added new API endpoint',
            '--today', 'Implement user dashboard',
            '--blockers', 'Waiting for design approval',
            '--tests', '96',
            '--latency', '120'
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("✅ Main demo command works!")
            print("📋 Sample output:")
            print(result.stdout)
        else:
            print("❌ Main demo command failed!")
            return False
    except Exception as e:
        print(f"❌ Error testing main command: {e}")
        return False
    
    # Test git diff mode
    print("\n🔍 Testing git diff mode...")
    try:
        result = subprocess.run([
            sys.executable, 'checkin_generator.py',
            '--diff',
            '--today', 'Continue work',
            '--blockers', 'None'
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("✅ Git diff mode works!")
        else:
            print("❌ Git diff mode failed!")
            return False
    except Exception as e:
        print(f"❌ Error testing git diff mode: {e}")
        return False
    
    # Test help
    print("\n❓ Testing help command...")
    try:
        result = subprocess.run([
            sys.executable, 'checkin_generator.py',
            '--help'
        ], capture_output=True, text=True, timeout=10)
        
        if result.returncode == 0:
            print("✅ Help command works!")
        else:
            print("❌ Help command failed!")
            return False
    except Exception as e:
        print(f"❌ Error testing help: {e}")
        return False
    
    print("\n🎉 Everything is ready for recording!")
    print("\n📝 Demo Commands to Use:")
    print("1. python checkin_generator.py --yesterday \"Fixed authentication bug, added new API endpoint\" --today \"Implement user dashboard\" --blockers \"Waiting for design approval\" --tests 96 --latency 120")
    print("2. python checkin_generator.py --interactive")
    print("3. python checkin_generator.py --diff --today \"Continue work\" --blockers \"None\"")
    print("4. python checkin_generator.py --help")
    
    print("\n🎬 Ready to record! Good luck!")
    return True

if __name__ == "__main__":
    main()