import cohere
from dotenv import dotenv_values


env_vars = dotenv_values(".env")
CohereAPIKey = env_vars.get("CohereAPIKey")
CohereModel = env_vars.get("CohereModel", "command-r") 

co = cohere.Client(CohereAPIKey)

def FirstLayerDMM(query: str):
    """
    Classify the query into categories:
    - "generate" → for image generation
    - "realtime" → for web/search queries
    - "general" → for normal chatbot queries
    """
    try:
        query_lower = query.lower().strip()
        Decision = []

        
        if any(word in query_lower for word in ["generate image", "create image", "draw", "make picture", "show image"]):
            Decision.append("generate " + query)

        
        elif any(word in query_lower for word in [
    "search", "find", "lookup", "current", "latest", "today",
    "price", "cost", "news", "update", "new", "recent"]):
         Decision.append("realtime " + query)


        
        else:
            Decision.append("general " + query)

        return Decision

    except Exception as e:
        print(f"DEBUG - Cohere API call failed in FirstLayerDMM: {e}")
       
        return ["general " + query]
