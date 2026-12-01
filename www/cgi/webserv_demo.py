#!/usr/bin/env python3
import os
import sys
import math
from urllib.parse import parse_qs


def first_value(values, key, fallback=""):
    entries = values.get(key, [])
    if entries:
        return entries[0]
    return fallback


method = os.environ.get("REQUEST_METHOD", "unknown")
query_string = os.environ.get("QUERY_STRING", "")
query_values = parse_qs(query_string, keep_blank_values=True)

content_length = os.environ.get("CONTENT_LENGTH", "0") or "0"
try:
    body_length = int(content_length)
except ValueError:
    body_length = 0

body_bytes = sys.stdin.buffer.read(body_length) if body_length > 0 else b""
body = body_bytes.decode("utf-8", errors="replace")
content_type = os.environ.get("CONTENT_TYPE", "(not set)")
demo_header = os.environ.get("HTTP_X_WEBSERV_DEMO", "(not set)")

if method == "POST":
    values = parse_qs(body, keep_blank_values=True)
else:
    values = query_values

left_text = first_value(values, "a", "0")
right_text = first_value(values, "b", "0")
operation = first_value(values, "operation", "add")
symbols = {
    "add": "+",
    "subtract": "-",
    "multiply": "*",
    "divide": "/",
}

try:
    left = float(left_text)
    right = float(right_text)
    if not math.isfinite(left) or not math.isfinite(right):
        raise ValueError("Please enter finite numbers.")
    if operation == "add":
        answer = left + right
    elif operation == "subtract":
        answer = left - right
    elif operation == "multiply":
        answer = left * right
    elif operation == "divide":
        if right == 0:
            raise ValueError("Division by zero is undefined.")
        answer = left / right
    else:
        raise ValueError("Unknown operation.")
    if not math.isfinite(answer):
        raise ValueError("The result is outside the calculator's range.")
    calculation = (
        "Calculation: " + format(left, ".10g") + " " + symbols[operation]
        + " " + format(right, ".10g") + " = " + format(answer, ".10g")
    )
except ValueError as error:
    calculation = "Calculation error: " + str(error)

sys.stdout.write("Content-Type: text/plain; charset=utf-8\r\n\r\n")
sys.stdout.write("Webserv CGI calculator\n")
sys.stdout.write(calculation + "\n")
sys.stdout.write("\nRequest details received by the CGI script:\n")
sys.stdout.write("REQUEST_METHOD: " + method + "\n")
sys.stdout.write("QUERY_STRING: " + (query_string or "(empty)") + "\n")
sys.stdout.write("X-Webserv-Demo: " + demo_header + "\n")
sys.stdout.write("CONTENT_TYPE: " + content_type + "\n")
sys.stdout.write("CONTENT_LENGTH: " + str(len(body_bytes)) + "\n")
sys.stdout.write("Body: " + (body if body else "(empty)") + "\n")
