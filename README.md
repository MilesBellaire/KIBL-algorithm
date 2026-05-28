# Kibl Product Classification Algorithm

A gRPC-based product analysis service that determines whether pet food products are suitable for dogs and cats based on ingredient analysis and animal-specific metrics.

## Overview

The Kibl algorithm analyzes pet food products by considering:

- Product nutritional content and ingredients
- Animal-specific factors (breed, weight, fitness level, body condition, medical conditions)
- Returns a safety score and categorized ingredient lists (good, bad, cautioned)

## Architecture

```
KIBL-algorithm/
├── analysis_server.py      # gRPC server entry point
├── analysis/
│   └── analyzer.py        # Core analysis logic (TODO: implement)
├── proto/
│   ├── analysis_pb2.py    # Protocol buffer definitions
│   └── analysis_pb2_grpc.py # gRPC service stubs
└── README.md
```

## gRPC Services

### AnalyzeProductsDog

Analyzes a product for a specific dog based on the dog's profile.

**Request:** `AnalyzeProductsDogRequest` containing:
- `dog`: DogProto with breed, weight, fitness, body condition, gender, medical conditions
- `product`: ProductProto with name, calories, ingredients, guaranteed analysis

**Response:** `ProductAnalysisProto` containing:
- `productId`: Product identifier
- `score`: Safety/suitability score (0-5)
- `badIngredients`: List of harmful ingredients
- `cautionedIngredients`: List of ingredients to watch
- `goodIngredients`: List of beneficial ingredients

### AnalyzeProductsCat

Same structure as `AnalyzeProductsDog` but tailored for cats.

## Running the Server

1. Clone the repository:
```bash
git clone https://github.com/milesbellaire/KIBL-algorithm.git
cd KIBL-algorithm
```

```bash
cd KIBL-algorithm
python analysis_server.py
```

The server listens on port 50051.

## Protocol Buffers

The service uses Protocol Buffers (protobuf) for serialization. Definitions are in `analysis.proto` (generated code included).

## TODO

The `analysis/analyzer.py` file needs implementation:

- Ingredient safety rules for dogs and cats
- Weight and caloric intake calculations
- Medical condition compatibility checks
- Breeding-specific dietary recommendations