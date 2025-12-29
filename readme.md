Crypto Price Comparison Flask App - By Idriss Chadili

This Flask app compares the prices of various cryptocurrencies in real-time using the CoinGecko API. It allows users to view the prices of selected cryptocurrencies in either a bar chart or pie chart format. The data is fetched every 30 seconds to keep the display updated.

Requirements:
- Python 3.x
- Flask
- Requests
- Chart.js (via CDN)

Setup:
1. Clone the repository or download the files.
2. Install the necessary Python libraries using pip:
   pip install Flask requests
3. Run the Flask app:
   python app.py
4. Navigate to http://127.0.0.1:5000/ in your web browser.

Features:
- Real-time updates of cryptocurrency prices.
- Option to view data as a bar chart or pie chart.
- The page auto-updates the chart every 30 seconds.
- Pie chart shows percentage distribution of cryptocurrency prices.

File Structure:
- app.py: The main Flask application file.
- templates/
  - index.html: The HTML template for the app.

How it Works:
- The app uses the CoinGecko API to fetch the current prices of selected cryptocurrencies.
- The data is displayed dynamically in either a bar chart or pie chart.
- Users can toggle between the two chart types using buttons.
- The data is refreshed every 30 seconds to provide the most up-to-date information.

Notes:
- The app is designed to be responsive and will adjust to different screen sizes.
- The Pie Chart includes a legend showing each cryptocurrency's percentage share.
- The Bar Chart displays the cryptocurrency prices in USD.

Enjoy tracking crypto prices in real-time!

Author: Idriss Chadili
