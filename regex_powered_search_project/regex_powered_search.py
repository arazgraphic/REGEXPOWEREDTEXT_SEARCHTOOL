import os
import re
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

class SearchResult:
    def __init__(self, file_path, line_num, line_text, match_span):
        self.file_path = file_path
        self.line_num = line_num
        self.line_text = line_text
        self.match_span = match_span

class SearchJob:
    def __init__(self, root_path, pattern, flags=0):
        self.root_path = root_path
        self.pattern = re.compile(pattern, flags)
        self.results = []

    def search_file(self, file_path):
        with open(file_path, encoding='utf-8', errors='ignore') as file:
            for i, line in enumerate(file, 1):
                for match in self.pattern.finditer(line):
                    self.results.append(
                        SearchResult(file_path, i, line.rstrip('\n'), match.span())
                    )

    def run(self):
        self.results.clear()
        if os.path.isfile(self.root_path):
            self.search_file(self.root_path)
        else:
            for root, _, files in os.walk(self.root_path):
                for file in files:
                    try:
                        full_path = os.path.join(root, file)
                        self.search_file(full_path)
                    except Exception as e:
                        print(f"Cannot read {file}: {e}")

class RegexSearchApp:
    def __init__(self, master):
        self.master = master
        self.master.title("Regex-Powered Text Search Tool")
        self.master.geometry("900x700")

        # Path input
        self.path_var = tk.StringVar()
        tk.Label(master, text="Select File or Folder:").pack(anchor='w', padx=5, pady=2)
        frame_path = tk.Frame(master)
        frame_path.pack(fill='x', padx=5)
        self.entry_path = tk.Entry(frame_path, textvariable=self.path_var, width=80)
        self.entry_path.pack(side='left', fill='x', expand=True)
        tk.Button(frame_path, text="Browse", command=self.browse).pack(side='left', padx=5)

        # Regex pattern input
        tk.Label(master, text="Enter Regex Pattern:").pack(anchor='w', padx=5, pady=2)
        self.pattern_var = tk.StringVar()
        self.entry_pattern = tk.Entry(master, textvariable=self.pattern_var, width=80)
        self.entry_pattern.pack(padx=5, fill='x')

        # Replacement input
        tk.Label(master, text="Enter Replacement Text:").pack(anchor='w', padx=5, pady=2)
        self.replace_var = tk.StringVar()
        self.entry_replace = tk.Entry(master, textvariable=self.replace_var, width=80)
        self.entry_replace.pack(padx=5, fill='x')

        # Flags checkbuttons
        self.ignorecase_var = tk.IntVar()
        self.multiline_var = tk.IntVar()
        flags_frame = tk.Frame(master)
        flags_frame.pack(anchor='w', padx=5)
        tk.Checkbutton(flags_frame, text="IGNORECASE", variable=self.ignorecase_var).pack(side='left')
        tk.Checkbutton(flags_frame, text="MULTILINE", variable=self.multiline_var).pack(side='left')

        # Buttons: Search, Export, Replace, Undo
        buttons_frame = tk.Frame(master)
        buttons_frame.pack(pady=5)
        tk.Button(buttons_frame, text="Search", command=self.search).pack(side='left', padx=10)
        tk.Button(buttons_frame, text="Export Results", command=self.export_results).pack(side='left', padx=10)
        tk.Button(buttons_frame, text="Replace Matches", command=self.replace_matches).pack(side='left', padx=10)
        tk.Button(buttons_frame, text="Undo Replacements", command=self.undo_replacements).pack(side='left', padx=10)

        # Results label and listbox
        self.results_label = tk.Label(master, text="No search performed yet.")
        self.results_label.pack(anchor='w', padx=5)
        self.results_listbox = tk.Listbox(master, height=20)
        self.results_listbox.pack(fill='both', expand=True, padx=5)
        self.results_listbox.bind('<<ListboxSelect>>', self.show_match_context)

        # Context text box
        self.context_text = scrolledtext.ScrolledText(master, height=12, state='disabled', wrap='word')
        self.context_text.pack(fill='both', expand=True, padx=5, pady=5)

        self.matches = []
        self.original_file_contents = {}

    def browse(self):
        path = filedialog.askdirectory() or filedialog.askopenfilename()
        if path:
            self.path_var.set(path)

    def search(self):
        path = self.path_var.get()
        pattern = self.pattern_var.get()
        flags = 0
        if self.ignorecase_var.get():
            flags |= re.IGNORECASE
        if self.multiline_var.get():
            flags |= re.MULTILINE

        if not path or not pattern:
            messagebox.showerror("Input Error", "Please select a file/folder and enter a regex pattern.")
            return

        try:
            job = SearchJob(path, pattern, flags)
            job.run()
            self.matches = job.results
            self.results_listbox.delete(0, tk.END)
            self.results_label.config(text=f"Total Matches Found: {len(self.matches)}")
            for match in self.matches:
                display_text = f"{os.path.basename(match.file_path)} (Line {match.line_num}): ...{match.line_text.strip()}..."
                self.results_listbox.insert(tk.END, display_text)
            self.context_text.config(state='normal')
            self.context_text.delete('1.0', tk.END)
            self.context_text.config(state='disabled')

        except re.error as err:
            messagebox.showerror("Regex Error", f"Invalid regex pattern: {err}")

    def show_match_context(self, event):
        selection = self.results_listbox.curselection()
        if not selection:
            return
        index = selection[0]
        match = self.matches[index]
        self.context_text.config(state='normal')
        self.context_text.delete('1.0', tk.END)
        header = f"File: {match.file_path}\nLine Number: {match.line_num}\n\n"
        self.context_text.insert(tk.END, header)
        start, end = match.match_span
        line = match.line_text
        self.context_text.insert(tk.END, line)
        self.context_text.tag_add("highlight", f"2.{start}", f"2.{end}")
        self.context_text.tag_config("highlight", background="yellow")
        self.context_text.config(state='disabled')

    def export_results(self):
        if not self.matches:
            messagebox.showinfo("Export", "No matches to export.")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt",
                                                 filetypes=[("Text Files", ".txt"), ("All Files", ".*")])
        if file_path:
            try:
                with open(file_path, "w", encoding="utf-8") as f:
                    for match in self.matches:
                        line = f"{match.file_path} (Line {match.line_num}): {match.line_text}\n"
                        f.write(line)
                messagebox.showinfo("Export", f"Results exported to {file_path}")
            except Exception as e:
                messagebox.showerror("Export Error", f"Failed to export results: {e}")

    def replace_matches(self):
        replacement = self.replace_var.get()
        if not self.matches:
            messagebox.showinfo("Replace", "No matches to replace.")
            return
        if not replacement:
            messagebox.showinfo("Replace", "Please enter replacement text.")
            return

        if messagebox.askyesno("Confirm Replace",
                               f"Are you sure you want to replace {len(self.matches)} matches in the files?"):

            # Backup original contents for undo
            self.original_file_contents = {}

            files_to_modify = set()
            for match in self.matches:
                filepath = match.file_path
                if filepath not in self.original_file_contents:
                    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                        self.original_file_contents[filepath] = f.read()
                files_to_modify.add(filepath)

            pattern = self.pattern_var.get()
            flags = 0
            if self.ignorecase_var.get():
                flags |= re.IGNORECASE
            if self.multiline_var.get():
                flags |= re.MULTILINE

            for filepath in files_to_modify:
                original_content = self.original_file_contents[filepath]
                new_content = re.sub(pattern, replacement, original_content, flags=flags)
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)

            messagebox.showinfo("Replace", f"Replaced matches in {len(files_to_modify)} file(s).")

            # Clear matches and UI
            self.matches = []
            self.results_listbox.delete(0, tk.END)
            self.results_label.config(text="No matches after replacement.")
            self.context_text.config(state='normal')
            self.context_text.delete('1.0', tk.END)
            self.context_text.config(state='disabled')

    def undo_replacements(self):
        if hasattr(self, 'original_file_contents') and self.original_file_contents:
            for file_path, content in self.original_file_contents.items():
                with open(file_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            messagebox.showinfo("Undo", "Replacements undone successfully.")
            self.original_file_contents = {}
        else:
            messagebox.showinfo("Undo", "Nothing to undo.")

if __name__ == "__main__":
    root = tk.Tk()
    app = RegexSearchApp(root)
    root.mainloop()
