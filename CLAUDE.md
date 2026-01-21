# Kali Ultra Implementation Details

## Environment
- **Base**: Kali Linux Rolling
- **User**: Root (Privileged)
- **Tools**: Nmap, Nikto, SQLmap, Gobuster, Metasploit, Searchsploit.

## Guidelines for Claude
- Use `terminal` for system updates or installing new dependencies.
- Use `run_tool` for standard security commands.
- Use `write_file` to save scan results to the `/app` directory.
- Always handle long-running scans (like Nikto) by warning the user about timeouts.
