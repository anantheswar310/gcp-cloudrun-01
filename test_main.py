import pytest
from unittest.mock import patch, MagicMock
from main import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

@patch('main.get_bq_client')
def test_main_endpoint(mock_get_bq_client, client):
    # Arrange: mock BigQuery client and methods
    mock_bq = MagicMock()
    mock_load_job = MagicMock()
    mock_bq.load_table_from_uri.return_value = mock_load_job
    mock_table = MagicMock()
    mock_table.num_rows = 50
    mock_bq.get_table.return_value = mock_table
    mock_get_bq_client.return_value = mock_bq

    # Act
    response = client.get('/')

    # Assert
    assert response.status_code == 200
    data = response.get_json()
    assert 'data' in data
    assert data['data'] == 50

    mock_bq.load_table_from_uri.assert_called_once()
    mock_load_job.result.assert_called_once()
    mock_bq.get_table.assert_called_once()