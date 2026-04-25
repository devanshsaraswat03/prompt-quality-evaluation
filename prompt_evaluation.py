def evaluate_response(response):
    score = 0
    
    if len(response) > 20:
        score += 1
        
    if "example" in response.lower():
        score += 1
        
    if "ai" in response.lower():
        score += 1
        
    return score


response = "Python is a programming language widely used in AI applications."

print("Evaluation Score:", evaluate_response(response))
