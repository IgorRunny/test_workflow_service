import time

from fastapi.testclient import TestClient


def _data(response):
    payload = response.json()
    if isinstance(payload, dict) and "data" in payload:
        return payload["data"]
    return payload


def _create_block(client: TestClient, name: str, operation: str, parameter: float) -> dict:
    response = client.post(
        "/api/blocks",
        json={"name": name, "operation": operation, "parameter": parameter},
    )
    assert response.status_code == 201, response.text
    return _data(response)


def _wait_run(client: TestClient, run_id: int) -> dict:
    deadline = time.monotonic() + 10
    run = None
    while time.monotonic() < deadline:
        result = client.get(f"/api/runs/{run_id}")
        assert result.status_code == 200, result.text
        run = _data(result)
        if run["status"] in ("completed", "failed"):
            break
        time.sleep(0.1)
    assert run is not None
    return run


def test_happy_path_ten_to_thirty_six(client: TestClient):
    add_block = _create_block(client, "add two", "add", 2)
    mul_block = _create_block(client, "mul three", "mul", 3)
    created = client.post(
        "/api/workflows",
        json={"name": "demo", "block_ids": [add_block["id"], mul_block["id"]]},
    )
    assert created.status_code == 201, created.text
    workflow = _data(created)

    started = client.post(f"/api/workflows/{workflow['id']}/run", json={"input_value": 10})
    assert started.status_code == 202, started.text
    run_id = started.json()["id"]

    run = _wait_run(client, run_id)
    assert run["status"] == "completed"
    assert run["current_value"] == 36.0
    assert run["error"] is None
    steps = sorted(run["block_runs"], key=lambda item: item["position"])
    assert [step["status"] for step in steps] == ["completed", "completed"]
    assert [step["output_value"] for step in steps] == [12.0, 36.0]


def test_fail_path_stops_chain(client: TestClient):
    add_block = _create_block(client, "add two", "add", 2)
    div_block = _create_block(client, "div zero", "div", 0)
    mul_block = _create_block(client, "mul three", "mul", 3)
    created = client.post(
        "/api/workflows",
        json={
            "name": "fail-demo",
            "block_ids": [add_block["id"], div_block["id"], mul_block["id"]],
        },
    )
    assert created.status_code == 201, created.text
    workflow = _data(created)

    started = client.post(f"/api/workflows/{workflow['id']}/run", json={"input_value": 10})
    assert started.status_code == 202, started.text
    run_id = started.json()["id"]

    run = _wait_run(client, run_id)
    assert run["status"] == "failed"
    assert run["error"]
    steps = sorted(run["block_runs"], key=lambda item: item["position"])
    assert len(steps) == 3
    assert steps[0]["status"] == "completed"
    assert steps[1]["status"] == "failed"
    assert steps[2]["status"] not in ("completed", "running")
