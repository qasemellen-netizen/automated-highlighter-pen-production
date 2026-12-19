import time
from fastapi import FastAPI
from influxdb_client import InfluxDBClient, Point
from influxdb_client.client.write_api import SYNCHRONOUS
from pydantic import BaseModel

app = FastAPI()

# InfluxDBsetup
url = "http://influxdb:8086"
token = "secret-token"
org = "srh"
bucket = "production"

client = InfluxDBClient(url=url, token=token, org=org)
write_api = client.write_api(write_options=SYNCHRONOUS)

class ProductionMetrics(BaseModel):
    highlighter_id: int
    status: str

@app.post("/ log")
def log_metrics(metrics: ProductionMetrics):
    point = Point("production_line").field("id", metrics.highlighter_id).field("status", metrics.status)
    write_api.write(bucket, org, point)
    return {"status": "success"}