#!/usr/bin/env python3
"""
Setup script for Daily Check-in Generator
"""

import os
import sys
import subprocess

def main():
    print("🚀 Setting up Daily Check-in Generator...")
    
    # Check Python version
    if sys.version_info < (3, 6):
        print("❌ Python 3.6+ required")
        sys.exit(1)
    
    print("✅ Python version check passed")
    
    # Make script executable
    try:
        if os.name != 'nt':  # Not Windows
            os.chmod('checkin_generator.py', 0o755)
        print("✅ Made script executable")
    except:
        print("⚠️  Could not make script executable (this is OK on Windows)")
    
    # Run tests
    print("🧪 Running tests...")
    try:
        result = subprocess.run([sys.executable, 'test_checkin_generator.py'], 
                              capture_output=True, text=True)
        if result.returncode == 0:
            print("✅ All tests passed!")
        else:
            print("❌ Tests failed:")
            print(result.stdout)
            print(result.stderr)
            return False
    except Exception as e:
        print(f"❌ Could not run tests: {e}")
        return False
    
    print("\n🎉 Setup complete!")
    print("\nQuick start:")
    print("  python checkin_generator.py --interactive")
    print("\nOr try the demo:")
    print("  python demo.py")
    
    return True

if __name__ == "__main__":
    main()