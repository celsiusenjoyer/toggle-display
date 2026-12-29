# Windows 11 Setup

### Run minimized 
Replace PATH with the path to the toggle-display directory, then paste the lines into PowerShell:
```PowerShell
$dir = "PATH\toggle-display"
$python = python -c "import sys; print(sys.executable)"
$path = Join-Path ([Environment]::GetFolderPath("Startup")) "ToggleDisplay.lnk"

$s = (New-Object -ComObject WScript.Shell).CreateShortcut($path)
$s.TargetPath = Join-Path (Split-Path $python) "pythonw.exe"
$s.Arguments = "`"$dir\toggle-display-win11.py`""
$s.WorkingDirectory = $dir
$s.Save()

Invoke-Item $path
```

### Start and stop process
Start:
```PowerShell
Invoke-Item (Join-Path ([Environment]::GetFolderPath("Startup")) "ToggleDisplay.lnk")
```
Stop:
```PowerShell
Stop-Process -Id (Get-NetTCPConnection -LocalPort 5000 -State Listen).OwningProcess
```

# Linux X11 Setup

### Edit systemd service
```bash
nano toggle-display.service
```
In toggle-display.service, replace every instance of "PATH" with the path to the toggle-display directory.
### Copy systemd service
```bash
cp toggle-display.service /home/<username>/.config/systemd/user
```

### Reload, enable, restart
```bash
systemctl --user daemon-reload
systemctl --user enable --now toggle-display
systemctl --user restart --now toggle-display
```

### Xprofile
```bash
nano ~/.xprofile
```
Paste the following lines:
```bash
systemctl --user import-environment DISPLAY XAUTHORITY
systemctl --user restart toggle-display
```
