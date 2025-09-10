# 🎬 60-Second Screen Recording Guide

## 🎯 What You're Recording
A professional demo of the Daily Check-in Generator that shows:
- **Problem**: Writing boring daily standups
- **Solution**: One-command professional check-ins
- **Features**: Metrics, risk assessment, git integration
- **Result**: PM-ready updates in seconds

## 📋 Pre-Recording Checklist
- [ ] Run `python recording_setup.py` to verify everything works
- [ ] Open terminal/command prompt
- [ ] Have `demo_commands.bat` open for easy copy-paste
- [ ] Test your screen recording software
- [ ] Clear terminal history for clean demo

## ⏱️ 60-Second Script

### **0-10 seconds: Hook**
- **Say**: "Tired of writing boring daily standup updates? Here's how to generate professional PM-style check-ins in seconds."
- **Do**: Type `python checkin_generator.py --help`
- **Show**: Help output briefly

### **10-25 seconds: Main Demo**
- **Say**: "Let's generate a real check-in with actual data."
- **Do**: Copy and paste this command:
```bash
python checkin_generator.py --yesterday "Fixed authentication bug, added new API endpoint" --today "Implement user dashboard" --blockers "Waiting for design approval" --tests 96 --latency 120
```
- **Highlight**: The crisp output that appears
- **Say**: "Professional check-in with metrics and risk assessment in seconds."

### **25-40 seconds: Interactive Mode**
- **Say**: "Or use interactive mode for guided input."
- **Do**: Type `python checkin_generator.py --interactive`
- **Show**: The interactive prompts starting (don't need to complete)

### **40-50 seconds: Git Integration**
- **Say**: "It even auto-detects changes from git diffs."
- **Do**: Type `python checkin_generator.py --diff --today "Continue work" --blockers "None"`
- **Show**: The git diff analysis output

### **50-60 seconds: Wrap-up**
- **Say**: "Professional check-ins with metrics, risk assessment, and zero fluff. Ready to ship!"
- **Do**: Highlight the word count and key metrics in the output

## 🎤 Voice Notes
- **Tone**: Confident, energetic, professional
- **Pace**: Clear but not rushed
- **Key phrases**: "Professional," "zero fluff," "metrics," "Ready to ship!"
- **End strong**: "Ready to ship!" with confidence

## 🎨 Visual Tips
- **Highlight outputs** with cursor or selection
- **Point out metrics** (commits, tests %, latency)
- **Show word count** in generated text
- **Keep terminal clean** and focused
- **Use clear, readable font** in terminal

## 📝 Commands Ready to Copy-Paste

```bash
# Main demo (copy this exactly)
python checkin_generator.py --yesterday "Fixed authentication bug, added new API endpoint" --today "Implement user dashboard" --blockers "Waiting for design approval" --tests 96 --latency 120

# Interactive mode
python checkin_generator.py --interactive

# Git diff mode
python checkin_generator.py --diff --today "Continue work" --blockers "None"

# Help
python checkin_generator.py --help
```

## 🎯 Key Points to Hit
1. **Speed**: One command, instant results
2. **Quality**: Professional format, metrics included
3. **Smart**: Auto-detects git changes, assesses risks
4. **Value**: Saves time, improves quality

## 🚀 Success Metrics
- **Under 60 seconds**: ✅
- **Shows all features**: ✅
- **Clear value prop**: ✅
- **Professional output**: ✅
- **Ends with impact**: ✅

---

**You've got this! The tool works perfectly - just follow the script and you'll nail it! 🎬✨**