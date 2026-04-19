"""End to End browser tests for Streamlit application."""

import pytest
import os
import subprocess
import time
import httpx
from playwright.sync_api import Page, expect

@pytest.fixture(scope="module", autouse=True)
def backend_server():
    """Start FastAPI backend for E2E tests."""
    process = subprocess.Popen(
        ["python", "-m", "fastapi", "dev", "api/main.py", "--port", "8000"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    # Wait for backend — catch all httpx transport errors
    for _ in range(20):
        try:
            if httpx.get("http://localhost:8000/health", timeout=5.0).status_code == 200:
                break
        except (httpx.ConnectError, httpx.ConnectTimeout, httpx.ReadTimeout):
            time.sleep(2)
    yield
    process.terminate()
    process.wait()

@pytest.fixture(scope="module")
def streamlit_server():
    """Start Streamlit server asynchronously for the duration of the module."""
    # Ensure it binds to a specific port for tests
    process = subprocess.Popen(
        ["python", "-m", "streamlit", "run", "dashboard/app.py", "--server.port=8501", "--server.headless=true"],
        env=dict(os.environ),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    
    # Wait for the server to spin up
    retries = 10
    started = False
    for _ in range(retries):
        try:
            res = httpx.get("http://localhost:8501/healthz")
            if res.status_code in [200, 404]: # Streamlit might not have healthz but connection succeeds
                started = True
                break
        except httpx.ConnectError:
            time.sleep(1)
            
    # Always yield to let tests run (or explicitly fail if strictly necessary)
    yield "http://localhost:8501"
    
    # Teardown
    process.terminate()
    process.wait()

def test_dashboard_loads(page: Page, streamlit_server: str):
    """E2E Test to assert Streamlit frontend mounts successfully."""
    page.goto(streamlit_server)
    
    # Assert title
    expect(page).to_have_title("FraudShield Ops")
    
    # Assert header exists
    locator = page.locator("body")
    expect(locator).to_contain_text("FraudShield")
    
    # (Optional) Wait for internal load elements
    page.wait_for_selector('[data-testid="stMetric"]', timeout=10000)
    
    # 1. Verify KPI cards display
    metrics = page.locator('[data-testid="stMetric"]')
    expect(metrics).to_have_count(4) # Fraud Rate, Avg Risk, Top Category, Critical Alerts
    
    # 2. Verify at least one Plotly chart renders (we should have 3)
    charts = page.locator(".js-plotly-plot")
    expect(charts.first).to_be_visible()
    
    # 3. Verify transaction expander elements exist
    expanders = page.locator('[data-testid="stExpander"]')
    # Relying on seeded data, there should be some expanders.
    # We will wait for at least 1 expander to be visible.
    expect(expanders.first).to_be_visible()
    
    # 4. Take a screenshot
    page.screenshot(path="dashboard_screenshot.png")
