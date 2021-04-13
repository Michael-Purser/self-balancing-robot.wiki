# Container image that runs your code
FROM ubuntu:latest

# Set environment variable to suppress any user interaction during installs (e.g. for tzdata in texlive install)
ARG DEBIAN_FRONTEND=noninteractive

# Install necessary apt packages
RUN apt-get update
RUN apt-get install -y apt-utils
RUN apt-get install -y python3-dev
RUN apt-get install -y python3-pip
RUN apt-get install -y texlive-latex-base

# Install necessary pip packages
RUN pip3 install readme2tex

# Copy entrypoint file to container
COPY conversion_defaults.py /conversion_defaults.py
COPY convert_docs.py /convert_docs.py
COPY entrypoint.py /entrypoint.py
COPY run_conversion.py /run_conversion.py

# Set entrypoint
ENTRYPOINT ["/entrypoint.py"]
