# Unit 3 Functional Design: Dashboard Business Rules

## Overview
While core logic remains on the backend, the Presentation Layer dictates specific business logic regarding theming, conditionals, and alerting systems ensuring user coherence.

## BR-UI-001: Risk Level Formatting
The presentation must map the string outputs to explicit color schemes globally across the datatable, chips, and charts.
- **Critical (76-100)**: Deep Red / Alerting Red.
- **High (51-75)**: Orange / Warning Hue.
- **Medium (26-50)**: Yellow / Amber.
- **Low (0-25)**: Green / Success Base.

## BR-UI-002: Security & Authentication (Q1:A)
The interface must remain open and publicly accessible via localhost bounding, prioritizing frictionless demonstration execution over multi-tenant authentication patterns.

## BR-UI-003: Graceful Degradation on Async Components
- **Deep-Dive Loader**: When the user requests a deep-dive, the immediate row space must render a "loading" or spinner component.
- **Timeouts**: If the deep-dive returns an HTTP 504 / backend timeout, the UI must display a standard visual alerting block rather than crushing the application thread.

## BR-UI-004: Responsive Charting Scaling
Streamlit charts (whether using built-in elements or Plotly instances) must inherit dynamic sizing constraints (`use_container_width=True`) to adhere automatically to varying display viewports.
