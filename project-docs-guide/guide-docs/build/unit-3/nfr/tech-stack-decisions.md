# Unit 3 Tech Stack Decisions: Dashboard

## Core Visualization Framework
- **Streamlit**: Selected as the primary framework for its unparalleled speed-to-value for analytical dashboards in pure Python. Eliminates Node.js ecosystem dependencies adhering to our 4GB RAM boundary limits.

## Network & Connectivity
- **HTTPX**: Reused from Unit 2. Ensures HTTP/s consistency without incurring additional `requests` dependencies. 

## Interactive Charting (Q3:B)
- **Plotly Express**: Integrated for robust, interactive multidimensional visuals. While native Streamlit (Altair base) handles basic charting, Plotly provides highly customizable, aesthetically pleasing hover/zoom mechanisms required for dissecting dense fraud density scatter and heat maps natively against pandas objects.

## Data Processing
- **Pandas**: Crucial auxiliary. All JSON transactions retrieved from Unit 2 will be converted into Pandas DataFrames. Streamlit and Plotly visualize native Pandas constructs with highly optimized runtime hooks.
