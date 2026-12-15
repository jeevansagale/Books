# POSIX: Zero to Hero - Interactive Training Application

Professional dark mode GUI application for hands-on POSIX learning with all 18 chapters.

## Features

### 🎯 Complete Chapter Coverage
- All 18 chapters from the book
- Part I: Philosophy & Environment (5 chapters)
- Part II: Text & Data Processing (3 chapters)
- Part III: File System (4 chapters)
- Part IV: Process Management (3 chapters)
- Part V: Communication & Concurrency (3 chapters)

### 📚 Four Learning Modes

**1. Theory Tab**
- Complete chapter content
- Key concepts and examples
- Best practices and pitfalls

**2. Exercise Tab**
- Hands-on coding exercises
- Live code editor with syntax highlighting
- Run button to execute code
- Check solution functionality
- Hint system
- Full solution viewer

**3. Reference Tab**
- Quick reference guides
- Cheat sheets for each chapter
- Command syntax
- Common patterns

**4. Quiz Tab**
- Multiple choice questions
- Instant feedback
- Score tracking
- Progress saving

### 🎨 Professional Dark Mode UI
- Modern dark theme optimized for long coding sessions
- Syntax-highlighted code editor
- Terminal-style output window
- Clean, distraction-free interface

### 💾 Progress Tracking
- Automatic progress saving
- Chapter completion tracking
- Quiz scores saved
- Visual progress indicators

### ⚡ Live Code Execution
- Run shell scripts directly
- Compile and run C programs
- Real-time output display
- Error messages and exit codes
- 5-second timeout protection

## Installation

### Requirements
- Python 3.6 or higher
- tkinter (usually included with Python)
- GCC compiler (for C exercises)
- POSIX-compliant shell (sh)

### Install Dependencies

**Ubuntu/Debian:**
```bash
sudo apt-get install python3 python3-tk gcc
```

**macOS:**
```bash
# Python and tkinter included by default
xcode-select --install  # For GCC
```

**Fedora:**
```bash
sudo dnf install python3 python3-tkinter gcc
```

**Arch Linux:**
```bash
sudo pacman -S python tk gcc
```

## Running the Application

### Option 1: Use the launcher script
```bash
./run_posix_training.sh
```

### Option 2: Run directly with Python
```bash
python3 posix_training_app.py
```

## Usage Guide

### Navigation
1. Select a chapter from the left sidebar
2. Use the tabs to switch between Theory, Exercise, Reference, and Quiz
3. Progress is automatically saved

### Coding Exercises
1. Read the exercise description
2. Write your code in the editor
3. Click "▶ Run Code" to test
4. Click "✓ Check Solution" to verify
5. Use "💡 Hint" if you need help
6. Click "📖 Show Solution" as last resort

### Quiz
1. Read each question carefully
2. Select your answer using radio buttons
3. Click "✓ Submit Quiz" when ready
4. 70% or higher marks chapter as complete

### Code Editor Features
- Tab key for indentation
- Syntax awareness (detects shell vs C)
- Automatic compilation for C code
- Error highlighting
- Terminal-style output

## Chapter Exercise Examples

### Chapter 1: POSIX Compliance
Write portable shell scripts and test compliance

### Chapter 2: Environment Variables
Demonstrate shell vs environment variables

### Chapter 3: Parameter Expansion
Master ${var} syntax and string manipulation

### Chapter 4: Control Flow
Implement while read loops and conditionals

### Chapter 5: Signal Trapping
Create scripts with proper cleanup handlers

### Chapter 6: Regular Expressions
Use grep with POSIX character classes

### Chapter 7: sed Mastery
Transform text with backreferences

### Chapter 8: awk Programming
Analyze data with associative arrays

### Chapter 10: File I/O
Low-level C programming with proper error handling

## Progress Tracking

Progress is saved to: `~/.posix_training_progress.json`

Track:
- Chapter completion status
- Quiz scores
- Overall progress percentage

Reset progress by deleting the file.

## Keyboard Shortcuts

- **Ctrl+R**: Run code
- **Ctrl+S**: Save progress
- **F1**: Show hint
- **Tab**: Indent (in code editor)

## Troubleshooting

### "tkinter not found" error
Install python3-tk package for your distribution.

### Code won't run
- Ensure GCC is installed for C exercises
- Check file permissions
- Verify shell is POSIX compliant

### Dark mode not working
The application forces dark mode. If issues persist, check your system's tkinter installation.

## Features by Tab

### Theory
- Full chapter content from the book
- Formatted for easy reading
- Scrollable text area
- Copy-paste friendly

### Exercise
- Starter code provided
- Editable code area
- Run and test immediately
- Solution checking
- Hint system
- Full solution available

### Reference
- Quick lookup guides
- Command syntax
- Common patterns
- Cheat sheets

### Quiz
- 3 questions per chapter (expandable)
- Immediate feedback
- Score tracking
- Progress saving

## Architecture

### File Structure
```
posix_training_app.py       # Main application
run_posix_training.sh       # Launcher script
README_TRAINING_APP.md      # This file
~/.posix_training_progress.json  # Progress data
```

### Code Execution
- Shell scripts: Run with `sh` interpreter
- C programs: Compile with GCC, then execute
- Output captured to terminal window
- 5-second timeout on all execution

### Safety Features
- Sandboxed execution
- Timeout protection
- Temporary file cleanup
- Error handling

## Extending the Application

Add more exercises by editing the `exercises` dictionary in `load_exercise()` method.

Add quiz questions by editing the `quizzes` dictionary in `load_quiz()` method.

## Credits

**Author:** Guillaume Lessard  
**Organization:** iD01t Productions  
**Year:** 2026  
**Book:** POSIX: Zero to Hero, Version 3.0

## License

Proprietary - iD01t Productions, 2026

## Support

For issues, questions, or feedback, contact iD01t Productions.

---

**Ready to master POSIX? Launch the app and start learning!**
