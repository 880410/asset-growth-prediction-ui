# Asset Growth Prediction UI

This project provides a user interface for predicting asset growth over time based on user-defined parameters. It allows users to input their initial capital and target amount (in units of 10k USD) and expected annual returns. The application calculates the time required to reach the target and visualizes the growth over time.

## Project Structure

```
asset-growth-prediction-ui
├── src
│   ├── app.py          # Main entry point for the user interface
│   ├── growth.py       # Contains asset growth prediction logic
│   ├── plotting.py     # Responsible for visualizing asset growth
│   └── __init__.py     # Marks the directory as a Python package
├── requirements.txt     # Lists project dependencies
└── README.md            # Documentation for the project
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd asset-growth-prediction-ui
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage

To run the application, execute the following command in your terminal:
python src/app.py

Follow the prompts in the user interface to input your initial capital and target amount (×10k USD) and expected returns (decimals, comma-separated). The application will calculate the years needed to reach your target and display a graph of the asset growth over time.

## Features

- User-friendly interface for inputting financial parameters.
- Calculation of years needed to reach the target amount.
- Visualization of asset growth based on different annual return rates.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License - see the LICENSE file for details.