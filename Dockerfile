FROM python:3.11-slim
WORKDIR /iris-streamlit

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ ./app

COPY model.joblib .

EXPOSE 8501
CMD ["streamlit", "run", "app/app.py"]