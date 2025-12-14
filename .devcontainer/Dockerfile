FROM python:3.11-slim

# Core system tools + build chain
RUN apt-get update && apt-get install -y \
    git \
    openssh-client \
    vim \
    nano \
    curl \
    wget \
    jq \
    htop \
    net-tools \
    iputils-ping \
    build-essential \
    cmake \
    pkg-config \
    imagemagick \
    ffmpeg \
    postgresql-client \
    sqlite3 \
    chromium \
    chromium-driver \
    firefox-esr \
    && rm -rf /var/lib/apt/lists/*

# Install geckodriver (Firefox driver)
RUN wget -q https://github.com/mozilla/geckodriver/releases/download/v0.34.0/geckodriver-v0.34.0-linux64.tar.gz \
    && tar -xzf geckodriver-v0.34.0-linux64.tar.gz -C /usr/local/bin \
    && rm geckodriver-v0.34.0-linux64.tar.gz \
    && chmod +x /usr/local/bin/geckodriver

# Install uv
RUN pip install --no-cache-dir uv

# Pre-install common Python packages
RUN pip install --no-cache-dir \
    selenium \
    beautifulsoup4 \
    lxml \
    pypdf \
    pillow \
    numpy \
    matplotlib \
    requests \
    redis \
    psycopg2-binary

WORKDIR /workspace
