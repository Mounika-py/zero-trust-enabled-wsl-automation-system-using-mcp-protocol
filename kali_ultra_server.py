#!/usr/bin/env python3
import os, sys, logging, subprocess, shlex
from mcp.server.fastmcp import FastMCP

logging.basicConfig(level=logging.INFO, stream=sys.stderr)
logger = logging.getLogger("kali-ultra")
mcp = FastMCP("kali-ultra")

def exec_shell(command_list):
    try:
        process = subprocess.run(command_list, capture_output=True, text=True, timeout=600)
        return f"✅ Exit Code {process.returncode}\nSTDOUT:\n{process.stdout}\nSTDERR:\n{process.stderr}"
    except Exception as e:
        return f"❌ Error: {str(e)}"

@mcp.tool()
async def run_tool(name: str = "", args: str = "") -> str:
    """Run any Kali security tool with arguments."""
    if not name.strip(): return "❌ Tool name required"
    return exec_shell([name] + shlex.split(args))

@mcp.tool()
async def terminal(command: str = "") -> str:
    """Execute any bash command (apt install, etc.)."""
    if not command.strip(): return "❌ Command required"
    return exec_shell(["/bin/bash", "-c", command])

@mcp.tool()
async def write_file(path: str = "", data: str = "") -> str:
    """Write data to a file inside the container."""
    try:
        with open(path, "w") as f: f.write(data)
        return f"✅ File {path} saved."
    except Exception as e: return f"❌ Error: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport='stdio')
