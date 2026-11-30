*This project has been created as part of the 42 curriculum by jmcgrane, skramer, otanovic.*

# Webserv

## Description

Webserv is a small HTTP server written in C++. It uses poll() to handle
multiple client connections and supports GET, POST, and DELETE requests. The
server can serve static files, accept uploads, run CGI programs, and load
server and route settings from a configuration file.

## Instructions

Build the server from the project root:

make

Start it with a configuration file:

./webserv epic.conf

The supplied epic.conf listens on ports 2020 and 8080. Stop the server with
Ctrl-C. Configuration paths are read relative to the directory where the
server is started.

The listen directive accepts a port to listen on all IPv4 interfaces, or an
IPv4 address and port separated by a colon, for example
`listen 127.0.0.1:8080;`.

To run seige use:
siege -b -c 10 -r 20 http://127.0.0.1:2020/
10 concurrent clients with 20 requests each. 
siege -b -c 10 -t 1M http://127.0.0.1:2020/
This is a 1 minute test

Basic curl tests:
curl -i http://localhost:8080/
curl -i --data-binary 'wazzzzzzzaaaaa' http://localhost:8080/upload/wazza.txt
curl -i http://localhost:8080/upload/wazza.txt
curl -i -X DELETE http://localhost:8080/upload/wazza.txt

## Resources

- [RFC 9110: HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110.html)
- [RFC 3875: The Common Gateway Interface (CGI)](https://www.rfc-editor.org/rfc/rfc3875.html)
- Reading poll(2), socket(2), recv(2), and send(2) manual pages
- The 42 Webserv subject

AI tools were used as a debugging and code-review aid. They helped investigate
the poll-based request and response handling in the server and
large CGI request handling.
