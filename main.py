import json

def simulate_ai_text_analysis(text: str) -> dict:
    """
    Simulates an AI service call for text analysis (sentiment and keyword extraction).
    In a real-world scenario, this would involve calling an actual AI API
    like Azure Cognitive Services, OpenAI, or a custom ML model.
    """
    print(f"Simulating AI analysis for text: '{text[:50]}...'\n")

    # --- Simulated Sentiment Analysis ---
    # A very basic rule-based sentiment detection for demonstration.
    # Real AI models use complex NLP techniques.
    positive_keywords = ["harika", "mükemmel", "iyi", "başarılı", "beğendim", "çok iyi"]
    negative_keywords = ["kötü", "sorunlu", "çalışmıyor", "beğenmedim", "yetersiz"]

    sentiment = "neutral"
    text_lower = text.lower()
    if any(keyword in text_lower for keyword in positive_keywords):
        sentiment = "positive"
    elif any(keyword in text_lower for keyword in negative_keywords):
        sentiment = "negative"

    # --- Simulated Keyword Extraction ---
    # A very basic keyword extraction by splitting words and filtering common ones.
    # Real AI models use techniques like TF-IDF, RAKE, or BERT-based models.
    words = text_lower.replace('.', '').replace(',', '').split()
    common_turkish_words = ["ve", "bir", "bu", "o", "için", "ile", "de", "da", "mi", "mı", "mu", "mü", "çok", "daha", "en"]
    keywords = sorted(list(set([word for word in words if len(word) > 3 and word not in common_turkish_words])))[:5] # Limit to 5 for brevity

    # --- Simulated Entity Recognition (simple) ---
    # Just an example of how entities might be extracted.
    entities = []
    if "power platform" in text_lower:
        entities.append({"type": "Product", "text": "Power Platform"})
    if "ab-400" in text_lower:
        entities.append({"type": "Exam", "text": "AB-400"})
    if "microsoft" in text_lower:
        entities.append({"type": "Organization", "text": "Microsoft"})

    result = {
        "sentiment": sentiment,
        "keywords": keywords,
        "entities": entities,
        "ai_service_status": "simulated_success"
    }
    return result

if __name__ == "__main__":
    print("--- Power Platform AI Integration Example (Simulated) ---")
    print("This script demonstrates how code can integrate with AI services,")
    print("a key concept for AB-400 'Extending Power Platform with Code and AI'.")
    print("In Power Platform, such code could run in Azure Functions, custom connectors, etc.")
    print("-" * 60)

    sample_texts = [
        "AB-400 sınavı, Power Platform geliştiricileri için harika bir fırsat sunuyor. Çok başarılı bir içerik!",
        "Bu yeni Power Platform özelliği beklentilerimi karşılamadı, bazı sorunlar var.",
        "Microsoft'un Power Platform stratejisi giderek daha fazla kod entegrasyonuna odaklanıyor.",
        "Bu ürün hakkında nötr bir görüşüm var. Ne iyi ne kötü."
    ]

    for i, text in enumerate(sample_texts):
        print(f"\nProcessing Sample Text {i+1}:")
        print(f"Input: \"{text}\"")

        # Call the simulated AI service
        ai_output = simulate_ai_text_analysis(text) # Illustrates AI service call

        print("AI Analysis Result:")
        print(json.dumps(ai_output, indent=2, ensure_ascii=False))
        print("-" * 60)

    print("\nExample complete. In a real Power Platform scenario, this Python logic")
    print("could be exposed via an API (e.g., Azure Function) and consumed by Power Apps/Automate.")
