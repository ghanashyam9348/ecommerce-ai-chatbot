from semantic_router import Route
from semantic_router.routers import SemanticRouter
from semantic_router.encoders import HuggingFaceEncoder


encoder = HuggingFaceEncoder(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

faq = Route(
    name='faq',
    utterances=[
        "What is the return policy of the products?",
        "Do I get discount with the HDFC credit card?",
        "How can I track my order?",
        "What payment methods are accepted?",
        "How long does it take to process a refund?",
        "Refund policy for damaged items",
    ]
)

sql = Route(
    name='sql',
    utterances=[
        "I want to buy nike shoes that have 50% discount.",
        "Are there any shoes under Rs. 3000?",
        "Do you have formal shoes in size 9?",
        "Are there any Puma shoes on sale?",
        "What is the price of puma running shoes?",
        "show me top 3 shoes",
        "show me top 3 shoes of nike",
        "Show top 3 shoes in descending order of rating",
        "All shoes with rating higher than 4.5",
        "Show me 3 running shoes for woman",
        "Which shoes have the best ratings?",
        "What are the most expensive shoes?",
        "Show me cheap shoes under 2000",
        "Find me branded shoes with high discount",
        "List all shoes by price",
        "Show me running shoes for men under 1000",
        "Find women's casual shoes with good discount",
        "What sports shoes do you have for men?",
        "Show me all Campus brand shoes",
        "Find men's running shoes under 500",
        "Show women's sports shoes with best ratings",
        "List all casual shoes for women",
        "What are the cheapest running shoes for men?",
        "Show me Bruton brand shoes",
        "Find shoes for men between 400 and 800",
        "Show me all women's walking shoes",
        "What discount shoes do you have for women?",
        "Find lightweight sports shoes for men",
        "Show me trending casual shoes for women",
        "List all shoes under 600 rupees",
    ]
)

small_talk = Route(
    name='small-talk',
    utterances=[
        "How are you?",
        "What is your name?",
        "Are you a robot?",
        "What are you?",
        "What do you do?",
    ]
)

# Initialize the RouteLayer
router = SemanticRouter(encoder=encoder, routes=[faq, sql, small_talk], auto_sync="local")

if __name__ == "__main__":
    # If no route exceeds the threshold, the router returns None for name
    resp1 = router("What is your refund policy on defective product?")
    resp2 = router("Pink Puma shoes in price range 5000 to 1000")
    
    print(f"Result 1: {resp1.name if resp1.name is not None else 'No matching route found'}")
    print(f"Result 2: {resp2.name if resp2.name is not None else 'No matching route found'}")