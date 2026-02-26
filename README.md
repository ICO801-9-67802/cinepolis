# Cinepoliss Ticket Calculator

This is a simple Flask application to calculate ticket prices for a fictional Cinepolis cinema.

## Setup

1. **Activate the virtual environment** (already created in the project):
   ```powershell
   cd "C:\Users\omich\Desktop\801-9\Control de Procesos\cinepoliss\cinepoliss"
   .\.venv\Scripts\Activate.ps1   # use PowerShell
   ```

2. **Install dependencies**:
   ```powershell
   python -m pip install -r requirements.txt
   ```

   The `requirements.txt` lists all packages required by the app.

3. **Run the application**:
   ```powershell
   python app.py
   ```

   Navigate to http://127.0.0.1:5000 in your browser to use the form.

## Notes

- Always launch the server using the Python interpreter from the virtual environment; using the system Python results in `ModuleNotFoundError: No module named 'flask'`.
- To add new packages, install them with `python -m pip install <package>` while the venv is activated, and then update `requirements.txt` with:
  ```powershell
  python -m pip freeze > requirements.txt
  ```

Enjoy! 😊
