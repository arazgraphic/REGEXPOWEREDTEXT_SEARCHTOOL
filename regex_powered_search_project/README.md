Regex-Powered Text Search Tool 

A desktop GUI application for searching and replacing text in files or folders using regular expressions. Designed to help users quickly find and manage text patterns across multiple files.

Team Members 
- Fatima Zara Yusuf
- Fatima Yusuf Hamman
- Musa Muhammad Sani
- Abubakar Kabir Garba
- Favour Lawrence Ejiogu
- Jaja Pastor Daniel
- Tiara Bello
- Daniel Bulus.

 Getting Started 

 Prerequisites  
- Python 3.x installed on your system.  
- (Optional but recommended) Use a virtual environment to manage project dependencies.

 Setup Instructions  
1. Open your terminal or command prompt.  
2. Navigate to the project folder.  
3. Create a virtual environment (if not already created)
4. Activate the virtual environment:
- On Windows:
  
  venv\Scripts\activate
  
- On macOS/Linux:
  
  source venv/bin/activate
  
5. Run the application:


 How to Use the App 

 1. Select File or Folder  - Click the *Browse* button and choose a file or an entire folder containing text files.

2. Enter Regex Pattern  - In the "Enter Regex Pattern" field, type the expression you want to search.  
- Examples:
- hello
- \d+ (matches numbers)
- ^Error: (matches lines starting with "Error:")

3. Enter Replacement Text (Optional)  - Fill in this box if you want to replace the found matches with specific text.  

- Leave it empty if you only want to search.

4. Set Regex Flags (Optional)  
- *IGNORECASE*: Match letters regardless of case.  
- *MULTILINE*: Treat string as multiple lines so ^ and $ match start/end of every line.

 5. Search  - Click *Search* to display all matches in the list below with file names and line numbers.

 6. View Match Context  
-Click on a result item to see the full line with the matched text highlighted.

7. Export Results  - Use the *Export Results* button to save your search results into a text file.

8. Replace Matches  - After entering replacement text, click *Replace Matches* to replace all found matches in the files.  
- Confirm the prompt to apply changes.

9. Undo Replacements  
- Use the *Undo Replacements* button to revert the last changes made by replacements.

---

 Packaging 

To package the app for distribution


 Notes for Sharing 

Each user who receives the app's source code should create and activate their own virtual environment and install any dependencies, even if you have done so yourself. This ensures the environment is clean, consistent, and avoids conflicts with other Python projects.

---

Contact

For questions, suggestions, or contributions, please contact the project team lead
09027832436

---

Thank you for using the Regex-Powered Text Search Tool!
