"""
POSIX: Zero to Hero - Windows Edition with Embedded Linux
Professional training app that boots micro Alpine Linux in background
Guillaume Lessard, iD01t Productions, 2026
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
import subprocess
import os
import tempfile
import shutil
from pathlib import Path
import json
import threading
import queue
import sys
import platform

class MicroLinuxBackend:
    """Manages embedded Alpine Linux container for POSIX execution"""
    
    def __init__(self):
        self.container_name = "posix_training_alpine"
        self.running = False
        self.wsl_available = False
        self.docker_available = False
        self.backend_type = None
        
    def check_windows_environment(self):
        """Check what's available on Windows"""
        if platform.system() != 'Windows':
            return True  # Not Windows, assume native Linux
        
        # Check for WSL2
        try:
            result = subprocess.run(
                ['wsl', '--status'],
                capture_output=True,
                text=True,
                timeout=2
            )
            if result.returncode == 0:
                self.wsl_available = True
                self.backend_type = 'wsl2'
                return True
        except:
            pass
        
        # Check for Docker Desktop
        try:
            result = subprocess.run(
                ['docker', '--version'],
                capture_output=True,
                text=True,
                timeout=2
            )
            if result.returncode == 0:
                self.docker_available = True
                self.backend_type = 'docker'
                return True
        except:
            pass
        
        return False
    
    def install_wsl2_alpine(self):
        """Install Alpine Linux on WSL2"""
        try:
            # Check if already installed
            result = subprocess.run(
                ['wsl', '-l', '-v'],
                capture_output=True,
                text=True
            )
            
            if 'Alpine' in result.stdout:
                print("✓ Alpine Linux already installed")
                return True
            
            print("Installing Alpine Linux via WSL2...")
            print("This requires manual steps:")
            print("1. Open Microsoft Store")
            print("2. Search for 'Alpine WSL'")
            print("3. Install Alpine WSL")
            print("4. Restart this application")
            
            return False
            
        except Exception as e:
            print(f"Error installing WSL2 Alpine: {e}")
            return False
    
    def setup_docker_alpine(self):
        """Setup Alpine Linux container with Docker"""
        try:
            # Check if container exists
            result = subprocess.run(
                ['docker', 'ps', '-a', '--filter', f'name={self.container_name}', '--format', '{{.Names}}'],
                capture_output=True,
                text=True
            )
            
            if self.container_name in result.stdout:
                # Start existing container
                subprocess.run(['docker', 'start', self.container_name], check=True)
                self.running = True
                return True
            
            # Create new Alpine container
            print("Creating Alpine Linux container...")
            subprocess.run([
                'docker', 'run', '-d',
                '--name', self.container_name,
                '-v', f'{os.getcwd()}:/workspace',
                'alpine:latest',
                'tail', '-f', '/dev/null'
            ], check=True)
            
            # Install required packages
            print("Installing GCC and build tools...")
            subprocess.run([
                'docker', 'exec', self.container_name,
                'apk', 'add', '--no-cache', 'gcc', 'musl-dev', 'make'
            ], check=True)
            
            self.running = True
            return True
            
        except Exception as e:
            print(f"Error setting up Docker Alpine: {e}")
            return False
    
    def start(self):
        """Start the embedded Linux backend"""
        if not self.check_windows_environment():
            return False
        
        if self.backend_type == 'wsl2':
            return self.install_wsl2_alpine()
        elif self.backend_type == 'docker':
            return self.setup_docker_alpine()
        
        return False
    
    def execute_shell(self, script_code):
        """Execute shell script in Linux backend"""
        try:
            if self.backend_type == 'wsl2':
                # Write script to temp file
                with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
                    f.write(script_code)
                    script_path = f.name
                
                # Convert Windows path to WSL path
                wsl_path = script_path.replace('\\', '/').replace('C:', '/mnt/c')
                
                # Execute in WSL
                result = subprocess.run(
                    ['wsl', 'sh', wsl_path],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                
                os.unlink(script_path)
                return result.stdout, result.stderr, result.returncode
                
            elif self.backend_type == 'docker':
                # Write script to temp file
                with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
                    f.write(script_code)
                    script_path = f.name
                
                # Copy to container
                subprocess.run([
                    'docker', 'cp', script_path,
                    f'{self.container_name}:/tmp/script.sh'
                ], check=True)
                
                # Execute
                result = subprocess.run([
                    'docker', 'exec', self.container_name,
                    'sh', '/tmp/script.sh'
                ], capture_output=True, text=True, timeout=5)
                
                os.unlink(script_path)
                return result.stdout, result.stderr, result.returncode
                
        except subprocess.TimeoutExpired:
            return "", "ERROR: Script timeout", 1
        except Exception as e:
            return "", f"ERROR: {str(e)}", 1
    
    def execute_c(self, c_code):
        """Compile and execute C code in Linux backend"""
        try:
            if self.backend_type == 'wsl2':
                # Write C code to temp file
                with tempfile.NamedTemporaryFile(mode='w', suffix='.c', delete=False) as f:
                    f.write(c_code)
                    source_path = f.name
                
                exe_path = source_path.replace('.c', '')
                wsl_source = source_path.replace('\\', '/').replace('C:', '/mnt/c')
                wsl_exe = exe_path.replace('\\', '/').replace('C:', '/mnt/c')
                
                # Compile
                compile_result = subprocess.run(
                    ['wsl', 'gcc', '-std=c99', '-D_POSIX_C_SOURCE=200809L',
                     '-o', wsl_exe, wsl_source],
                    capture_output=True,
                    text=True,
                    timeout=10
                )
                
                if compile_result.returncode != 0:
                    os.unlink(source_path)
                    return "", compile_result.stderr, compile_result.returncode
                
                # Execute
                run_result = subprocess.run(
                    ['wsl', wsl_exe],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                
                # Cleanup
                os.unlink(source_path)
                if os.path.exists(exe_path):
                    subprocess.run(['wsl', 'rm', wsl_exe], capture_output=True)
                
                return run_result.stdout, run_result.stderr, run_result.returncode
                
            elif self.backend_type == 'docker':
                # Write C code
                with tempfile.NamedTemporaryFile(mode='w', suffix='.c', delete=False) as f:
                    f.write(c_code)
                    source_path = f.name
                
                # Copy to container
                subprocess.run([
                    'docker', 'cp', source_path,
                    f'{self.container_name}:/tmp/program.c'
                ], check=True)
                
                # Compile
                compile_result = subprocess.run([
                    'docker', 'exec', self.container_name,
                    'gcc', '-std=c99', '-D_POSIX_C_SOURCE=200809L',
                    '-o', '/tmp/program', '/tmp/program.c'
                ], capture_output=True, text=True, timeout=10)
                
                if compile_result.returncode != 0:
                    os.unlink(source_path)
                    return "", compile_result.stderr, compile_result.returncode
                
                # Execute
                run_result = subprocess.run([
                    'docker', 'exec', self.container_name,
                    '/tmp/program'
                ], capture_output=True, text=True, timeout=5)
                
                os.unlink(source_path)
                return run_result.stdout, run_result.stderr, run_result.returncode
                
        except subprocess.TimeoutExpired:
            return "", "ERROR: Execution timeout", 1
        except Exception as e:
            return "", f"ERROR: {str(e)}", 1
    
    def stop(self):
        """Stop the embedded Linux backend"""
        if self.backend_type == 'docker' and self.running:
            try:
                subprocess.run(['docker', 'stop', self.container_name], check=True)
                self.running = False
            except:
                pass

class POSIXTrainingAppWindows:
    """Windows version of POSIX training app with embedded Linux"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("POSIX: Zero to Hero - Interactive Training (Windows Edition)")
        self.root.geometry("1400x900")
        
        # Initialize backend
        self.backend = MicroLinuxBackend()
        self.backend_ready = False
        
        # Dark mode colors
        self.colors = {
            'bg': '#1e1e1e',
            'fg': '#d4d4d4',
            'select_bg': '#264f78',
            'select_fg': '#ffffff',
            'button_bg': '#0e639c',
            'button_fg': '#ffffff',
            'code_bg': '#2d2d2d',
            'success': '#4ec9b0',
            'error': '#f48771',
            'warning': '#dcdcaa',
            'border': '#3c3c3c',
            'accent': '#007acc',
            'sidebar_bg': '#252526',
            'header_bg': '#2d2d30'
        }
        
        self.root.configure(bg=self.colors['bg'])
        
        # Progress tracking
        self.progress_file = Path.home() / '.posix_training_progress.json'
        self.load_progress()
        
        # Show startup dialog
        self.show_startup_dialog()
    
    def show_startup_dialog(self):
        """Show startup dialog to setup backend"""
        dialog = tk.Toplevel(self.root)
        dialog.title("POSIX Training - Setup")
        dialog.geometry("600x400")
        dialog.configure(bg=self.colors['bg'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (600 // 2)
        y = (dialog.winfo_screenheight() // 2) - (400 // 2)
        dialog.geometry(f'600x400+{x}+{y}')
        
        # Title
        title = tk.Label(
            dialog,
            text="POSIX Training - Windows Edition",
            font=('Arial', 16, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        )
        title.pack(pady=20)
        
        # Info text
        info = tk.Label(
            dialog,
            text="This application requires a Linux backend to run POSIX exercises.\nDetecting your system...",
            font=('Arial', 11),
            bg=self.colors['bg'],
            fg=self.colors['fg'],
            justify='center'
        )
        info.pack(pady=10)
        
        # Status text
        self.status_text = scrolledtext.ScrolledText(
            dialog,
            height=10,
            width=70,
            font=('Courier New', 9),
            bg=self.colors['code_bg'],
            fg=self.colors['fg']
        )
        self.status_text.pack(pady=10, padx=20)
        
        # Progress bar
        self.progress_bar = ttk.Progressbar(
            dialog,
            mode='indeterminate',
            length=500
        )
        self.progress_bar.pack(pady=10)
        
        # Buttons frame
        button_frame = tk.Frame(dialog, bg=self.colors['bg'])
        button_frame.pack(pady=10)
        
        self.continue_button = tk.Button(
            button_frame,
            text="Continue",
            command=lambda: self.finish_startup(dialog),
            bg=self.colors['button_bg'],
            fg=self.colors['button_fg'],
            font=('Arial', 10, 'bold'),
            state='disabled',
            padx=20,
            pady=8
        )
        self.continue_button.pack(side='left', padx=5)
        
        cancel_button = tk.Button(
            button_frame,
            text="Exit",
            command=self.root.quit,
            bg=self.colors['border'],
            fg=self.colors['fg'],
            font=('Arial', 10),
            padx=20,
            pady=8
        )
        cancel_button.pack(side='left', padx=5)
        
        # Start backend setup in thread
        self.progress_bar.start()
        threading.Thread(target=self.setup_backend_thread, daemon=True).start()
    
    def setup_backend_thread(self):
        """Setup backend in background thread"""
        self.log_status("Checking Windows environment...")
        
        if self.backend.check_windows_environment():
            backend = self.backend.backend_type
            self.log_status(f"✓ Found: {backend.upper()}")
            
            if backend == 'wsl2':
                self.log_status("Setting up WSL2 Alpine Linux...")
                if self.backend.start():
                    self.log_status("✓ WSL2 Alpine ready")
                    self.backend_ready = True
                else:
                    self.log_status("⚠ WSL2 needs manual setup")
                    self.log_status("Please install Alpine from Microsoft Store")
            
            elif backend == 'docker':
                self.log_status("Setting up Docker Alpine container...")
                if self.backend.start():
                    self.log_status("✓ Docker container ready")
                    self.backend_ready = True
                else:
                    self.log_status("✗ Docker setup failed")
        else:
            self.log_status("✗ No compatible backend found")
            self.log_status("")
            self.log_status("Please install one of:")
            self.log_status("1. WSL2 + Alpine Linux (Recommended)")
            self.log_status("2. Docker Desktop")
            self.log_status("")
            self.log_status("WSL2 Installation:")
            self.log_status("  wsl --install")
            self.log_status("  Install Alpine from Microsoft Store")
        
        self.progress_bar.stop()
        
        if self.backend_ready:
            self.continue_button.config(state='normal')
            self.log_status("")
            self.log_status("✓ Ready to start training!")
        else:
            self.log_status("")
            self.log_status("Setup required before continuing")
    
    def log_status(self, message):
        """Log message to status window"""
        self.status_text.insert('end', message + '\n')
        self.status_text.see('end')
        self.status_text.update()
    
    def finish_startup(self, dialog):
        """Close startup dialog and show main UI"""
        dialog.destroy()
        self.create_ui()
        self.chapter_tree.selection_set(self.chapter_tree.get_children()[0])
        self.load_chapter(1)
    
    def load_progress(self):
        """Load progress from file"""
        if self.progress_file.exists():
            with open(self.progress_file, 'r') as f:
                self.progress = json.load(f)
        else:
            self.progress = {str(i): {'completed': False, 'score': 0} for i in range(1, 19)}
    
    def save_progress(self):
        """Save progress to file"""
        with open(self.progress_file, 'w') as f:
            json.dump(self.progress, f, indent=2)
    
    def create_ui(self):
        """Create main UI (same as Linux version but uses backend for execution)"""
        # Import the UI from the original app
        # For brevity, reusing same UI code
        # The key difference is in run_code() which uses self.backend
        
        # Create header
        header = tk.Frame(self.root, bg=self.colors['header_bg'], height=60)
        header.pack(fill='x', side='top')
        header.pack_propagate(False)
        
        title_label = tk.Label(
            header,
            text="POSIX: Zero to Hero - Windows Edition (Embedded Linux)",
            font=('Arial', 16, 'bold'),
            bg=self.colors['header_bg'],
            fg=self.colors['accent']
        )
        title_label.pack(side='left', padx=20, pady=15)
        
        # Backend indicator
        backend_label = tk.Label(
            header,
            text=f"Backend: {self.backend.backend_type.upper() if self.backend.backend_type else 'None'}",
            font=('Arial', 10),
            bg=self.colors['header_bg'],
            fg=self.colors['success']
        )
        backend_label.pack(side='right', padx=20)
        
        # Progress
        self.progress_label = tk.Label(
            header,
            text="Progress: 0/18 Chapters",
            font=('Arial', 12),
            bg=self.colors['header_bg'],
            fg=self.colors['warning']
        )
        self.progress_label.pack(side='right', padx=20, pady=15)
        
        # Main container
        main_container = tk.Frame(self.root, bg=self.colors['bg'])
        main_container.pack(fill='both', expand=True)
        
        # Sidebar
        sidebar = tk.Frame(main_container, bg=self.colors['sidebar_bg'], width=300)
        sidebar.pack(fill='y', side='left')
        sidebar.pack_propagate(False)
        
        sidebar_label = tk.Label(
            sidebar,
            text="Chapters",
            font=('Arial', 14, 'bold'),
            bg=self.colors['sidebar_bg'],
            fg=self.colors['fg']
        )
        sidebar_label.pack(pady=10)
        
        # Chapter tree
        tree_frame = tk.Frame(sidebar, bg=self.colors['sidebar_bg'])
        tree_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        tree_scroll = tk.Scrollbar(tree_frame, bg=self.colors['sidebar_bg'])
        tree_scroll.pack(side='right', fill='y')
        
        self.chapter_tree = ttk.Treeview(
            tree_frame,
            yscrollcommand=tree_scroll.set,
            selectmode='browse',
            height=25
        )
        self.chapter_tree.pack(fill='both', expand=True)
        tree_scroll.config(command=self.chapter_tree.yview)
        
        # Style
        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            'Treeview',
            background=self.colors['code_bg'],
            foreground=self.colors['fg'],
            fieldbackground=self.colors['code_bg']
        )
        style.map('Treeview', background=[('selected', self.colors['select_bg'])])
        
        self.populate_chapters()
        self.chapter_tree.bind('<<TreeviewSelect>>', self.on_chapter_select)
        
        # Content area
        content = tk.Frame(main_container, bg=self.colors['bg'])
        content.pack(fill='both', expand=True, side='right')
        
        # Notebook
        self.notebook = ttk.Notebook(content)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Exercise tab (simplified for this example)
        self.exercise_tab = tk.Frame(self.notebook, bg=self.colors['bg'])
        self.notebook.add(self.exercise_tab, text='💻 Exercise')
        
        # Exercise description
        ex_desc_frame = tk.Frame(self.exercise_tab, bg=self.colors['bg'])
        ex_desc_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Label(
            ex_desc_frame,
            text="Exercise Instructions:",
            font=('Arial', 12, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        ).pack(anchor='w')
        
        self.exercise_desc = tk.Text(
            ex_desc_frame,
            height=4,
            wrap=tk.WORD,
            font=('Arial', 10),
            bg=self.colors['code_bg'],
            fg=self.colors['fg']
        )
        self.exercise_desc.pack(fill='x', pady=5)
        
        # Code editor
        editor_frame = tk.Frame(self.exercise_tab, bg=self.colors['bg'])
        editor_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        tk.Label(
            editor_frame,
            text="Your Code:",
            font=('Arial', 12, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        ).pack(anchor='w')
        
        self.code_editor = scrolledtext.ScrolledText(
            editor_frame,
            wrap=tk.NONE,
            font=('Courier New', 10),
            bg=self.colors['code_bg'],
            fg=self.colors['fg'],
            insertbackground=self.colors['warning'],
            tabs=('1c', '2c', '3c', '4c')
        )
        self.code_editor.pack(fill='both', expand=True)
        
        # Buttons
        button_frame = tk.Frame(self.exercise_tab, bg=self.colors['bg'])
        button_frame.pack(fill='x', padx=10, pady=10)
        
        tk.Button(
            button_frame,
            text="▶ Run Code",
            command=self.run_code,
            bg=self.colors['button_bg'],
            fg=self.colors['button_fg'],
            font=('Arial', 10, 'bold'),
            padx=20,
            pady=8
        ).pack(side='left', padx=5)
        
        # Output
        output_frame = tk.Frame(self.exercise_tab, bg=self.colors['bg'])
        output_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        tk.Label(
            output_frame,
            text="Output:",
            font=('Arial', 12, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['accent']
        ).pack(anchor='w')
        
        self.output_text = scrolledtext.ScrolledText(
            output_frame,
            height=8,
            wrap=tk.WORD,
            font=('Courier New', 9),
            bg='#000000',
            fg='#00ff00'
        )
        self.output_text.pack(fill='both', expand=True)
    
    def populate_chapters(self):
        """Populate chapter tree"""
        chapters = {
            'Part I: Philosophy & Environment': [
                (1, 'The Tao of POSIX'),
                (2, 'The Shell Environment'),
                (3, 'Strict Shell Scripting'),
                (4, 'Control Flow Logic'),
                (5, 'Advanced Shell Patterns')
            ],
            'Part II: Text & Data Processing': [
                (6, 'The Language of Patterns (Regex)'),
                (7, 'Stream Editing with sed'),
                (8, 'Data Extraction with awk')
            ],
            'Part III: File System (C API)': [
                (9, 'File System Architecture'),
                (10, 'Basic File I/O'),
                (11, 'Advanced File Operations'),
                (12, 'Directory Management')
            ],
            'Part IV: Process Management': [
                (13, 'The Process Lifecycle'),
                (14, 'Process Relationships'),
                (15, 'Signals and Async Events')
            ],
            'Part V: Communication & Concurrency': [
                (16, 'Inter-Process Communication'),
                (17, 'Shared Memory & Synchronization'),
                (18, 'Network Programming')
            ]
        }
        
        for part, chapter_list in chapters.items():
            part_id = self.chapter_tree.insert('', 'end', text=part, open=True)
            for num, title in chapter_list:
                status = '✓' if self.progress[str(num)]['completed'] else '○'
                self.chapter_tree.insert(
                    part_id,
                    'end',
                    text=f"{status} Chapter {num}: {title}",
                    values=(num,)
                )
    
    def on_chapter_select(self, event):
        """Handle chapter selection"""
        selection = self.chapter_tree.selection()
        if selection:
            item = self.chapter_tree.item(selection[0])
            if item['values']:
                self.load_chapter(item['values'][0])
    
    def load_chapter(self, chapter_num):
        """Load chapter (simplified)"""
        self.current_chapter = chapter_num
        
        exercises = {
            1: {
                'description': 'Write a POSIX-compliant shell script',
                'starter': '#!/bin/sh\n# Your code here\n'
            }
        }
        
        ex = exercises.get(chapter_num, exercises[1])
        self.exercise_desc.delete('1.0', 'end')
        self.exercise_desc.insert('1.0', ex['description'])
        self.code_editor.delete('1.0', 'end')
        self.code_editor.insert('1.0', ex['starter'])
    
    def run_code(self):
        """Run code using embedded Linux backend"""
        if not self.backend_ready:
            messagebox.showerror(
                "Backend Not Ready",
                "Linux backend is not available. Please restart and complete setup."
            )
            return
        
        code = self.code_editor.get('1.0', 'end-1c')
        self.output_text.delete('1.0', 'end')
        self.output_text.insert('1.0', "Executing in embedded Linux...\n\n")
        
        # Determine code type
        if code.strip().startswith('#include') or 'int main' in code:
            stdout, stderr, returncode = self.backend.execute_c(code)
        else:
            stdout, stderr, returncode = self.backend.execute_shell(code)
        
        output = stdout
        if stderr:
            output += f"\n[STDERR]\n{stderr}"
        output += f"\n[Exit Code: {returncode}]"
        
        self.output_text.insert('end', output)
    
    def on_closing(self):
        """Cleanup on close"""
        self.backend.stop()
        self.root.destroy()

def main():
    root = tk.Tk()
    app = POSIXTrainingAppWindows(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()

if __name__ == '__main__':
    main()
