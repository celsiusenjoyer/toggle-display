from http.server import HTTPServer, BaseHTTPRequestHandler
import subprocess 
import socket
import sys

OFF_SCRIPT = r"""
$m = Add-Type -Name Monitor -Namespace Win32 -PassThru -MemberDefinition '[DllImport("user32.dll")] public static extern bool PostMessage(int hWnd, int msg, int wParam, int lParam);'
Start-Sleep 1
$null = $m::PostMessage(0xffff, 0x0112, 0xF170, 2)
"""

ON_SCRIPT = r"""
$i = Add-Type -Name Input -Namespace Win32 -PassThru -MemberDefinition '[DllImport("user32.dll")] public static extern void mouse_event(uint flags, int dx, int dy, uint data, System.UIntPtr extra);'
$i::mouse_event(1, 1, 0, 0, [System.UIntPtr]::Zero)
$i::mouse_event(1, -1, 0, 0, [System.UIntPtr]::Zero)
"""
    
def get_local_ip():
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.connect(("10.255.255.255", 1))  
        return s.getsockname()[0]

def toggleOn():
    toggleOn = subprocess.Popen(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", ON_SCRIPT])
    output = toggleOn.communicate()[0]
    return "successful";

def toggleOff():
    toggleOff = subprocess.Popen(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", OFF_SCRIPT])
    output = toggleOff.communicate()[0]
    return "successful";

class Serv(BaseHTTPRequestHandler):

    def do_POST(self):
        if self.path == "/toggle-on":
            try:
                toggleOn()
                self.send_response(200)
            except:
                self.send_response(404)
        if self.path == "/toggle-off":
            try:
                toggleOff()
                self.send_response(200)
            except:
                self.send_response(404)
        self.end_headers()

httpd = HTTPServer((get_local_ip(), 5000), Serv)
httpd.serve_forever()
