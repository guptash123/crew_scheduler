# Crew Scheduler

## Project Overview
The Crew Scheduler is a Python application designed to generate crew schedules for planned flight sectors while ensuring compliance with FAA flight time limitations and rest regulations. The application reads input data from CSV files, processes the information, and outputs a JSON file containing the crew schedule.

## Project Structure
```
crew-scheduler
├── src
│   ├── main.py
│   ├── utils
│   │   ├── __init__.py
│   │   ├── data_loader.py
│   │   ├── schedule_generator.py
│   │   └── compliance_checker.py
│   ├── models
│   │   ├── __init__.py
│   │   ├── aircraft.py
│   │   ├── airport.py
│   │   ├── crew.py
│   │   ├── flight_sector.py
│   │   └── flight_type.py
│   └── data
│       ├── aircraft_info.csv
│       ├── airports.csv
│       ├── crew_details.csv
│       ├── flight_sectors.csv
│       └── flight_types.csv
├── tests
│   ├── __init__.py
│   ├── test_data_loader.py
│   ├── test_schedule_generator.py
│   ├── test_compliance_checker.py
│   └── test_models.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Features
- **Data Loading**: Load aircraft, airport, crew, flight sector, and flight type data from CSV files.
- **Schedule Generation**: Generate crew schedules based on input data and FAA regulations.
- **Compliance Checking**: Evaluate compliance with FAA flight time limitations and rest regulations.
- **Output**: Generate a JSON file containing the crew schedule.

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd crew-scheduler
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Prepare your data files in the `src/data` directory as per the provided CSV structure.

4. Run the application:
   ```
   python src/main.py
   ```

## Usage
After running the application, the crew schedule will be generated in JSON format. Ensure that the input CSV files are correctly formatted to avoid errors during processing.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.