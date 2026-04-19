# Unit 3 NFR Design Patterns: Dashboard

## Overview
This document specifies the concrete integration patterns implementing the NFR constraints for the Streamlit dashboard execution.

## 1. Single-Dependency Manifest (Q1:A)
Rather than splitting operational dependencies into microservice-specific boundaries, the monolith `requirements.txt` will host `streamlit`, `pandas`, and `plotly`. This guarantees single `pip install -r requirements.txt` deployment consistency across environments and pipelines, simplifying local replication severely.

## 2. Hardcoded Theming Profile (Q2:A)
A `.streamlit/config.toml` artifact will be utilized specifically injecting `[theme]` constraints mapping to a modern, security-operations layout:
- `primaryColor`: Accent colors highlighting interactions.
- `backgroundColor`: Deep slate/black.
- `textColor`: White/High-Contrast offset.
- `base`: "dark" natively enforcing widget styling.

## 3. Terminal-Only Telemetry (Q3:A)
No async file writing streams will occur from the python process running the Streamlit server. Streamlit inherently outputs HTTP access logs directly to stdout. Custom exceptions handled during `httpx.ConnectError` fetching will use standard python `logging` output to the console window bounding complexity exactly natively.
