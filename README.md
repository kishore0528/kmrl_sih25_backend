# KMRL Train Induction System

A machine learning-based system for optimizing train induction decisions using genetic algorithms and PostgreSQL database.

## Features

- **Machine Learning Model**: XGBoost-based train induction prediction
- **Genetic Algorithm Optimization**: Multi-objective optimization for train scheduling
- **PostgreSQL Integration**: Robust database storage and retrieval
- **RESTful API**: Flask-based API for system interaction
- **What-If Analysis**: Scenario planning and analysis capabilities
- **Shunting Planning**: Depot layout optimization

## Project Structure

```
├── src/
│   └── kmrl/
│       ├── api/           # Flask API endpoints
│       ├── core/          # Database and core functionality
│       ├── models/        # Database models
│       ├── services/      # Business logic services
│       ├── utils/         # Utility functions
│       └── scripts/       # Data generation and training scripts
├── config/                # Configuration files
├── data/                  # Data storage
│   ├── ml_models/        # Trained models
│   └── static_data/      # Static configuration data
├── tests/                # Test files
├── docs/                 # Documentation
└── logs/                 # Application logs
```

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd KMRL_test
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your database configuration
```

## Usage

### 1. Generate Synthetic Data
```bash
python main.py generate-data
```

### 2. Train the Model
```bash
python main.py setup
```

### 3. Start the API Server
```bash
python main.py api
```

### 4. Retrain Model (Optional)
```bash
python main.py retrain
```

## API Endpoints

- `GET /api/settings` - Get system settings
- `POST /api/settings` - Update system settings
- `GET /recommendations` - Get train recommendations for a date
- `POST /optimize` - Optimize train schedule
- `POST /start-true-optimize` - Start genetic algorithm optimization
- `GET /true-optimize-status/<job_id>` - Check optimization status
- `GET /true-optimize-result/<job_id>` - Get optimization results
- `POST /what-if-on-plan` - Run what-if analysis
- `POST /shunting-plan` - Generate shunting plan
- `POST /schedule` - Save final schedule

## Configuration

The system uses environment variables for configuration. Key settings include:

- `DATABASE_URL`: PostgreSQL connection string
- `API_HOST`: API server host (default: 0.0.0.0)
- `API_PORT`: API server port (default: 5000)
- `DEBUG`: Enable debug mode (default: False)

## Development

### Running Tests
```bash
python -m pytest tests/
```

### Code Quality
```bash
# Format code
black src/

# Lint code
flake8 src/

# Type checking
mypy src/
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions, please contact the KMRL team.