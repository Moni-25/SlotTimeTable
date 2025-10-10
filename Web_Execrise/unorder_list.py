from http.server import HTTPServer, BaseHTTPRequestHandler
content = """
<html>
<head>
<title>Unordered List</title>
<style>
	ul{
        list-style-type: square;
	}
</style>
</head>
<body>
<h2 style="color:red;">List</h2>
<h3 style="color:green;">Unrdered List</h3>
<list>
<ul>
    <li>Apple</li>
	<li>Mango</li>
	<li>Grapes</li>
	<li>Pineapple</li>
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
server_address = ('',8000)
httpd = HTTPServer(server_address,SimpleWebServer)
print("my webserver is running...")
httpd.serve_forever()