# Linux X11 Setup

### Edit systemd service
```bash
nano toggle-display.service
```
In toggle-display.service, replace every instance of "<PATH>" with the path to the toggle-display directory.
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
