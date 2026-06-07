import subprocess
import os
import sys
from mcp.server.fastmcp import FastMCP

# Initialize the MCP Server
mcp = FastMCP("Protocol_SIFT_Mini")

# 🚀 DYNAMIC WORKSPACE RESOLVER
# This automatically calculates the exact folder where this script is running
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def resolve_path(target_path: str) -> str:
    """
    Smarter Path Handler: If the judge provides a full absolute path, use it.
    If they provide just a filename (e.g., 'test.pcapng'), look inside the script's folder.
    """
    if os.path.isabs(target_path):
        return target_path
    return os.path.join(BASE_DIR, target_path)

# Foolproof Path Auto-Detection for Windows Binary Deployments
TSHARK_PATH = r"C:\Program Files\Wireshark\tshark.exe" if os.path.exists(r"C:\Program Files\Wireshark\tshark.exe") else "tshark"
FLS_PATH = r"C:\TSK\bin\fls.exe" if os.path.exists(r"C:\TSK\bin\fls.exe") else "fls"

# Dynamically map vol.exe based on the running Python environment's location
PYTHON_DIR = os.path.dirname(sys.executable)
VOL_PATH = os.path.join(PYTHON_DIR, "Scripts", "vol.exe")
if not os.path.exists(VOL_PATH):
    VOL_PATH = "vol" 

@mcp.tool()
def run_volatility(memory_image: str, plugin: str) -> str:
    """
    LOCAL WINDOWS HOST TOOL: Runs Volatility 3 natively on a local Windows machine.
    Accepts absolute paths or filenames located within the server directory.
    """
    resolved_image = resolve_path(memory_image)
    
    if not os.path.exists(resolved_image):
        return f"Error: Memory image not found at {resolved_image}"
        
    try:
        cmd = [VOL_PATH, "-f", resolved_image, plugin]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True, shell=True, stdin=subprocess.DEVNULL)
        return result.stdout
    except subprocess.CalledProcessError as e:
        return f"Tool Execution Failed. Error: {e.stderr}"

@mcp.tool()
def analyze_pcap_tshark(pcap_file: str, display_filter: str = "") -> str:
    """
    LOCAL WINDOWS HOST TOOL: Runs TShark natively on a local Windows machine to parse network packets.
    Accepts absolute paths or filenames located within the server directory.
    """
    resolved_pcap = resolve_path(pcap_file)
    
    if not os.path.exists(resolved_pcap):
        return f"Error: PCAP file not found at {resolved_pcap}"
        
    cmd = [TSHARK_PATH, "-r", resolved_pcap]
    if display_filter:
        cmd.extend(["-Y", display_filter])
        
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True, shell=True, stdin=subprocess.DEVNULL)
        output = result.stdout
        if len(output) > 10000:
            return output[:10000] + "\n...[OUTPUT TRUNCATED FOR CONTEXT SIZE]..."
        return output
    except subprocess.CalledProcessError as e:
        return f"TShark Execution Failed. Error: {e.stderr}"

@mcp.tool()
def run_fls(image_file: str, partition_offset: str = "0", fstype: str = "") -> str:
    """
    LOCAL WINDOWS HOST TOOL: Runs The Sleuth Kit 'fls' natively on a local Windows machine.
    Accepts absolute paths or filenames located within the server directory.
    """
    resolved_image = resolve_path(image_file)
    
    if not os.path.exists(resolved_image):
        return f"Error: Image file not found at {resolved_image}"
        
    cmd = [FLS_PATH, "-o", partition_offset]
    if fstype:
        cmd.extend(["-f", fstype])
    cmd.append(resolved_image)
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True, shell=True, stdin=subprocess.DEVNULL)
        return result.stdout[:10000] 
    except subprocess.CalledProcessError as e:
        return f"FLS Execution Failed. Error: {e.stderr}"

if __name__ == "__main__":
    mcp.run()