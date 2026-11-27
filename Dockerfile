FROM python:3.13-slim

# System packages the examples need on Linux, as measured for this release
# (config `linux_packages`). libicu-dev is what the .NET runtime itself needs.
# ttf-mscorefonts-installer (Microsoft core fonts) is in Debian's contrib
# component; its EULA is accepted non-interactively, and it downloads the
# fonts over HTTPS, hence ca-certificates. fc-cache comes with fontconfig,
# which --no-install-recommends leaves out.
RUN sed -i '/^Components:/s/main/main contrib/' /etc/apt/sources.list.d/debian.sources \
    && echo ttf-mscorefonts-installer msttcorefonts/accepted-mscorefonts-eula select true \
        | debconf-set-selections \
    && apt-get update -qq \
    && apt-get install -y --no-install-recommends libicu-dev libfontconfig1 ttf-mscorefonts-installer tesseract-ocr fontconfig ca-certificates \
    && fc-cache -f \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Install the package
COPY Examples/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy examples and sample files
COPY Examples/ ./Examples/

# Run all examples
CMD ["python", "Examples/run_all_examples.py"]
