# �️ E-Commerce Chatbot

An intelligent AI-powered chatbot for e-commerce platforms that uses semantic routing, RAG (Retrieval-Augmented Generation), and natural language to SQL conversion to provide accurate and contextual responses to customer queries.

![Product Screenshot](app/resources/product-ss.png)

## 🌟 Features

- **Intelligent Intent Classification**: Automatically routes queries to the appropriate handler using semantic understanding
- **FAQ Support**: Answers frequently asked questions about policies, shipping, returns, and more using vector similarity search
- **Product Search**: Converts natural language queries to SQL for real-time product database searches
- **Small Talk**: Handles casual conversation to provide a friendly user experience
- **Real-time Responses**: Access to live product database for up-to-date information
- **User-Friendly Interface**: Built with Streamlit for an intuitive chat experience

## 🏗️ Architecture

![Architecture Diagram](app/resources/architecture-diagram.png)

### Technology Stack

- **LLM**: OpenAI GPT-4/GPT-3.5
- **Semantic Router**: HuggingFace Sentence Transformers (all-MiniLM-L6-v2)
- **Vector Database**: ChromaDB for FAQ storage and retrieval
- **Product Database**: SQLite
- **Framework**: Streamlit
- **Language**: Python 3.8+

## 📁 Project Structure

```
ecommerce-chatbot/
├── app/
│   ├── main.py              # Main Streamlit application
│   ├── router.py            # Semantic router for intent classification
│   ├── faq.py              # FAQ handling with RAG
│   ├── sql.py              # Natural language to SQL conversion
│   ├── smalltalk.py        # Casual conversation handler
│   ├── db.sqlite           # Product database
│   └── resources/
│       ├── faq_data.csv    # FAQ dataset
│       └── ecommerce_data_final.csv
└── requirements.txt        # Python dependencies
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ecommerce-chatbot.git
   cd ecommerce-chatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**
   
   Create a `.env` file in the `app/` directory with the following content:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   OPENAI_MODEL=gpt-4o-mini
   ```

4. **Run the application**
   ```bash
   streamlit run app/main.py
   ```

   The application will open in your default web browser at `http://localhost:8501`

## 💡 Usage

### Supported Query Types

#### 1. FAQ Queries
Ask questions about store policies, shipping, returns, etc.

**Examples:**
- "What is your return policy?"
- "Do you accept credit cards?"
- "How long does shipping take?"
- "Can I track my order?"

#### 2. Product Search Queries
Search for products using natural language.

**Examples:**
- "Show me Nike running shoes under Rs. 3000"
- "I want formal shoes in size 9"
- "Find women's casual shoes with ratings above 4.5"
- "Show top 5 shoes with the best discount"
- "What are the cheapest Puma shoes?"

#### 3. Small Talk
Engage in casual conversation with the bot.

**Examples:**
- "How are you?"
- "What is your name?"
- "What can you help me with?"

## 🤖 How It Works

1. **User Input**: User enters a query through the Streamlit chat interface
2. **Intent Classification**: Semantic router analyzes the query and routes it to:
   - `faq` - For policy/general questions
   - `sql` - For product searches
   - `small-talk` - For casual conversation
3. **Processing**:
   - **FAQ**: Retrieves similar questions from ChromaDB and generates contextual answers
   - **SQL**: Converts natural language to SQL query, executes it, and formats results
   - **Small Talk**: Generates friendly conversational responses
4. **Response**: Returns formatted answer to the user

## 🛠️ Configuration

### Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `OPENAI_MODEL`: OpenAI model to use (default: `gpt-4o-mini`)

### Database Setup

The application uses two data sources:

1. **FAQ Database (ChromaDB)**: Automatically initialized from `app/resources/faq_data.csv` on first run
2. **Product Database (SQLite)**: Pre-populated `db.sqlite` file in the `app/` directory

## 📊 Data

The application comes with a pre-populated SQLite database (`app/db.sqlite`) containing product data. The database includes information about shoes with fields like brand, price, discount, ratings, and product links.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built as a learning project
- Uses OpenAI GPT models for natural language understanding
- Leverages HuggingFace transformers for semantic routing
- ChromaDB for vector similarity search

## 📞 Support

For questions or issues, please open an issue in the GitHub repository.

---

**Note**: This is a demonstration project. For production use, ensure proper error handling, security measures, and scalability considerations.