FROM python:3.11-slim
COPY . .
RUN pip install pandas
CMD ["python", "aerogrid_script.py"]