FROM kalilinux/kali-rolling
WORKDIR /app
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONUNBUFFERED=1

# Install an expanded suite of tools for zero-friction pentesting
RUN apt-get update && apt-get install -y \
    python3 python3-pip \
    nmap nikto sqlmap wpscan dirb exploitdb \
    curl git wget bash-completion \
    # Added "Must-Have" tools:
    gobuster \
    ffuf \
    metasploit-framework \
    netcat-traditional \
    whois \
    dnsutils \
    iputils-ping \
    # Clean up
    && apt-get clean && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip3 install --no-cache-dir -r requirements.txt --break-system-packages
COPY kali_ultra_server.py .

USER root
CMD ["python3", "kali_ultra_server.py"]
