🚗 Conversational Car Analytics Assistant (LLM + NL2SQL)

A Generative AI powered automotive analytics system that converts natural language car queries into executable SQL over structured datasets and returns intelligent conversational responses.

This project demonstrates how Large Language Models can be used to build domain-specific conversational assistants for analytics and decision support systems.

📌 Overview

This system simulates an intelligent automotive assistant similar to platforms like CarDekho or Cars24.

Users can ask natural questions such as:

“Compare Alto and Nano”

“Does Creta have sunroof?”

“Colors available for Tiago EV?”

“Tell me price of Swift in Delhi”

“Give overview of Kia Seltos”

The assistant automatically:

Understands user intent

Rephrases queries using prompt engineering

Generates SQL dynamically using Azure OpenAI

Executes queries on CSV datasets using pandasql

Applies business filtering and ranking logic

Produces human-friendly natural language answers

This project showcases end-to-end LLM orchestration for analytics automation.

🧠 Key Features
✅ Intent-Driven Conversational Intelligence

Classifies user queries into:

Overview

CarFeature

Price

Dealer

Color

Rating

Comparison

✅ Natural Language → SQL Generation

Uses advanced prompt templates to:

Extract features from user queries

Map intent to structured query logic

Generate valid SQL dynamically

✅ SQL Execution over CSV Data

Simulates database querying using:

pandas

pandasql

This allows offline experimentation and rapid prototyping of analytics assistants.

✅ Conversational Answer Generation

LLM converts raw tabular outputs into:

Polite

Structured

Human-readable automotive insights

✅ Multi-Car Comparison Engine

Supports side-by-side comparison across:

Pricing

Engine performance

Safety features

Transmission

Mileage

Vehicle type

✅ Dealer & Location Intelligence

Fetches dealer information and city-specific pricing using dedicated datasets.

✅ Automatic EV vs Non-EV Detection

Fuel type tagging is handled automatically using LLM reasoning.

🏗️ System Architecture
User Query
   ↓
main_qa(question)
   ↓
Intent Detection + Query Rephrasing (LLM)
   ↓
SQL Generation (Prompt Engine)
   ↓
SQL Execution Layer (pandasql)
   ↓
Post-Processing Logic
   ↓
Natural Language Response Generation (LLM)
📂 Project Structure
Conversational-Car-Analytics-LLM/

app/
   └── test.py

core/
   ├── functions.py
   ├── GPT.py
   ├── prompts.py
   ├── greetings.py

config/
   └── config.py

schema/
   └── prompt_schema.txt

notebooks/
   ├── cognitive-search.ipynb
   └── test.ipynb

experiments/
   └── table_columns_transform.py

data/
   ├── car_final.csv
   ├── CarPriceFinal.csv
   ├── carcolorsfinal.csv
   └── DealersData.csv
⚙️ Technologies Used
Layer	Technology
LLM	Azure OpenAI GPT-35 Turbo
Data Processing	pandas
Query Engine	pandasql
Prompt Engineering	Custom structured prompts
String Matching	fuzzywuzzy
Language	Python
🚀 How It Works Internally
1️⃣ Entry Point

main_qa(question) orchestrates the full pipeline.

2️⃣ Intent Recognition

LLM analyzes query and returns:

Intent

Normalized car names

Rephrased query

3️⃣ SQL Generation

Prompt templates guide LLM to generate valid SQL queries.

4️⃣ Query Execution

SQL is executed using:

from pandasql import sqldf
result = sqldf(sql_query)
5️⃣ Result Interpretation

Depending on intent:

Overview → select top & base variant

Feature → detect availability

Comparison → iterate over cars

Dealer / Price → apply filtering

6️⃣ Response Synthesis

Final response is generated in conversational natural language.

🧪 Example Usage
from core.functions import main_qa

result = main_qa("compare alto and nano")
print(result)
🔐 Azure OpenAI Configuration

Update credentials in:

config/config.py

Example:

OPEN_AI_KEY = "your-key"
OPEN_AI_BASE = "your-endpoint"
OPEN_AI_VERSION = "2023-09-15-preview"
OPEN_AI_TYPE = "azure"
DEPLOYMENT_NAME = "gpt35turbo"

⚠️ Never commit real keys to GitHub.

📊 Supported Query Types
Intent	Example
Overview	“Tell me about Tiago EV”
Feature	“Does Creta have sunroof?”
Price	“Price of Nexon in Delhi”
Dealer	“Hyundai dealers in Jaipur”
Color	“Colors of WagonR”
Rating	“Rating of Alto 800”
Comparison	“Compare Fortuner and Endeavour”
🧹 Data Validation Logic

Filters inactive variants

Removes unavailable pricing rows

Avoids null / zero feature values

Ensures schema-grounded responses

🚀 Future Enhancements

Replace CSV virtualization with PostgreSQL / Azure SQL

Add semantic search using embeddings

Build FastAPI / Streamlit interface

Integrate RAG over PDF brochures

Add vector-based recommendation engine

👨‍💻 Author

Keshav Rathore
GenAI Engineer | Data Scientist | Azure | Databricks | Purview