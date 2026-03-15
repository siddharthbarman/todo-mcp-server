# TODO MCP Server
The todo-mcp-server project is a sample implementation of an MCP (Model Context Protocol) server built in Python. The main 

# Project setup

## Pre-requisites
- Python 3.14 & above

## Create a virtual environment
```
python -m venv .\venv
```

## Install the main dependencies
```
pip install mcp
pip install uvicorn
```

## Run the MCP server
Start the MCP using the follwing commands:
```
venv\Scripts\activate
cd source
python todo_mcp_server.py
```

The MCP server is running locally and is interacting using stdin and stdout. It is not available over the network. MCPs use JSON RPC for message exchange.

We need to call the initialize request first. This can be done by pasting the following string into the stdin:
```
{"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "1.0", "clientInfo": {"name": "InteractiveMCPClient", "version": "1.0"}, "capabilities": {}}}
```

We should see a response like this:
```
{
    "id": 1,
    "jsonrpc": "2.0",
    "result": {
        "capabilities": {
            "experimental": {
            },
            "prompts": {
                "listChanged": false
            },
            "resources": {
                "listChanged": false,
                "subscribe": false
            },
            "tools": {
                "listChanged": false
            }
        },
        "protocolVersion": "2025-11-25",
        "serverInfo": {
            "name": "ToDo MCP Server",
            "version": "1.26.0"
        }
    }
}
```

We can try requesting for the list of todo items next:
```
{"jsonrpc": "2.0", "id": 3, "method": "resources/read", "params": {"uri": "todos://list"}}
```

We should get a response like this:
```
{
    "id": 3,
    "jsonrpc": "2.0",
    "method": "resources/read",
    "params": {
        "uri": "todos://list"
    }
}
```

# The MCP client
A client application for calling the MCP server is available in the form of todo_mcp_client.py. This application makes it easy to send requests to the server in a programmatic way.

Run the mcp client as follows:
```
venv\Scripts\activate
cd source
python todo_mcp_client.py
```

# Connecting to Claude Desktop

## Setting up
- Start Claude Desktop
- Select File -> Settings
- Select "Developer" item present on the left side
- Click the "Edit Config" button
- In the Explorer window edit the "claude_desktop_config.json" file in notepad

![Settings UI](claude-desktop-settings.png)

- Restart Claude Desktop.
- The "Todo MCP" local MCP server should be listed in the "Developer" section
![Settings UI](todo-mcp-registered.png)


## Using the integration
Once the MCP is listed in Claude Desktop, the host can now inject the tool definitions into the hosted model which is Claude Sonnect 4.6.

The model decides if a tool can fulfill a request based on the on-going conversation.

### Creating a todo list item
```
Create a todo list item "Complete creating MCP server" by "15 March 2026".
```
![Create todo item](claude-create-todo-item.png)

### List all my todo items
```
List all my to do items
```
![Claude interaction with local MCP](claude-interaction.png)





