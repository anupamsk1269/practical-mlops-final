# Use a lightweight Python base image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the local files to the container
COPY . /app/

# Install the dependencies from your Makefile
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# The command to run when the container starts
ENTRYPOINT [ "python", "hello.py" ]