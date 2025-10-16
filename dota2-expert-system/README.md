# Dota 2 Expert System

This project is an expert system designed to recommend Dota 2 heroes for the hard support position using the `experta` library. The system utilizes a knowledge base of heroes and their attributes, along with a set of rules to guide the decision-making process.

## Project Structure

```
dota2-expert-system
├── src
│   ├── main.py                # Entry point for the expert system
│   ├── knowledge_base         # Contains hero and tag definitions
│   │   ├── heroes.py          # List of Dota 2 heroes with attributes
│   │   └── tags.py            # Definitions of hero tags
│   ├── rules                  # Contains the rules for hero selection
│   │   └── support_rules.py    # Rules tailored for hard support role
│   └── utils                  # Utility functions for data handling
│       └── data_loader.py      # Functions for loading and processing data
├── requirements.txt           # Project dependencies
├── README.md                  # Documentation for the project
└── .gitignore                 # Files and directories to ignore by Git
```

## Installation

To set up the project, clone the repository and install the required dependencies:

```bash
git clone <repository-url>
cd dota2-expert-system
pip install -r requirements.txt
```

## Usage

To run the expert system, execute the following command:

```bash
python src/main.py
```

This will initialize the knowledge base, load the rules, and start the inference engine to provide hero recommendations for the hard support position.

## Contributing

Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.