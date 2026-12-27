from http.server import HTTPServer, BaseHTTPRequestHandler
import subprocess 

def toggleOn():
    toggleOn = subprocess.Popen(["xset", "dpms", "force", "on"], stdout=subprocess.PIPE)
    output = toggleOn.communicate()[0]
    return "successful";

def toggleOff():
    toggleOff = subprocess.Popen(["xset", "dpms", "force", "off"], stdout=subprocess.PIPE)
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

httpd = HTTPServer(("192.168.1.157", 5000), Serv)
httpd.serve_forever()
