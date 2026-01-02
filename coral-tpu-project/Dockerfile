FROM ubuntu:20.04

# Prevent interactive prompts during installation
ENV DEBIAN_FRONTEND=noninteractive

# Install dependencies and setup the Coral repository
RUN apt-get update && apt-get install -y curl gnupg2 ca-certificates && \
    curl -fsSL https://packages.cloud.google.com/apt/doc/apt-key.gpg | apt-key add - && \
    echo "deb https://packages.cloud.google.com/apt coral-edgetpu-stable main" | tee /etc/apt/sources.list.d/coral-edgetpu.list

# Install the compiler
RUN apt-get update && apt-get install -y edgetpu-compiler

# CRITICAL: Verify the binary exists. If this fails, the build will stop here.
RUN ls -l /usr/bin/edgetpu_compiler && /usr/bin/edgetpu_compiler --version

WORKDIR /home/edgetpu

CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]