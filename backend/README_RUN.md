# Running the Backend

## Quick Start

Simply run the PowerShell script from the backend directory:

```powershell
cd C:\my-web\EquipXchange\backend
.\run_backend.ps1
```

Or from anywhere:

```powershell
C:\my-web\EquipXchange\backend\run_backend.ps1
```

## What the Script Does

1. ✅ Checks Python installation
2. ✅ Creates/activates virtual environment
3. ✅ Installs all dependencies from `requirements.txt`
4. ✅ Runs database migrations
5. ✅ Starts Django development server on `0.0.0.0:8000`

## Server URLs

Once running, the server will be available at:

- **Local:** http://localhost:8000
- **Network:** http://10.183.67.16:8000
- **Health Check:** http://localhost:8000/api/health/

## Manual Start (Alternative)

If you prefer to run manually:

```powershell
cd C:\my-web\EquipXchange\backend
.\.venv\Scripts\Activate.ps1
python manage.py migrate
python manage.py runserver 0.0.0.0:8000
```

## Troubleshooting

### "Site can't be reached"

1. Make sure the script completed successfully
2. Check that the server is running (you should see "Starting development server" in the terminal)
3. Try accessing http://127.0.0.1:8000/api/health/ directly
4. Check Windows Firewall isn't blocking port 8000

### "Execution Policy" Error

If you get an execution policy error, run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Port Already in Use

If port 8000 is already in use, stop the existing process or change the port:

```powershell
python manage.py runserver 0.0.0.0:8001
```

