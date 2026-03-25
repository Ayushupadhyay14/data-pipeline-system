FROM python:3.10
WORKDIR /app
copy . .
RUN pip install -r requirement.txt
EXPOSE 5000
CMD ["python", "app.py"]
