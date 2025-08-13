# Hybrid RAG Project

This project implements a Hybrid Retrieval-Augmented Generation (RAG) system using OpenAI's API and Neo4j graph database. It combines semantic search with graph-based retrieval to enhance the quality of generated responses.

# Features

- Integrates OpenAI API for advanced language generation.
- Uses Neo4j for graph-based data storage and retrieval.
- Hybrid approach for improved context-aware answers.

# Setup

1. Clone the repository:

   bash
   git clone https://github.com/deepak7903/NervesParkProject.git
   cd NervesParkProject
   

2. Install dependencies:

   bash
   pip install -r requirements.txt
   

3. Configure environment variables:

   - Create a `.env` file in the project root:
     
     OPENAI_API_KEY=your-openai-api-key-here
     NEO4J_URI=bolt://localhost:7687
     NEO4J_USER=neo4j
     NEO4J_PASSWORD=your-neo4j-password-here
     

4. Start Neo4j:
   - Make sure Neo4j is running locally or update the URI in `.env`.

# Usage

- Run the main application script (update with your entry point, e.g. `main.py`):

  bash
  python main.py
  

- The system will retrieve relevant information from Neo4j and generate responses using OpenAI.

#Security

- **Do not commit your `.env` file or sensitive credentials.**
- Regenerate API keys if they have been exposed.

# License

This project is licensed under the MIT License.

# Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
