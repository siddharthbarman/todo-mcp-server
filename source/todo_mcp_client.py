import subprocess
import json

# Globals
PYTHON_EXE = "D:\\Work\\Github\\todo-mcp-server\\venv\\Scripts\\python.exe"
req_id = 0


def get_next_req_id():
    """Generate a unique request ID."""
    global req_id
    req_id += 1
    return req_id


def start_mcp_server():
    """Start the MCP server process."""    
    print("Using: [" + PYTHON_EXE + "]")
    proc = subprocess.Popen(
        [PYTHON_EXE, "todo_mcp_server.py"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        text=True
    )
    return proc


def send_request(proc, method: str, params: dict):
    """Send a JSON-RPC request to the MCP server."""
    request = {
        "jsonrpc": "2.0",
        "id": get_next_req_id(),
        "method": method,
        "params": params
    }
    request_str = json.dumps(request)
    print(f"Sending request: {request_str}")
    proc.stdin.write(request_str + "\n")
    proc.stdin.flush()
    response = proc.stdout.readline()
    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return response


def initialize_mcp(proc, req_id: int):
    """Send the initialize request and wait for the response."""
    resp = send_request(proc, "initialize", {
        "protocolVersion": "1.0", 
        "clientInfo": {"name": "InteractiveMCPClient", "version": "1.0"}, 
        "capabilities": {}
    })
    print("Response:")
    print(resp)


def add_todo_item(proc, req_id: int, reminder_item: str, finish_by: str, completed=False):
    """Send a request to add a to-do item."""
    resp = send_request(proc, "tools/call", {
        "name": "add_todo_items",
        "arguments": {"reminder_item": reminder_item, "finish_by": finish_by}
    })
    print("Response:")
    print(resp)


def read_todo_items(proc, req_id: int):
    resp = send_request(proc, "resources/read", {"uri": "todos://list"})
    print("Response:")
    print(resp)
    

def mark_item_completed(proc, req_id: int, item_id: int):
    resp = send_request(proc, "tools/call", {
        "name": "mark_as_completed",
        "arguments": {"item_id": item_id}
    })
    print("Response:")
    print(resp)


def main():
    proc = start_mcp_server()
    initialize_mcp(proc, 0)  
    add_todo_item(proc, 1, "Buy groceries", "2026-03-25")
    read_todo_items(proc, 2)
    mark_item_completed(proc, 3, 1)
    read_todo_items(proc, 4)


if __name__ == "__main__":
    main()
