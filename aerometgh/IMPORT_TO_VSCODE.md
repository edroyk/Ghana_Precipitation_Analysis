# 📦 How to Import AEROMETgh into VSCode

This guide shows you how to open and start working with the AEROMETgh project in Visual Studio Code.

## Method 1: Open Workspace File (Recommended)

1. **Open VSCode**

2. **Open the Workspace**
   - Click `File` → `Open Workspace from File...`
   - Navigate to the `aerometgh` folder
   - Select `aerometgh.code-workspace`
   - Click `Open`

3. **Install Recommended Extensions**
   - VSCode will prompt you to install recommended extensions
   - Click `Install All` in the popup
   - Wait for extensions to install

4. **You're ready to go!**
   - The workspace is now configured with multiple folders
   - Backend, Frontend, and Root folders are all accessible
   - Recommended settings are applied

## Method 2: Open Folder

1. **Open VSCode**

2. **Open the Folder**
   - Click `File` → `Open Folder...`
   - Navigate to and select the `aerometgh` folder
   - Click `Open`

3. **Install Recommended Extensions**
   - VSCode will show a notification about recommended extensions
   - Click `Install All`

## Next Steps

After opening in VSCode:

### 🚀 Quick Start (Using Docker)

1. **Open Terminal** in VSCode (`` Ctrl+` `` or `View` → `Terminal`)

2. **Run the setup script**:
   ```bash
   # On Mac/Linux:
   ./setup.sh
   
   # On Windows (PowerShell):
   .\setup.ps1
   ```

3. **Choose Docker setup** when prompted

4. **Access the app** at http://localhost:3000

### 🔧 Manual Setup

See `SETUP.md` for detailed manual setup instructions.

## VSCode Features Included

### ✨ Workspace Configuration

- **Multi-root workspace**: Backend and Frontend in separate folders
- **Custom settings**: Auto-format on save, linting enabled
- **File exclusions**: Hide `node_modules`, `__pycache__`, etc.

### 🔌 Recommended Extensions

The workspace recommends these extensions:

1. **Python** - Python language support
2. **Black Formatter** - Python code formatting
3. **Pylance** - Python IntelliSense
4. **Prettier** - Code formatter for JS/TS
5. **ESLint** - JavaScript linting
6. **Tailwind CSS IntelliSense** - Tailwind autocomplete
7. **Docker** - Docker support
8. **Thunder Client** - API testing
9. **Error Lens** - Inline error display

### 🐛 Debug Configurations

Pre-configured debug setups:

- **Python: FastAPI** - Debug the backend
- **Next.js: debug server-side** - Debug Next.js server
- **Next.js: debug client-side** - Debug in browser
- **Full Stack** - Debug both simultaneously

To use:
1. Go to Run and Debug (Ctrl+Shift+D)
2. Select configuration from dropdown
3. Press F5 to start debugging

### ⌨️ Keyboard Shortcuts

Useful shortcuts:

- `` Ctrl+` `` - Toggle terminal
- `Ctrl+Shift+D` - Open debug panel
- `Ctrl+Shift+E` - Open file explorer
- `Ctrl+Shift+F` - Search across files
- `Ctrl+Shift+P` - Command palette
- `F5` - Start debugging
- `Ctrl+B` - Toggle sidebar

## File Structure Overview

```
aerometgh/
├── 📁 backend/              # FastAPI backend
│   ├── 📁 app/
│   │   ├── 📁 routers/     # API routes
│   │   ├── 📄 models.py    # Database models
│   │   ├── 📄 schemas.py   # Data validation
│   │   └── 📄 main.py      # FastAPI app
│   ├── 📄 requirements.txt
│   └── 📄 .env.example
│
├── 📁 frontend/             # Next.js frontend
│   ├── 📁 src/
│   │   ├── 📁 app/         # Pages
│   │   ├── 📁 components/  # React components
│   │   └── 📁 lib/         # Utilities
│   ├── 📄 package.json
│   └── 📄 .env.local.example
│
├── 📁 .vscode/              # VSCode config
│   ├── 📄 settings.json    # Workspace settings
│   ├── 📄 extensions.json  # Recommended extensions
│   └── 📄 launch.json      # Debug configs
│
├── 📄 docker-compose.yml    # Docker setup
├── 📄 README.md            # Main documentation
├── 📄 SETUP.md             # Setup guide
├── 📄 FEATURES.md          # Feature list
└── 📄 aerometgh.code-workspace  # VSCode workspace
```

## Common Tasks in VSCode

### Running the Application

**Option 1: Using Terminals**
1. Open terminal (`` Ctrl+` ``)
2. Click `+` to create new terminals
3. In Terminal 1:
   ```bash
   cd backend
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   uvicorn app.main:app --reload
   ```
4. In Terminal 2:
   ```bash
   cd frontend
   npm run dev
   ```

**Option 2: Using Debug**
1. Press `Ctrl+Shift+D`
2. Select "Full Stack" from dropdown
3. Press `F5`
4. Both backend and frontend start with debugging enabled

### Testing APIs

1. Install Thunder Client extension
2. Click Thunder Client icon in sidebar
3. Create new requests
4. Test endpoints at http://localhost:8000

### Viewing Logs

- Terminal output shows both backend and frontend logs
- Use Thunder Client to inspect API responses
- Check browser console for frontend errors

## Tips for Productivity

1. **Use the integrated terminal** - No need to switch to external terminal

2. **Split editors** - View backend and frontend code side-by-side
   - Right-click file tab → `Split Right`

3. **Quick file navigation** - `Ctrl+P` to quickly open files

4. **Search across project** - `Ctrl+Shift+F` to find anything

5. **Git integration** - Source Control panel (`Ctrl+Shift+G`)

6. **Extensions** - Explore Extensions (`Ctrl+Shift+X`) for more tools

## Troubleshooting

### Extensions not installing
- Check internet connection
- Restart VSCode
- Install manually from Extensions panel

### Python not detected
- Ensure Python is in PATH
- Select interpreter: `Ctrl+Shift+P` → "Python: Select Interpreter"

### Terminal not working
- Try different shell: `Ctrl+Shift+P` → "Terminal: Select Default Profile"

### Debug not working
- Check launch.json configuration
- Ensure dependencies are installed
- Verify ports are not in use

## Need Help?

- Check `SETUP.md` for setup issues
- See `README.md` for feature documentation
- Review `FEATURES.md` for what's implemented

---

**Happy coding in VSCode! 🎉**

For any issues, check the documentation or create an issue on GitHub.
