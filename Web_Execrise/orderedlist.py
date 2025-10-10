from http.server import HTTPServer, BaseHTTPRequestHandler
content = """
<html>
<head>
<title>Ordered List</title>
<style>
	ol{
		color:blue;
	}
</style>
</head>
<body>
<h2 style="color:red;">List</h2>
<h3 style="color:green;">Ordered List</h3>
<list>
<ol type="I">
	<li>One</li>
	<li>Two</li>
	<li>Three</li>
	<li>Four</li>
</ol>
</list>
</body>
</html>
"""
class SimpleWebServer(BaseHTTPRequestHandler):
    def do_GET(self):
        print("request received")
        self.send_response(200)
        self.send_header('content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(content.encode())
server_address = ('',8001)
httpd = HTTPServer(server_address,SimpleWebServer)
print("my webserver is running...")
httpd.serve_forever()