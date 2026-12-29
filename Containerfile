FROM docker.io/library/python:3.13-alpine
COPY hello.py /hello.py
USER 1000
CMD ["python", "/hello.py"]
