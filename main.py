from google.cloud import bigquery
from flask import Flask
from flask import request
import os 

app = Flask(__name__)

_bq_client = None

def get_bq_client():
    """Create BigQuery client on first use to avoid ADC at import-time."""
    global _bq_client
    if _bq_client is None:
        _bq_client = bigquery.Client()
    return _bq_client

@app.route('/')
def main():
    table_id = "mlops-poc-01.test_schema.us_states"
    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,
    )
    uri = "gs://ananth-ml-ops/us-states.csv"
    bq = get_bq_client()
    load_job = bq.load_table_from_uri(
        uri, table_id, job_config=job_config
    )

    load_job.result()  

    destination_table = bq.get_table(table_id)
    return {"data": destination_table.num_rows}

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.environ.get("PORT", 5052)))