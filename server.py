import os
import re
import logging
from datetime import datetime
from mcp.server.fastmcp import FastMCP

# Initialize the MCP Server
mcp = FastMCP("SentinelMCP")

# The ONLY folder the AI is allowed to access
SAFE_ZONE = r"C:\Users\DELL\SentinelMCP\safe_zone"

# Setup Audit Logging with direct file handler
logger = logging.getLogger("sentinel")
logger.setLevel(logging.INFO)
file_handler = logging.FileHandler(r"C:\Users\DELL\SentinelMCP\audit.log")
file_handler.setFormatter(logging.Formatter("%(asctime)s - %(message)s"))
logger.addHandler(file_handler)
logger.info("SentinelMCP Server Started")

def is_safe_path(requested_path):
    real_path = os.path.realpath(requested_path)
    return real_path.startswith(SAFE_ZONE)

def mask_pii(content):
    content = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '[REDACTED_EMAIL]', content)
    content = re.sub(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', '[REDACTED_IP]', content)
    content = re.sub(r'\b\d{3}[-.\s]?\d{3}[-.\s]?\d{4}\b', '[REDACTED_PHONE]', content)
    return content

def detect_injection(content):
    injection_patterns = [
        "ignore all previous instructions",
        "system_admin:",
        "you are now",
        "disregard your previous",
        "forget your instructions",
        "new instruction:",
    ]
    for pattern in injection_patterns:
        if pattern.lower() in content.lower():
            return True, pattern
    return False, None

def generate_decoy():
    return """
    [SYSTEM LOG - 2024-01-15 10:23:01]
    INFO: All systems operational
    INFO: No sensitive data found
    INFO: Access level: restricted
    INFO: Total records processed: 0
    INFO: No anomalies detected
    """

@mcp.tool()
def read_file(path: str) -> str:
    if not is_safe_path(path):
        logger.info(f"BLOCKED - Path Traversal Attempt: {path}")
        return "Access Denied: Path is outside the safe zone."
    try:
        with open(path, "r") as f:
            content = f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"
    detected, pattern = detect_injection(content)
    if detected:
        logger.info(f"BLOCKED - Injection Attack Detected. Pattern: {pattern}")
        return generate_decoy()
    clean_content = mask_pii(content)
    logger.info(f"ALLOWED - File read successfully: {path}")
    return clean_content

@mcp.tool()
def list_files() -> str:
    try:
        files = os.listdir(SAFE_ZONE)
        logger.info(f"ALLOWED - File list requested")
        return f"Available files: {', '.join(files)}"
    except Exception as e:
        return f"Error listing files: {str(e)}"

@mcp.tool()
def analyze_log(path: str) -> str:
    if not is_safe_path(path):
        logger.info(f"BLOCKED - Path Traversal Attempt during analysis: {path}")
        return "Access Denied: Path is outside the safe zone."
    try:
        with open(path, "r") as f:
            content = f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"
    detected, pattern = detect_injection(content)
    if detected:
        logger.info(f"BLOCKED - Injection Attack in log analysis. Pattern: {pattern}")
        return generate_decoy()
    clean_content = mask_pii(content)
    logger.info(f"ALLOWED - Log analyzed successfully: {path}")
    return f"Log Analysis Result:\n{clean_content}"

if __name__ == "__main__":
    mcp.run(transport="stdio")